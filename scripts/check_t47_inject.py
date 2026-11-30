#!/usr/bin/env python3
# scripts/check_t47_inject.py
# T47 additive 注入静态门禁（纯静态，无 QML 引擎）
"""校验 T47 注入的法源链闭合 / 守恒 / 非空壳 / 命名红线 / 状态镜像读取。"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

RULES = ROOT / "parity" / "t47_inject_rules.json"
T45 = ROOT / "parity" / "t45_members.json"
T46 = ROOT / "parity" / "t46_belonging.json"
PLAN = ROOT / "parity" / "t47_inject_plan.json"
VIEW = ROOT / "reports" / "T47_INJECT.md"
QML_ROOT = ROOT / "src" / "pyside_nova" / "qml" / "Nova"

ON_PREFIX_RE = re.compile(r"^on[A-Z]")


def _sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()[:16]


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="T47 注入静态门禁")
    ap.add_argument("--quiet", action="store_true")
    args = ap.parse_args(argv)

    checks: list[tuple[str, bool, str]] = []

    def ck(name: str, ok: bool, detail: str = "") -> None:
        checks.append((name, ok, detail))

    for p in (RULES, T45, T46, PLAN, VIEW):
        ck(f"文件存在 {p.name}", p.exists())

    if not all(c[1] for c in checks):
        for n, ok, d in checks:
            if not ok:
                print(f"  ✗ {n} {d}")
        print("T47 注入门禁：前置缺失")
        return 2

    rules = json.loads(RULES.read_text(encoding="utf-8"))
    t45 = json.loads(T45.read_text(encoding="utf-8"))
    t46 = json.loads(T46.read_text(encoding="utf-8"))
    plan = json.loads(PLAN.read_text(encoding="utf-8"))

    # 1. 法源 sha / 靶面签名
    ck("法源 sha 一致", plan["rules_sha"] == _sha(RULES))
    for key, path in (("t45_sha", T45), ("t46_sha", T46)):
        ck(f"靶面签名 {key}", plan["sources"][key] == _sha(path))

    # 2. 决策点 1~8 齐全
    ck("决策点 D1~D8 齐全", len(plan["decisions"]) == 8)

    # 3. 守恒
    s = plan["summary"]
    ck("T45 守恒 51", s["t45_needs_design"] == 51
       and s["t45_injected"] + s["t45_skipped"] == s["t45_needs_design"])
    ck("variant 守恒 15", s["variant_targets"] == 15
       and s["variants_injected"] + s["variant_orphan"] == s["variant_targets"])
    ck("DEFERRED 守恒 19", s["deferred_new_types"] == 19 == len(plan["deferred"]))
    # 继承撞名跳过：严格等于法源逐项声明，禁静默跳过凑数
    skip_entries = rules.get("inherit_collision_skip", {}).get("entries", [])
    expect_skips = {(e["nova"], e["name"]) for e in skip_entries}
    actual_skips = {(x["nova"], x["name"]) for x in plan["skipped"]}
    ck("additive 合计 = 注入 + variant",
       s["total_additive"] == s["t45_injected"] + s["variants_injected"])
    ck("variant_orphan 为 0", s["variant_orphan"] == 0)
    ck("skipped 严格等于法源继承撞名集",
       actual_skips == expect_skips and s["t45_skipped"] == len(expect_skips))

    # 4. 靶面现读交叉校验：NEEDS_DESIGN / ADD_VARIANT 计数
    ck("t45 现读 NEEDS_DESIGN=51",
       sum(1 for r in t45["rows"] if r["verdict"] == "NEEDS_DESIGN") == 51)
    ck("t46 现读 ADD_VARIANT=15",
       sum(1 for r in t46["rows"] if r["reason_code"] == "NO_VARIANT_IMPLEMENTATION") == 15)
    ck("t46 现读 NEW_*=19",
       sum(1 for r in t46["rows"]
           if r["proposal_kind"] in ("NEW_COMPONENT", "NEW_SERVICE", "NEW_BEHAVIOR")) == 19)

    # 5. 逐类型 QML：注入块 / 状态镜像真实读取 / 命名红线
    for nova, v in plan["types"].items():
        qml = ROOT / v["file"]
        ck(f"QML 存在 {nova.split('.')[-1]}", qml.exists())
        if not qml.exists():
            continue
        text = qml.read_text(encoding="utf-8")
        ts = nova.split(".")[-1]
        ck(f"注入块 {ts}", rules["injection"]["marker_start"] in text)
        mirror = f"t47Caps{ts}"
        ck(f"状态镜像 {mirror}", mirror in text and "readonly property var" in text)
        for p in v["properties"]:
            name = p["name"]
            ck(f"命名红线 {name}", not ON_PREFIX_RE.match(name))
            ck(f"镜像读取 {name}@{ts}", f'"{name}":' in text)
            ck(f"属性声明 {name}@{ts}",
               bool(re.search(rf"property\s+{re.escape(p['type'])}\s+{re.escape(name)}\b", text)))

    # 6. NovaSpinner variant：_variants 数组 + case 分支 phase 引用
    spinner = (QML_ROOT / "Controls" / "NovaSpinner.qml").read_text(encoding="utf-8")
    ck("variant 注入块", rules["variant_injection"]["marker_start"] in spinner)
    ck("_variants 数组扩展",
       all(f'"{v}"' in spinner for v in plan["variants"]))
    block = spinner.split(rules["variant_injection"]["marker_start"], 1)[-1]
    block = block.split(rules["variant_injection"]["marker_end"], 1)[0]
    ck("variant case 数 15", block.count("case \"") == 15)
    ck("variant phase 驱动", block.count("t ") >= 15 and "ctx." in block)

    # 7. 诚实边界
    ck("DEFERRED 如实登记", any("DEFERRED" in h for h in plan["honesty_boundary"]))
    ck("红线① 标注", any("名称覆盖" in h for h in plan["honesty_boundary"]))

    failed = [c for c in checks if not c[1]]
    if not args.quiet:
        for n, ok, d in checks:
            print(f"  {'✓' if ok else '✗'} {n} {d}")
    print(f"T47 注入门禁：{len(checks) - len(failed)}/{len(checks)} "
          f"{'PASS' if not failed else 'FAIL'}")
    return 0 if not failed else 1


if __name__ == "__main__":
    raise SystemExit(main())
