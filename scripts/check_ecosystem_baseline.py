#!/usr/bin/env python3
# scripts/check_ecosystem_baseline.py
# T84 全生态对标 · 面外层可机检门禁（独立成门，不挂 check_all，static 3/3 不动）
"""校验 Quasar 全生态对标的面外层 L0/L5/L6 + Flexbox patterns 基线自洽。

**为什么不挂 check_all**：与 ``check_parity_ops.py`` 同先例——P1/P2 的 19 项门禁口径
已冻结，本门独立成门、单独跑，保证既有 static 3/3 与 dynamic 门零改动。

校验项：

* 法源 ``parity/ecosystem_baseline.json`` 七层面外声明齐全（L0/L5/L6 + Flexbox）
* 生成器 ``gen_ecosystem_baseline.py --check`` 五重幂等 + 全部磁盘断言为真
* 诚实边界：面外层不计入组件覆盖率分子、Flexbox 缺口如实挂账
* D4 pinned/observed 与唯一事实源 ``upstream/quasar-pin.json`` 一致
* 冻结面 exact 锚与 ``governance_rules.json`` 一致

用法::

    python scripts/check_ecosystem_baseline.py            # 明细
    python scripts/check_ecosystem_baseline.py --quiet    # 仅结论

退出码：0 = 全 PASS；1 = 任一 FAIL；2 = 前置缺失。
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "parity" / "ecosystem_baseline.json"
GEN = ROOT / "scripts" / "gen_ecosystem_baseline.py"
PIN = ROOT / "upstream" / "quasar-pin.json"
RULES = ROOT / "parity" / "governance_rules.json"
VIEW = ROOT / "docs" / "ECOSYSTEM_BASELINE.md"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="全生态面外层可机检门禁")
    ap.add_argument("--quiet", action="store_true")
    args = ap.parse_args(argv)

    for p in (SOURCE, GEN, PIN, RULES, VIEW):
        if not p.exists():
            print(f"[eco-gate] 前置缺失：{p.relative_to(ROOT)} → rc 2")
            return 2

    doc = json.loads(SOURCE.read_text(encoding="utf-8"))
    results: list[tuple[str, bool, str]] = []

    # 1 七层面外声明齐全
    layer_ids = {l["id"] for l in doc["layers"]}
    need = {"L0", "L5", "L6", "L0-flexbox"}
    ok = need <= layer_ids and all(l["in_dist_api"] is False for l in doc["layers"])
    results.append(("面外层声明齐全 L0/L5/L6/Flexbox", ok, f"现读 {sorted(layer_ids)}"))

    # 2 生成器五重幂等 + 全部磁盘断言
    proc = subprocess.run([sys.executable, str(GEN), "--check"],
                          check=False, cwd=ROOT, capture_output=True, text=True, encoding="utf-8")
    detail = (proc.stdout or proc.stderr or "").strip().splitlines()
    results.append(("生成器 --check 五重幂等 + 断言全真", proc.returncode == 0,
                    detail[-1] if detail else "无输出"))

    # 3 诚实边界（面外不算分子 + Flexbox 缺口挂账）
    cd = doc["coverage_discipline"]
    honest = "不计入" in cd["honest_boundary"] and "Flexbox" in cd["gap_is_lower_bound"]
    fx = next((l for l in doc["layers"] if l["id"] == "L0-flexbox"), None)
    honest = honest and bool(fx and any("honest_boundary" in f for f in fx["facets"]))
    results.append(("诚实边界：面外不算分子 / Flexbox 缺口挂账", honest, ""))

    # 4 D4 口径一致
    pin = json.loads(PIN.read_text(encoding="utf-8"))
    d4 = doc["d4"]
    ok = (pin["pinned_version"] == d4["pinned_version"]
          and pin["observed_version"] == d4["observed_version"])
    results.append(("D4 pinned/observed 与唯一事实源一致", ok,
                    f"{pin['pinned_version']}/{pin['observed_version']}"))

    # 5 冻结面 exact 锚一致
    rules = json.loads(RULES.read_text(encoding="utf-8"))
    fa = doc["freeze_anchor"]
    ga = rules["frozen_anchors"]
    ok = all(fa[k] == ga[k] for k in ("version", "types", "fingerprint"))
    results.append(("冻结面 exact 锚与治理法源一致", ok,
                    f"{ga['version']}/{ga['types']}/{ga['fingerprint']}"))

    passed = sum(1 for _, ok, _ in results if ok)
    all_ok = passed == len(results)
    if not args.quiet:
        for name, ok, fact in results:
            print(f"  [{'OK ' if ok else 'FAIL'}] {name}" + (f" · {fact}" if fact else ""))
    print(f"[eco-gate] {'PASS' if all_ok else 'FAIL'} · {passed}/{len(results)} 项 · "
          f"面外层 L0/L5/L6/Flexbox 可机检 · 不挂 check_all（static 3/3 不动）")
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())
