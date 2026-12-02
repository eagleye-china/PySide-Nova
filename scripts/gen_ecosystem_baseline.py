#!/usr/bin/env python3
# scripts/gen_ecosystem_baseline.py
# T84 全生态对标：面外层 L0/L5/L6 + Flexbox patterns 可机检基线（唯一手写法源 → 生成器 → 视图）
"""从 ``parity/ecosystem_baseline.json`` 现读全部 assert，逐条现读磁盘校验，产出人读视图。

**为什么独立成门**：dist/api 的 156 条只覆盖 L1~L4，L0（设计语言）/ L5（工具层）/
L6（工程化）/ Flexbox patterns（CSS 类系统）在面外。T30 已实证只比 dist/api 会漏
humanStorageSize 三条边界变更。本生成器把这些面外层从「仅列出」变为「可机检基线」：

* 唯一手写法源 ``parity/ecosystem_baseline.json``：只列口径 / 阈值 / 事实源路径 / 变更 id，禁写实测值
* 现读：每条 assert 从磁盘现算（属性数 / 函数数 / 图标集数 / 导出数 / 变更登记 / 文件存在）
* 视图 ``docs/ECOSYSTEM_BASELINE.md``（生成物，禁手改，挂 mkdocs nav）
* ``--check``：五重幂等（法源签名 / 断言全真 / 视图字节 / 冻结面一致 / D4 一致）

用法::

    python scripts/gen_ecosystem_baseline.py            # 生成视图
    python scripts/gen_ecosystem_baseline.py --check    # 五重幂等校验（不写盘）

退出码：0 = 成功 / 一致；1 = 断言失败 / 幂等漂移；2 = 前置缺失。
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "parity" / "ecosystem_baseline.json"
VIEW = ROOT / "docs" / "ECOSYSTEM_BASELINE.md"
FREEZE = ROOT / "parity" / "governance_rules.json"
PIN = ROOT / "upstream" / "quasar-pin.json"


def _sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def stable_signature(obj: dict) -> str:
    """对法源正文（去掉 signature 字段）稳定签名，排序键 + 保留非 ASCII。"""
    clone = {k: v for k, v in obj.items() if k != "signature"}
    return _sha256(json.dumps(clone, sort_keys=True, ensure_ascii=False,
                              separators=(",", ":")).encode("utf-8"))


def _read(path: Path) -> str:
    if not path.exists():
        raise FileNotFoundError(str(path.relative_to(ROOT)))
    return path.read_text(encoding="utf-8")


def evaluate(assertion: dict, source_file: str) -> tuple[bool, str]:
    """现读磁盘执行一条断言，返回 (pass, 实测描述)。"""
    kind = assertion["kind"]
    path = ROOT / source_file

    # 目录 / 文件存在型断言不需要读取正文
    if kind == "scripts_min":
        names = [p.name for p in path.iterdir() if p.is_file()
                 and p.name.startswith(("check_", "gen_", "audit_", "run_"))
                 and p.suffix == ".py"]
        return len(names) >= assertion["threshold"], f"脚本 {len(names)} ≥ {assertion['threshold']}"

    if kind == "file_exists":
        p = ROOT / assertion["needle"]
        return p.exists(), f"{assertion['needle']} 存在={p.exists()}"

    if kind == "files_exist":
        base = path if path.is_dir() else path.parent
        missing = [x for x in assertion["needles"] if not (base / x).exists()]
        return not missing, "全部存在" if not missing else f"缺 {missing}"

    text = _read(path)

    if kind == "min_properties":
        n = len(set(re.findall(r"(?:readonly\s+)?property\s+\w+\s+(\w+)", text)))
        return n >= assertion["threshold"], f"属性 {n} ≥ {assertion['threshold']}"

    if kind == "min_functions":
        n = len(re.findall(r"function\s+\w+", text))
        return n >= assertion["threshold"], f"函数 {n} ≥ {assertion['threshold']}"

    if kind == "regex_count_min":
        n = len(re.findall(assertion["pattern"], text))
        return n >= assertion["threshold"], f"匹配 {n} ≥ {assertion['threshold']}"

    if kind == "qmldir_export_min":
        n = len(re.findall(r"^(?:singleton\s+)?Nova\w+\s+[\d.]+\s+\w+\.qml", text, re.MULTILINE))
        return n >= assertion["threshold"], f"导出 {n} ≥ {assertion['threshold']}"

    if kind == "contains":
        ok = assertion["needle"] in text
        return ok, f"含 `{assertion['needle']}`={ok}"

    if kind == "all_contains":
        missing = [x for x in assertion["needles"] if x not in text]
        return not missing, "全部含" if not missing else f"缺 {missing}"

    if kind == "json_key_exists":
        doc = json.loads(text)
        ok = assertion["needle"] in doc
        return ok, f"键 `{assertion['needle']}`={ok}"

    if kind == "change_registered":
        doc = json.loads(text)
        ids = {c["id"] for c in doc["changes"]}
        ok = assertion["change_id"] in ids
        return ok, f"变更 `{assertion['change_id']}` 登记={ok}"

    if kind == "changes_registered":
        doc = json.loads(text)
        ids = {c["id"] for c in doc["changes"]}
        missing = [c for c in assertion["change_ids"] if c not in ids]
        return not missing, "全部登记" if not missing else f"缺登记 {missing}"

    raise ValueError(f"未知断言类型：{kind}")


def evaluate_all(doc: dict) -> tuple[list[dict], int]:
    """现读全部断言，返回逐条结果与通过数。"""
    rows: list[dict] = []
    passed = 0
    for layer in doc["layers"]:
        for facet in layer["facets"]:
            src = facet["nova_source"]
            checks = [facet["assert"]] + facet.get("extra_asserts", [])
            for a in checks:
                try:
                    ok, fact = evaluate(a, a.get("source_override", src))
                except (FileNotFoundError, KeyError, ValueError, re.error) as exc:
                    ok, fact = False, f"ERROR {exc}"
                rows.append({
                    "layer": layer["id"], "facet": facet["id"], "kind": a["kind"],
                    "status": "PASS" if ok else "FAIL", "fact": fact,
                    "why": a["why"],
                })
                if ok:
                    passed += 1
    return rows, passed


def freeze_ok(doc: dict) -> bool:
    rules = json.loads(_read(FREEZE))
    want = doc["freeze_anchor"]
    got = rules["frozen_anchors"]
    return (want["version"] == got["version"] and want["types"] == got["types"]
            and want["fingerprint"] == got["fingerprint"])


def d4_ok(doc: dict) -> bool:
    pin = json.loads(_read(PIN))
    want = doc["d4"]
    return (pin["pinned_version"] == want["pinned_version"]
            and pin["observed_version"] == want["observed_version"])


def render(doc: dict, rows: list[dict], passed: int, sig: str) -> str:
    total = len(rows)
    lines = [
        "# 全生态可机检基线（L0 / L5 / L6 / Flexbox patterns）",
        "",
        f"<!-- ecosystem-signature: {sig} -->",
        "",
        ("> **生成物 · 禁手改**：由 `scripts/gen_ecosystem_baseline.py` 从唯一手写法源 "
         "`parity/ecosystem_baseline.json` 现读磁盘校验渲染；`--check` 五重幂等。"),
        (f"> **断言**：{passed}/{total} PASS · 冻结面 `{doc['freeze_anchor']['version']}` / "
         f"{doc['freeze_anchor']['types']} 类型 / `{doc['freeze_anchor']['fingerprint']}`。"),
        "",
        doc["purpose"],
        "",
        "## 1. 面外层逐断言核验",
        "",
        "| 层 | 面 | 断言 | 实测 | 状态 |",
        "|---|---|---|---|---|",
    ]
    for r in rows:
        lines.append(f"| {r['layer']} | `{r['facet']}` | {r['kind']} | {r['fact']} | "
                     f"{'✓' if r['status'] == 'PASS' else '✗ FAIL'} |")
    lines += ["", "## 2. 诚实边界（不计入组件覆盖率分子）", ""]
    for layer in doc["layers"]:
        for facet in layer["facets"]:
            if "honest_boundary" in facet:
                lines.append(f"- **`{facet['id']}`**：{facet['honest_boundary']}")
    lines += [
        f"- {doc['coverage_discipline']['honest_boundary']}",
        f"- {doc['coverage_discipline']['gap_is_lower_bound']}",
        "",
        "## 3. D4 上游版本口径",
        "",
        f"- pinned `{doc['d4']['pinned_version']}` / observed `{doc['d4']['observed_version']}`（法源 `upstream/quasar-pin.json`）。",
        f"- {doc['d4']['pin_policy']}",
        f"- 状态：{doc['d4']['status']}。",
        "",
        "## 4. 法源链",
        "",
    ]
    for k, v in doc["legal_sources"].items():
        lines.append(f"- `{k}`：`{v}`")
    lines += ["", "---", "",
              f"*签名 `{sig}` · `gen_ecosystem_baseline.py` 生成，`--check` 校验。*", ""]
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="全生态面外层可机检基线生成与校验")
    ap.add_argument("--check", action="store_true", help="五重幂等校验（不写盘）")
    args = ap.parse_args(argv)

    try:
        src_text = _read(SOURCE)
        doc = json.loads(src_text)
    except (OSError, json.JSONDecodeError) as exc:
        print(f"[eco] 法源读取失败：{exc} → rc 2")
        return 2

    sig = stable_signature(doc)
    rows, passed = evaluate_all(doc)
    f_ok, d_ok = freeze_ok(doc), d4_ok(doc)
    all_assert = passed == len(rows)

    if args.check:
        # 结构完整性：schema / 层 / 面 / 断言 / 法源链 不得悬空
        struct_ok = (
            doc.get("schema") == "nova-ecosystem-baseline/1"
            and bool(doc.get("layers"))
            and all(f.get("assert", {}).get("kind") and f.get("nova_source")
                    for layer in doc["layers"] for f in layer["facets"])
            and bool(doc.get("legal_sources")) and bool(doc.get("d4"))
        )
        view_head_ok = VIEW.exists() and f"ecosystem-signature: {sig}" in _read(VIEW)
        checks = {
            "1 法源结构完整": struct_ok,
            "2 断言全真": all_assert,
            "3 视图字节一致": VIEW.exists() and _read(VIEW) == render(doc, rows, passed, sig),
            "3b 视图签名在场": view_head_ok,
            "4 冻结面一致": f_ok,
            "5 D4 口径一致": d_ok,
        }
        bad = [k for k, v in checks.items() if not v]
        fails = [r for r in rows if r["status"] == "FAIL"]
        for r in fails:
            print(f"[eco] FAIL {r['layer']}/{r['facet']} {r['kind']}: {r['fact']}")
        print(f"[eco] --check {'PASS' if not bad else 'FAIL'} · 断言 {passed}/{len(rows)} · "
              f"冻结面={'OK' if f_ok else 'DRIFT'} · D4={'OK' if d_ok else 'DRIFT'} · "
              f"五重 {'全过' if not bad else '失败:' + ','.join(bad)}")
        return 0 if not bad else 1

    # 生成模式
    if not all_assert:
        print(f"[eco] 断言未全真（{passed}/{len(rows)}），拒绝生成视图 → rc 1")
        for r in rows:
            if r["status"] == "FAIL":
                print(f"  FAIL {r['layer']}/{r['facet']}: {r['fact']}")
        return 1

    # 法源是唯一手写法源，生成器禁回写；签名只标注在视图头部
    view = render(doc, rows, passed, sig)
    VIEW.parent.mkdir(parents=True, exist_ok=True)
    VIEW.write_text(view, encoding="utf-8")
    print(f"[eco] 生成完成 · 断言 {passed}/{len(rows)} PASS · "
          f"视图 {VIEW.relative_to(ROOT)} · signature={sig[:16]} · "
          f"冻结面={'OK' if f_ok else 'DRIFT'} · D4={'OK' if d_ok else 'DRIFT'}")
    return 0 if f_ok and d_ok else 1


if __name__ == "__main__":
    sys.exit(main())
