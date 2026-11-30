#!/usr/bin/env python3
# scripts/gen_usage_matrix.py
# Usage Parity 阶段二：Quasar 156 项 Usage 逐项对标 pyside-nova 147 冻结面 → 机读台账 + 现行视图。
"""生成 ``parity/usage_matrix.json`` 与 ``docs/USAGE_PARITY.md``（均为生成物，禁手改）。

**输入（法源链，逐层可溯）**：
1. ``upstream/usage-manifest-2.35.5.json`` + ``upstream/cache/usage-2.35.5/*.json``
   —— 阶段一抓取的 156 项 Quasar Usage 用法单元（真实抓取，带签名）。
2. ``parity/matrix.json`` —— T31 五态矩阵，提供 ``upstream → nova`` 的 103 项映射（唯一法源）。
3. ``api/nova-api-*.json`` —— 最新冻结面 147 类型的真实 props/signals/methods（自动探测，禁手写版本号）。
4. ``parity/usage_rules.json`` —— **唯一手写法源**：停用词 / 同义词 / 能力词映射 / 面外口径。

**判定（诚实边界，零虚报）**：
  - Usage 标题归一化 → 词元 → 同义词扩展为「能力词集」；
  - 该 Quasar 项若有 Nova 类型（matrix.nova）：能力词 ∩ 该类型真实属性名 ≠ ∅ → ``COVERED``
    （仅表示「存在可机检命中的能力属性」，非像素级复刻）；否则 → ``REVIEW``（需人工核验）；
  - 无 Nova 类型 → ``NO_COUNTERPART``（如实标注，不强行套 pyside-quasar 的 qt_class）。
  - 全部由脚本计数，禁手写逐项结论。

用法::
    python scripts/gen_usage_matrix.py            # 生成台账 + 视图
    python scripts/gen_usage_matrix.py --check    # 幂等校验（重渲染全文双向核对，不写盘）

退出码：0 = 成功/一致；1 = 幂等漂移 / 法源链悬空；2 = 前置缺失。
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from collections import Counter
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PIN = "2.35.5"
USAGE_MANIFEST = ROOT / "upstream" / f"usage-manifest-{PIN}.json"
USAGE_CACHE = ROOT / "upstream" / "cache" / f"usage-{PIN}"
MATRIX_PATH = ROOT / "parity" / "matrix.json"
RULES_PATH = ROOT / "parity" / "usage_rules.json"
OUT_JSON = ROOT / "parity" / "usage_matrix.json"
OUT_VIEW = ROOT / "docs" / "USAGE_PARITY.md"


def _sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _stable_signature(doc: dict) -> str:
    stable = {k: v for k, v in doc.items() if k not in ("signature", "generated_at")}
    return _sha(json.dumps(stable, sort_keys=True, ensure_ascii=False).encode("utf-8"))


def _latest_freeze() -> Path:
    """复用 migrate2nova 自动探测范式：禁手写版本清单。"""
    def key(p: Path):
        try:
            return tuple(int(x) for x in p.stem.split("-")[-1].split("."))
        except ValueError:
            return (0,)
    files = sorted((ROOT / "api").glob("nova-api-*.json"), key=key)
    return files[-1]


def _nova_capabilities(api: dict) -> dict[str, set[str]]:
    """类型全名 → 归一化能力词集合（真实 props/signals/methods 名，零编造）。"""
    out: dict[str, set[str]] = {}
    for tname, t in api["types"].items():
        caps: set[str] = set()
        for raw in list(t.get("props", [])) + list(t.get("signals", [])) + list(t.get("methods", [])):
            if not isinstance(raw, str):
                continue
            name = raw.split(":")[0].split("(")[0].strip()
            caps.add(name.lower())
            # 驼峰拆词，如 activeBgColor → active/bg/color
            for part in re.findall(r"[A-Z]?[a-z]+|[A-Z]+(?=[A-Z]|$)", name):
                caps.add(part.lower())
        out[tname] = caps
    return out


_TOKEN_RE = re.compile(r"[a-z0-9]+")


def _ability_terms(title: str, rules: dict) -> set[str]:
    """Usage 标题 → 归一化词元 → 经同义词表扩展为能力词集。"""
    stop = set(rules["stopwords"])
    syn = rules["synonyms"]
    tokens = [t for t in _TOKEN_RE.findall(title.lower()) if t not in stop and len(t) > 1]
    terms: set[str] = set(tokens)
    for t in tokens:
        if t in syn:
            terms.update(syn[t])
        # 复数/派生轻量归一：去掉尾部 s / ed / ing
        for base in (t[:-1] if t.endswith("s") and len(t) > 3 else t,
                     t[:-2] if t.endswith("ed") and len(t) > 4 else t,
                     t[:-3] if t.endswith("ing") and len(t) > 5 else t):
            if base in syn:
                terms.update(syn[base])
    return terms


def _nova_target(matrix: dict) -> dict[str, str | None]:
    """upstream 文件名 → nova 类型全名（matrix.nova 为唯一法源）。"""
    m: dict[str, str | None] = {}
    for e in matrix["entries"]:
        m[e["upstream"]] = e.get("nova")
    return m


def build() -> dict:
    if not all(p.is_file() for p in (USAGE_MANIFEST, MATRIX_PATH, RULES_PATH, _latest_freeze())):
        raise SystemExit("前置缺失：usage-manifest / matrix / rules / api 冻结面")
    uman = json.loads(USAGE_MANIFEST.read_text(encoding="utf-8"))
    matrix = json.loads(MATRIX_PATH.read_text(encoding="utf-8"))
    rules = json.loads(RULES_PATH.read_text(encoding="utf-8"))
    api = json.loads(_latest_freeze().read_text(encoding="utf-8"))

    caps = _nova_capabilities(api)
    target = _nova_target(matrix)

    entries = []
    for f in uman["files"]:
        data = json.loads((USAGE_CACHE / f["file"]).read_text(encoding="utf-8"))
        stem = f["file"]  # e.g. QBtn.json
        nova = target.get(stem)
        nova_caps = caps.get(nova, set()) if nova else set()
        units = []
        for s in data["usage_sections"]:
            terms = _ability_terms(s["title"], rules)
            if nova is None:
                state = "NO_COUNTERPART"
                hits: list[str] = []
            else:
                hits = sorted(terms & nova_caps)
                state = "COVERED" if hits else "REVIEW"
            units.append({
                "id": s["id"],
                "title": s["title"],
                "group": s.get("group", ""),
                "example_count": s["example_count"],
                "state": state,
                "matched_caps": hits,
            })
        states = Counter(u["state"] for u in units)
        entries.append({
            "upstream": stem,
            "upstream_type": data.get("upstream_type"),
            "docs_url": data["docs_url"],
            "nova": nova,
            "unit_count": len(units),
            "example_total": sum(u["example_count"] for u in units),
            "by_state": {k: states.get(k, 0) for k in ("COVERED", "REVIEW", "NO_COUNTERPART")},
            "units": units,
        })

    all_units = [u for e in entries for u in e["units"]]
    by_state = Counter(u["state"] for u in all_units)
    with_nova = [e for e in entries if e["nova"]]
    covered = sum(e["by_state"]["COVERED"] for e in with_nova)
    applicable = sum(e["unit_count"] for e in with_nova)

    doc = {
        "schema": "nova-usage-parity-matrix/1",
        "pinned_version": PIN,
        "api_freeze": _latest_freeze().name,
        "usage_manifest_signature": uman["signature"],
        "matrix_signature": matrix.get("signature", ""),
        "rules_signature": _sha(RULES_PATH.read_bytes()),
        "honesty_boundary": rules["honesty_boundary"],
        "summary": {
            "quasar_items": len(entries),
            "items_with_nova": len(with_nova),
            "items_no_counterpart": len(entries) - len(with_nova),
            "usage_units": len(all_units),
            "example_total": sum(e["example_total"] for e in entries),
            "by_state": {k: by_state.get(k, 0) for k in ("COVERED", "REVIEW", "NO_COUNTERPART")},
            "coverage_of_applicable": round(covered / applicable, 6) if applicable else 0.0,
            "note": "COVERED=名称可机检命中，非像素级复刻；REVIEW=有类型需人工核验；NO_COUNTERPART=无Nova类型。零虚报。",
        },
        "entries": entries,
        "generated_at": datetime.now().astimezone().isoformat(timespec="seconds"),
    }
    doc["signature"] = _stable_signature(doc)
    return doc


def render_view(doc: dict) -> str:
    s = doc["summary"]
    L: list[str] = []
    L.append("# Quasar Usage 用法逐项对标台账")
    L.append("")
    L.append("> 生成物，禁手改。法源：`upstream/usage-manifest-2.35.5.json`（真实抓取）")
    L.append("> + `parity/matrix.json`（nova 映射）+ `api` 冻结面（能力词）+ `parity/usage_rules.json`（手写规则）。")
    L.append(f"> 签名 `{doc['signature'][:16]}…` · pinned {doc['pinned_version']} · {doc['api_freeze']}")
    L.append("")
    L.append("## 口径（诚实边界，零虚报）")
    L.append("")
    for b in doc["honesty_boundary"]:
        L.append(f"- {b}")
    L.append("")
    L.append("## 总览")
    L.append("")
    L.append("| 指标 | 值 |")
    L.append("|---|---|")
    L.append(f"| Quasar 项 | {s['quasar_items']} |")
    L.append(f"| 有 Nova 对应类型 | {s['items_with_nova']} |")
    L.append(f"| 无 Nova 对应类型 | {s['items_no_counterpart']} |")
    L.append(f"| Usage 用法单元 | {s['usage_units']} |")
    L.append(f"| 用法示例锚点 | {s['example_total']} |")
    L.append(f"| COVERED（可机检命中） | {s['by_state']['COVERED']} |")
    L.append(f"| REVIEW（有类型需人工核验） | {s['by_state']['REVIEW']} |")
    L.append(f"| NO_COUNTERPART（无类型） | {s['by_state']['NO_COUNTERPART']} |")
    L.append(f"| 适用域内机检覆盖率 | {s['coverage_of_applicable'] * 100:.2f}% |")
    L.append("")
    L.append("## 逐项明细")
    L.append("")
    L.append("| Quasar | 类型 | Nova 类型 | 单元 | COVERED | REVIEW | NO_COUNTERPART |")
    L.append("|---|---|---|---|---|---|---|")
    for e in doc["entries"]:
        b = e["by_state"]
        L.append(f"| `{e['upstream'].replace('.json','')}` | {e['upstream_type']} | "
                 f"`{e['nova'] or '—'}` | {e['unit_count']} | {b['COVERED']} | {b['REVIEW']} | {b['NO_COUNTERPART']} |")
    L.append("")
    L.append("## GAP 待打磨候选（REVIEW / NO_COUNTERPART，按单元数降序）")
    L.append("")
    L.append("> 仅列候选，改不改由 CSA 拍板；本页不虚报任何能力为已完现。")
    L.append("")
    cand = sorted((e for e in doc["entries"]
                   if e["by_state"]["REVIEW"] or e["by_state"]["NO_COUNTERPART"]),
                  key=lambda e: -(e["by_state"]["REVIEW"] + e["by_state"]["NO_COUNTERPART"]))
    L.append("| Quasar | Nova 类型 | REVIEW 单元（需核验） |")
    L.append("|---|---|---|")
    for e in cand[:40]:
        reviews = [u["title"] for u in e["units"] if u["state"] == "REVIEW"]
        show = "、".join(reviews[:6]) + ("…" if len(reviews) > 6 else "") if reviews else "（无类型）"
        L.append(f"| `{e['upstream'].replace('.json','')}` | `{e['nova'] or '—'}` | {show} |")
    L.append("")
    L.append("---")
    L.append("")
    L.append("幂等校验：`python scripts/gen_usage_matrix.py --check`。发布归 CSA。")
    return "\n".join(L) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    doc = build()
    view = render_view(doc)
    if args.check:
        if not OUT_JSON.is_file() or not OUT_VIEW.is_file():
            print("check 失败：产物不存在", file=__import__("sys").stderr)
            return 1
        disk_json = json.loads(OUT_JSON.read_text(encoding="utf-8"))
        disk_view = OUT_VIEW.read_text(encoding="utf-8")
        # 排除时间戳差异：比对签名与视图全文
        sig_ok = disk_json.get("signature") == doc["signature"]
        view_ok = disk_view == view
        if not sig_ok or not view_ok:
            print(f"check 失败：签名 {'OK' if sig_ok else 'BAD'} / 视图 {'OK' if view_ok else 'BAD'}",
                  file=__import__("sys").stderr)
            return 1
        print(f"check PASS：签名 {doc['signature'][:16]}… · 视图全文一致")
        return 0
    OUT_JSON.write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    OUT_VIEW.write_text(view, encoding="utf-8")
    s = doc["summary"]
    print(f"生成：{s['quasar_items']} 项 · {s['usage_units']} 用法单元 · "
          f"COVERED {s['by_state']['COVERED']} / REVIEW {s['by_state']['REVIEW']} / "
          f"NO_COUNTERPART {s['by_state']['NO_COUNTERPART']} · 签名 {doc['signature'][:16]}…")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
