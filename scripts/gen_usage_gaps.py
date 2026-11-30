#!/usr/bin/env python3
# scripts/gen_usage_gaps.py
# Usage Parity 阶段三(前置)：REVIEW 分层复核 → 精确真缺口清单（零源码改动、零指纹重签）。
"""生成 ``parity/usage_gaps.json`` 与 ``docs/USAGE_GAP_REVIEW.md``（生成物，禁手改）。

**输入**：``parity/usage_matrix.json``（阶段二台账）+ ``parity/gap_review_rules.json``（唯一手写法源）
+ ``api`` 冻结面（能力词，自动探测）。

**四层归因（脚本计数，零编造）**：
  1. DOC_SHARED —— 同一 docs_url 下 (title) 重复的用法单元，只保留首现，其余标 mirrored。
  2. FRAMEWORK_SPECIFIC —— 标题命中框架特有词（router/scoped slot/QItem/native form…），合理面外。
  3. NAME_GAP —— 标题命中通用词（standard/basic/design/coloring…），属判定噪声、补法源即可。
  4. TRUE_GAP_CANDIDATE —— 有 Nova 类型、剔除以上后仍未机检命中的单元，待 CSA 核验确认。
  NO_COUNTERPART 单独归类（matrix.nova 为空），不计入打磨候选。

用法::
    python scripts/gen_usage_gaps.py
    python scripts/gen_usage_gaps.py --check

退出码：0 = 成功/一致；1 = 漂移；2 = 前置缺失。
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MATRIX = ROOT / "parity" / "usage_matrix.json"
RULES = ROOT / "parity" / "gap_review_rules.json"
OUT_JSON = ROOT / "parity" / "usage_gaps.json"
OUT_VIEW = ROOT / "docs" / "USAGE_GAP_REVIEW.md"


def _sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _stable_sig(doc: dict) -> str:
    stable = {k: v for k, v in doc.items() if k not in ("signature", "generated_at")}
    return _sha(json.dumps(stable, sort_keys=True, ensure_ascii=False).encode())


def _latest_freeze() -> Path:
    def key(p: Path):
        try:
            return tuple(int(x) for x in p.stem.split("-")[-1].split("."))
        except ValueError:
            return (0,)
    return sorted((ROOT / "api").glob("nova-api-*.json"), key=key)[-1]


def _nova_caps(api: dict) -> dict[str, list[str]]:
    out = {}
    for tname, t in api["types"].items():
        caps = set()
        for raw in list(t.get("props", [])) + list(t.get("signals", [])) + list(t.get("methods", [])):
            if isinstance(raw, str):
                caps.add(raw.split(":")[0].split("(")[0].strip())
        out[tname] = sorted(caps)
    return out


def _hit(text: str, markers: list[str]) -> str | None:
    low = text.lower()
    for m in markers:
        if m in low:
            return m
    return None


def build() -> dict:
    if not MATRIX.is_file() or not RULES.is_file() or not _latest_freeze().is_file():
        print("前置缺失", file=sys.stderr)
        raise SystemExit(2)
    mtx = json.loads(MATRIX.read_text(encoding="utf-8"))
    rules = json.loads(RULES.read_text(encoding="utf-8"))
    api = json.loads(_latest_freeze().read_text(encoding="utf-8"))
    caps = _nova_caps(api)
    fw = rules["framework_markers"]
    nm = rules["name_gap_hints"]

    # 文档复用：以 (docs_url, unit.title) 为键，首现保留
    seen: set[tuple[str, str]] = set()
    classified = []
    for e in mtx["entries"]:
        for u in e["units"]:
            key = (e["docs_url"], u["title"])
            if u["state"] == "COVERED":
                layer = "COVERED"
                reason = ""
            elif e["nova"] is None:
                layer = "NO_COUNTERPART"
                reason = "matrix.nova 为空（directive/plugin/面外）"
            elif key in seen:
                layer = "DOC_SHARED"
                reason = f"文档页 {e['docs_url'].split('quasar.dev')[-1]} 复用"
            else:
                fmark = _hit(u["title"], fw)
                if fmark:
                    layer = "FRAMEWORK_SPECIFIC"
                    reason = f"框架特有：{fmark}"
                elif _hit(u["title"], nm):
                    layer = "NAME_GAP"
                    reason = "通用词/判定噪声，补同义词法源即可"
                else:
                    layer = "TRUE_GAP_CANDIDATE"
                    reason = "有 Nova 类型、能力词未机检命中，待人工核验"
            if key not in seen:
                seen.add(key)
            classified.append({
                "upstream": e["upstream"].replace(".json", ""),
                "nova": e["nova"],
                "docs_url": e["docs_url"],
                "title": u["title"],
                "group": u.get("group", ""),
                "state": u["state"],
                "layer": layer,
                "reason": reason,
            })

    layers = Counter(c["layer"] for c in classified)

    # 真缺口候选按 Nova 类型聚合
    by_nova: dict[str, list[dict]] = defaultdict(list)
    for c in classified:
        if c["layer"] == "TRUE_GAP_CANDIDATE" and c["nova"]:
            by_nova[c["nova"]].append(c)
    candidates = []
    for nova, items in sorted(by_nova.items(), key=lambda x: -len(x[1])):
        titles = []
        for it in items:
            if it["title"] not in titles:
                titles.append(it["title"])
        candidates.append({
            "nova": nova,
            "unit_count": len(items),
            "unique_titles": titles[:20],
            "existing_caps_sample": caps.get(nova, [])[:25],
        })

    doc = {
        "schema": "nova-usage-gap-review/1",
        "usage_matrix_signature": mtx["signature"],
        "rules_signature": _sha(RULES.read_bytes()),
        "api_freeze": _latest_freeze().name,
        "honesty_boundary": rules["honesty_boundary"],
        "summary": {
            "total_units": len(classified),
            "by_layer": {k: layers.get(k, 0) for k in
                         ("COVERED", "NO_COUNTERPART", "DOC_SHARED", "FRAMEWORK_SPECIFIC", "NAME_GAP", "TRUE_GAP_CANDIDATE")},
            "true_gap_candidate_types": len(candidates),
            "note": "四层归因脚本计数；TRUE_GAP_CANDIDATE 为待核验候选非确认缺失。本层零源码改动、零指纹重签。",
        },
        "candidates": candidates,
        "classified": classified,
        "generated_at": datetime.now().astimezone().isoformat(timespec="seconds"),
    }
    doc["signature"] = _stable_sig(doc)
    return doc


def render(doc: dict) -> str:
    s = doc["summary"]
    b = s["by_layer"]
    L: list[str] = []
    L.append("# Quasar Usage · REVIEW 分层复核与真缺口清单")
    L.append("")
    L.append("> 生成物，禁手改。法源：`parity/usage_matrix.json` + `parity/gap_review_rules.json` + `api` 冻结面。")
    L.append(f"> 台账签名 `{doc['usage_matrix_signature'][:16]}…` · 本页签名 `{doc['signature'][:16]}…`")
    L.append("")
    L.append("> **本层零源码改动、零指纹重签**：先从 REVIEW 剥离框架差异与文档复用虚高，")
    L.append("> 剩下的真缺口候选交 CSA 确认后，才进入「改 QML + 重签 147 指纹」阶段。")
    L.append("")
    L.append("## 诚实边界")
    L.append("")
    for x in doc["honesty_boundary"]:
        L.append(f"- {x}")
    L.append("")
    L.append("## 分层结果")
    L.append("")
    L.append("| 层 | 单元数 | 含义 |")
    L.append("|---|---|---|")
    L.append(f"| COVERED | {b['COVERED']} | 能力词可机检命中 |")
    L.append(f"| NO_COUNTERPART | {b['NO_COUNTERPART']} | 无 Nova 类型（directive/plugin/面外），如实标注 |")
    L.append(f"| DOC_SHARED | {b['DOC_SHARED']} | Quasar 同页覆盖组件族，用法重复计数（如 23 个 QSpinner） |")
    L.append(f"| FRAMEWORK_SPECIFIC | {b['FRAMEWORK_SPECIFIC']} | Vue/Quasar 框架特有机制，Qt Quick 无对等，合理面外 |")
    L.append(f"| NAME_GAP | {b['NAME_GAP']} | 通用词/判定噪声，补同义词法源即可，不动源码 |")
    L.append(f"| **TRUE_GAP_CANDIDATE** | **{b['TRUE_GAP_CANDIDATE']}** | 有类型仍未命中，待人工核验的打磨候选 |")
    L.append(f"| 合计 | {s['total_units']} | |")
    L.append("")
    L.append("## 真缺口清单（按 Nova 类型逐项列出 · 待 CSA 确认）")
    L.append("")
    L.append(f"> {s['true_gap_candidate_types']} 个类型 / {b['TRUE_GAP_CANDIDATE']} 个用法单元。")
    L.append("> 每一条 = 一个 Quasar Usage 用法单元，已剔除框架差异 / 文档复用 / 命名噪声 / 无对应类型，")
    L.append("> 仍未机检命中该 Nova 类型的能力词。**候选 ≠ 确认缺失**；打磨前须人工或源码核验。")
    L.append("> 本节全部由脚本从 `parity/usage_gaps.json` 的 `classified` 计数渲染，零手写逐项结论。")
    L.append("")
    tg = [c for c in doc["classified"] if c["layer"] == "TRUE_GAP_CANDIDATE"]
    by_nova: dict[str, list[dict]] = defaultdict(list)
    for c in tg:
        by_nova[c["nova"]].append(c)
    order = sorted(by_nova.items(), key=lambda x: (-len(x[1]), x[0]))
    cat_types = Counter(n.split(".")[1] for n in by_nova)
    cat_units = Counter(c["nova"].split(".")[1] for c in tg)
    tier = Counter()
    for items in by_nova.values():
        k = len(items)
        tier["≥5" if k >= 5 else "3–4" if k >= 3 else "2" if k == 2 else "1"] += 1
    L.append("### 汇总（机检计数）")
    L.append("")
    L.append("| 模块 | 类型数 | 候选单元数 |")
    L.append("|---|---|---|")
    for cat, un in sorted(cat_units.items(), key=lambda x: -x[1]):
        L.append(f"| {cat} | {cat_types[cat]} | {un} |")
    L.append(f"| 合计 | {len(order)} | {len(tg)} |")
    L.append("")
    L.append("| 单元数分档 | 类型数 |")
    L.append("|---|---|")
    for t in ("≥5", "3–4", "2", "1"):
        L.append(f"| {t} | {tier[t]} |")
    L.append("")
    L.append("### 逐项明细（按候选单元数降序）")
    L.append("")
    caps_map = {c["nova"]: c["existing_caps_sample"] for c in doc["candidates"]}
    for idx, (nova, items) in enumerate(order, 1):
        ups = sorted({i["upstream"] for i in items})
        urls = sorted({i["docs_url"] for i in items})
        L.append(f"#### {idx}. `{nova}` · {len(items)} 单元 · Quasar: " +
                 "、".join(f"`{u}`" for u in ups))
        L.append("")
        if urls:
            L.append("文档页：" + "、".join(f"<{u}>" for u in urls))
            L.append("")
        cap = caps_map.get(nova, [])
        if cap:
            L.append("已有能力词（api 冻结面能力词集，最多 25 项）：" +
                     "、".join(f"`{x}`" for x in cap))
        else:
            L.append("已有能力词：api 冻结面该类型 `props/signals/methods` 均为空（如实标注，非据此判定缺失）。")
        L.append("")
        L.append("| # | 用法分组 | Quasar 用法标题 | 上游项 |")
        L.append("|---|---|---|---|")
        for j, it in enumerate(items, 1):
            L.append(f"| {j} | {it['group'] or '—'} | {it['title']} | `{it['upstream']}` |")
        L.append("")
    L.append("---")
    L.append("")
    L.append("幂等校验：`python scripts/gen_usage_gaps.py --check`。是否动 147 冻结面由 CSA 确认后授权。发布归 CSA。")
    return "\n".join(L) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    doc = build()
    view = render(doc)
    if args.check:
        if not OUT_JSON.is_file() or not OUT_VIEW.is_file():
            print("check 失败：产物不存在", file=sys.stderr)
            return 1
        dj = json.loads(OUT_JSON.read_text(encoding="utf-8"))
        dv = OUT_VIEW.read_text(encoding="utf-8")
        ok = dj.get("signature") == doc["signature"] and dv == view
        print(f"check {'PASS' if ok else 'FAIL'}：签名 {doc['signature'][:16]}… · 视图 {'一致' if dv == view else '漂移'}")
        return 0 if ok else 1
    OUT_JSON.write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    OUT_VIEW.write_text(view, encoding="utf-8")
    b = doc["summary"]["by_layer"]
    print(f"生成：真缺口候选 {b['TRUE_GAP_CANDIDATE']} 单元 / {doc['summary']['true_gap_candidate_types']} 类型"
          f" · DOC_SHARED {b['DOC_SHARED']} · FRAMEWORK {b['FRAMEWORK_SPECIFIC']} · NAME_GAP {b['NAME_GAP']}"
          f" · 签名 {doc['signature'][:16]}…")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
