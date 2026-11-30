#!/usr/bin/env python3
# scripts/run_governance_cadence.py
# T44 / S4 治理链一键离线周巡编排（执行器，不是调度器；不创建任何定时自动化任务）
"""把 ``parity/governance_rules.json::cadence_plan`` 变成可一键执行的产品。

**边界（与 upstream/cadence.json::non_goals / deferred_to_p3 一致）**：

* 本脚本是「一键执行器」，不是调度器；不创建 WorkBuddy automation、不写 crontab / 系统定时任务。
* 不挂 ``check_all.py --tier static``（静态恒 3/3）；T1 离线硬门按项目惯例单独跑。
* 只登记、不改代码 / 不升 pin / 不重签 / 不发布；D4 与 160/91 项欠账如实登记 DEFERRED，不计 FAIL。
* 周期自动化属 P3，须 CSA 单独授权后另行立项。

用法::

    python scripts/run_governance_cadence.py --list      # 只列周巡清单，不执行
    python scripts/run_governance_cadence.py --dry-run   # 同上（不写报告）
    python scripts/run_governance_cadence.py             # 执行全清单并写报告

产出（运行产物，含 generated_at，不参与 gen_*.py --check 幂等，类比 check_all.py --report）::

    reports/CADENCE_REPORT.md · reports/cadence_report.json

退出码：0 = 所有硬门 PASS；1 = 至少一道硬门 FAIL；2 = 法源前置缺失。
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RULES = ROOT / "parity" / "governance_rules.json"
REPORT_MD = ROOT / "reports" / "CADENCE_REPORT.md"
REPORT_JSON = ROOT / "reports" / "cadence_report.json"


def load_steps() -> tuple[dict, list[dict], list[dict]]:
    if not RULES.exists():
        raise FileNotFoundError(RULES)
    rules = json.loads(RULES.read_text(encoding="utf-8"))
    cad = rules["cadence_plan"]
    if cad["automation"] is not False:
        raise ValueError("cadence_plan.automation 必须为 false；本脚本不建定时自动化任务")
    return rules, cad["steps"], cad["known_deferred"]


def list_steps(steps: list[dict]) -> str:
    lines = ["治理链一键离线周巡清单", ""]
    for s in steps:
        lines.append(f"  [{s['id']}] {s['name']} · {len(s['commands'])} 条命令 · "
                     f"硬门={'是' if s['blocking'] else '否'}")
        for c in s["commands"]:
            lines.append(f"        {' '.join(c)}")
    return "\n".join(lines)


def run_steps(steps: list[dict]) -> tuple[list[dict], list[dict]]:
    results: list[dict] = []
    failures: list[dict] = []
    for s in steps:
        t0 = time.perf_counter()
        cmds: list[dict] = []
        for cmd in s["commands"]:
            c0 = time.perf_counter()
            proc = subprocess.run(
                [sys.executable, *cmd], check=False, cwd=str(ROOT),
                stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                encoding="utf-8", errors="replace",
            )
            rc = proc.returncode
            tail = "\n".join((proc.stdout or "").splitlines()[-12:])
            cmds.append({"cmd": " ".join(cmd), "rc": rc,
                         "seconds": round(time.perf_counter() - c0, 2),
                         "tail": tail if rc != 0 else ""})
            if rc != 0:
                failures.append({"step": s["id"], "cmd": " ".join(cmd), "rc": rc, "tail": tail})
        results.append({"id": s["id"], "name": s["name"], "blocking": s["blocking"],
                        "commands": cmds, "passed": all(c["rc"] == 0 for c in cmds),
                        "seconds": round(time.perf_counter() - t0, 2)})
    return results, failures


def render_report(rules: dict, results: list[dict], failures: list[dict],
                  deferred: list[dict], overall: int, generated_at: str) -> str:
    cad = rules["cadence_plan"]
    n_cmd = sum(len(s["commands"]) for s in cad["steps"])
    n_pass = sum(1 for r in results if r["passed"])
    elapsed = round(sum(r["seconds"] for r in results), 2)
    lines = [
        "# 治理链一键离线周巡报告（T44 / S4）",
        "",
        (f"> **运行产物**：`scripts/run_governance_cadence.py` 于 {generated_at} 生成；含时间戳，"
        "不参与 `gen_*.py --check` 幂等（与 `check_all.py --report` 同性质）。"),
        ("> **性质**：一键执行器，**不是调度器**；不创建定时自动化任务、不写 crontab、"
        "不挂 `check_all.py --tier static`（静态恒 3/3）、不升 pin、不联网、不发布。"),
        (f"> **法源**：`parity/governance_rules.json::cadence_plan`（`{cad['id']}`）→ "
        "`upstream/cadence.json`（D3 节奏口径，本层引用不修改）。"),
        "",
        "## 1. 汇总",
        "",
        (f"- 档位：**{len(results)}** · 命令：**{n_cmd}** · PASS：**{n_pass}** · "
        f"FAIL：**{len(results) - n_pass}** · 总耗时：**{elapsed}s**"),
        f"- 结论：**{'全绿（可放行）' if overall == 0 else '存在硬门 FAIL（阻断交付）'}** · 退出码 {overall}",
        f"- 节奏：{cad['cadence']} · automation = **false**",
        "",
        "## 2. 逐档结果",
        "",
        "| 档 | 项 | 命令数 | 结果 | 耗时 | 硬门 |",
        "|---|---|---|---|---|---|",
    ]
    for r in results:
        lines.append(f"| **{r['id']}** | {r['name']} | {len(r['commands'])} | "
                     f"{'✓ PASS' if r['passed'] else '✗ FAIL'} | {r['seconds']}s | "
                     f"{'是' if r['blocking'] else '否'} |")
    lines += ["", "## 3. 失败明细（无则为空）", ""]
    if failures:
        for f in failures:
            lines += [f"**`{f['cmd']}`** · rc={f['rc']}", "", "```text", f["tail"], "```", ""]
    else:
        lines.append("本轮全部命令 rc=0，无失败明细。")
    lines += ["", "## 4. 明确不进周巡", ""]
    for x in cad["excluded_from_weekly"]:
        lines.append(f"- {x}")
    lines += ["", "## 5. 已知欠账（DEFERRED，不计 FAIL、不自动清偿）", ""]
    for d in deferred:
        lines.append(f"- `{d['id']}` · `{d['status']}` · {d['detail']}")
    lines += [
        "",
        "## 6. 边界与交还控制权",
        "",
        ("零 QML / 零 `api/` / 零版本号 / 零重签 / 零发布；`1.12.0` / 147 / "
         "`bcfe4b9e5ea3e2c8` 零漂移。周巡只登记、不改代码；周期自动化属 P3，"
         "须 CSA 单独授权；commit / push / tag / PyPI / 站点归 CSA。"),
        "",
        "---",
        "",
        ("*报告由 `scripts/run_governance_cadence.py` 生成；逐档命令与失败明细同步写入 "
        "`reports/cadence_report.json`。*"),
        "",
    ]
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="T44 / S4 治理链一键离线周巡")
    ap.add_argument("--list", action="store_true", help="只列清单，不执行")
    ap.add_argument("--dry-run", action="store_true", help="只列清单，不执行、不写报告")
    args = ap.parse_args(argv)

    try:
        rules, steps, deferred = load_steps()
    except (OSError, ValueError, KeyError, json.JSONDecodeError) as exc:
        print(f"[cadence-run] 法源前置失败：{exc} → rc 2")
        return 2

    if args.list or args.dry_run:
        print(list_steps(steps))
        print(f"\n共 {len(steps)} 档 / {sum(len(s['commands']) for s in steps)} 条命令 · "
              f"automation=false · 未执行、未写报告")
        return 0

    results, failures = run_steps(steps)
    blocking_failed = [r for r in results if r["blocking"] and not r["passed"]]
    overall = 1 if blocking_failed else 0
    generated_at = datetime.now().astimezone().isoformat(timespec="seconds")

    payload = {
        "generated_at": generated_at,
        "cadence_id": rules["cadence_plan"]["id"],
        "automation": False,
        "interpreter": sys.executable,
        "overall_exit": overall,
        "steps": results,
        "failures": failures,
        "known_deferred": deferred,
        "summary": {"steps": len(results),
                    "commands": sum(len(s["commands"]) for s in steps),
                    "passed": sum(1 for r in results if r["passed"]),
                    "failed": sum(1 for r in results if not r["passed"]),
                    "elapsed_seconds": round(sum(r["seconds"] for r in results), 2)},
    }
    REPORT_JSON.parent.mkdir(parents=True, exist_ok=True)
    REPORT_JSON.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n",
                           encoding="utf-8")
    REPORT_MD.write_text(render_report(rules, results, failures, deferred, overall, generated_at),
                         encoding="utf-8")

    print(f"[cadence-run] {payload['summary']['passed']}/{payload['summary']['steps']} 档 PASS · "
          f"{payload['summary']['commands']} 条命令 · {payload['summary']['elapsed_seconds']}s · "
          f"rc={overall} · 已知欠账 {len(deferred)} 项 DEFERRED（不计 FAIL）")
    print(f"[cadence-run] 报告：{REPORT_MD.relative_to(ROOT)} · {REPORT_JSON.relative_to(ROOT)}")
    if blocking_failed:
        for r in blocking_failed:
            print(f"  [FAIL] {r['id']} {r['name']}")
    return overall


if __name__ == "__main__":
    sys.exit(main())
