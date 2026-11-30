#!/usr/bin/env python3
# scripts/check_t45_members.py
# T45 / S5 静态门禁：补成员可补域判定 + 96 位例外全量清单 + 零回写/零重签边界
"""纯静态门禁（挂 ``check_all.py --tier dynamic``，static 恒 3/3 不动）。

校验 T45 法源链闭环、逐项守恒与零悬空、口径校准、视图零节选、注入计划未执行、
史料快照自洽，以及签名锚/冻结面 exact 对齐现行归档基线
（指针取自 governance_rules.json::ratchet_policy.baseline_body，T44/T47 基线降为史料）。

T47-A additive 重签后现盘 d1/behavior/冻结面已前移：史料快照类校验锚定生成物
自身记录（禁圆场），现行签名锚类校验对齐 T47 归档基线（calibration）。
「零 QML / 零 api/ / 零版本号 / 零重签 / 零回写」为 T45 时点史料事实，不要求现盘复现。
所有数值从现盘 JSON 现读，禁硬编码。
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RULES = ROOT / "parity" / "t45_member_rules.json"
OUT = ROOT / "parity" / "t45_members.json"
VIEW = ROOT / "reports" / "T45_MEMBERS.md"
BASELINE = ROOT / "parity" / "archive" / "t45-members-baseline-t45.json"
ARCHIVE_T44 = ROOT / "parity" / "archive" / "governance-baseline-t44.json"
ARCHIVE_T47 = ROOT / "parity" / "archive" / "governance-baseline-t47.json"
D1 = ROOT / "parity" / "d1_adjudication.json"
BEHAVIOR = ROOT / "parity" / "behavior_matrix.json"
ABOUT = ROOT / "src" / "pyside_nova" / "__about__.py"
GEN = ROOT / "scripts" / "gen_t45_members.py"


def jread(p: Path) -> dict:
    return json.loads(p.read_text(encoding="utf-8"))


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def latest_freeze() -> tuple[Path, dict]:
    files = sorted((ROOT / "api").glob("nova-api-*.json"),
                   key=lambda p: tuple(int(x) for x in p.stem.split("-")[-1].split(".")))
    return files[-1], jread(files[-1])


def run_generator_check() -> bool:
    r = subprocess.run([sys.executable, str(GEN), "--check"],
                       capture_output=True, text=True, cwd=ROOT, check=False)
    return r.returncode == 0


def current_baseline() -> dict:
    """现行归档基线（随 ``ratchet_policy.baseline_body`` 前移）。

    T49 calibration（2026-11-30）：原实现硬编码 ``governance-baseline-t47.json``，
    每次重签都会把本门禁判红——而门禁语义是「签名锚 / 冻结面 exact 锚 ≡ 现行基线」。
    T44 / T47 基线降为史料不回改，指针由 governance_rules 单一维护。
    """
    gov = jread(ROOT / "parity" / "governance_rules.json")
    rel = gov["ratchet_policy"]["baseline_body"].split("（")[0].strip()
    return jread(ROOT / rel)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="T45 静态门禁")
    ap.add_argument("--quiet", action="store_true", help="只输出结论行")
    args = ap.parse_args(argv)

    checks: list[tuple[str, bool, str]] = []

    def ck(name: str, ok: bool, detail: str = "") -> None:
        checks.append((name, bool(ok), detail))

    # ── 前置存在性 ──
    for p in (RULES, GEN, OUT, VIEW, BASELINE, ARCHIVE_T44, ARCHIVE_T47, D1, BEHAVIOR, ABOUT):
        ck(f"存在 {p.relative_to(ROOT).as_posix()}", p.exists())

    if not all(x[1] for x in checks):
        return report(checks, args.quiet)

    rules, doc = jread(RULES), jread(OUT)
    view = VIEW.read_text(encoding="utf-8")
    baseline = jread(BASELINE)
    cur_base = current_baseline()
    d1 = jread(D1)
    freeze_path, freeze = latest_freeze()

    # ── 法源链闭环 ──
    ck("法源 schema 正确", rules.get("schema") == "nova-t45-members/1")
    ck("生成物 schema 正确", doc.get("schema") == "nova-t45-members/1")
    ck("法源 sha 锁定", doc.get("rules_sha") == sha(RULES))
    ck("生成物签名自洽", doc.get("signature") == stable_sig(doc))
    ck("视图头部签名一致", doc["signature"] in view)
    ck("归档基线签名一致", baseline.get("signature") == doc["signature"])
    ck("生成器 --check 五重全过", run_generator_check())
    ck("法源内无逐项结论（禁手写）", "rows" not in rules and "exceptions" not in rules)

    # ── 史料快照自洽（T47-A calibration：锚定生成物自身快照，不与重签后现盘硬比对）──
    src = doc["sources"]
    snap = baseline["sources"]
    ck("d1 签名史料快照一致", src["d1_signature"] == snap["d1_signature"])
    ck("behavior 签名史料快照一致", src["behavior_signature"] == snap["behavior_signature"])
    ck("冻结面文件史料快照一致", src["freeze_file"] == snap["freeze_file"])
    ck("冻结面版本史料快照一致", src["freeze_version"] == snap["freeze_version"])
    ck("冻结面类型数史料快照一致", src["freeze_types"] == snap["freeze_types"])
    ck("冻结面指纹史料快照一致", src["freeze_fingerprint"] == snap["freeze_fingerprint"])

    # ── 守恒 / 零悬空 ──
    rows, exceptions = doc["rows"], doc["exceptions"]
    s, sc = doc["summary"], doc["scope_calibration"]
    ck("TRUE_GAP 全量守恒", len(rows) == s["true_gap_total"])
    ck("例外位全量守恒", len(exceptions) == s["exception_total"])
    ck("160 行零悬空", all(r["verdict"] and r["reason_code"] and r["evidence"] for r in rows))
    ck("96 行零悬空", all(r["member"] and r["type_file"] and r["verdict"] and r["evidence_why"] for r in exceptions))
    ck("可解释率 100%", s["explainability"] == 1.0 and s["zero_orphan"] is True)
    ck("by_verdict 求和守恒", sum(s["by_verdict"].values()) == len(rows))
    ck("by_facet 求和守恒", sum(s["by_facet"].values()) == len(rows))
    ck("by_nova 求和守恒", sum(s["by_nova"].values()) == len(rows))
    ck("exception_by_verdict 求和守恒", sum(s["exception_by_verdict"].values()) == len(exceptions))

    # ── 判定合法性 ──
    allowed = {v["verdict"] for v in rules["verdict_rules"]}
    ck("verdict 全部在法源定义内", {r["verdict"] for r in rows} <= allowed)
    actual_ex = set(sc["other_verdicts"]) | {"NO_RENDER_TARGET"}
    ck("例外 verdict 史料快照一致", {r["verdict"] for r in exceptions} == actual_ex)
    ck("requires_additive 与法源一致",
       all(r["requires_additive"] == next(v["requires_additive"] for v in rules["verdict_rules"] if v["verdict"] == r["verdict"])
           for r in rows))
    ck("wirable_additive 与 rows 一致",
       s["wirable_additive"] == sum(1 for r in rows if r["verdict"] == "WIRABLE_ADDITIVE"))
    ck("requires_additive_count 与 rows 一致",
       s["requires_additive_count"] == sum(1 for r in rows if r["requires_additive"]))

    # ── 口径校准（账实不符必校准；史料内部自洽，不取重签后 behavior）──
    strict_actual = sum(1 for r in exceptions if r["verdict"] == "NO_RENDER_TARGET")
    ck("严格 NO_RENDER_TARGET 史料快照一致", sc["no_render_target_strict"] == strict_actual)
    ck("例外总数史料快照一致", sc["exception_total"] == len(exceptions))
    ck("其它 verdict 拆分守恒", sum(sc["other_verdicts"].values()) == sc["exception_total"] - strict_actual)
    ck("口径校准说明在视图", "账实不符必校准" in view and "严格" in view)

    # ── 视图零节选 ──
    missing_ex = [i for i, r in enumerate(exceptions, 1)
                  if f"| {i} | `{r['member']}` | `{r['type_file']}` | `{r['verdict']}` |" not in view]
    ck("96 位视图零节选", not missing_ex, f"缺 {len(missing_ex)} 行")
    grouped: dict[str, list[dict]] = defaultdict(list)
    for r in rows:
        grouped[r["nova"]].append(r)
    missing_rows = []
    for nova, group in grouped.items():
        for i, r in enumerate(group, 1):
            if f"| {i} | `{r['facet']}` | `{r['name']}` | `{r['target_name']}` |" not in view:
                missing_rows.append((nova, r["facet"], r["name"]))
    ck("160 项视图零节选", not missing_rows, f"缺 {len(missing_rows)} 行")
    ck("五指标并列", all(k in view for k in ("名称机检", "行为固化（全局）", "机检固化", "P0 机检固化", "D1 收口可解释", "T45 可补域可解释")))
    ck("禁单列漂亮数字声明", "禁止混算" in view and "禁止单列漂亮数字" in view)

    # ── 注入计划未执行 / 重签门禁 ──
    plan = doc["injection_plan"]
    ck("注入计划 planned_not_applied", plan["status"] == "planned_not_applied")
    ck("注入契约禁空壳", "空" in plan["contract"]["no_shell"] and "禁止" in plan["contract"]["no_shell"])
    ck("重签门禁 PENDING_CSA", s["resign_gate"] == "PENDING_CSA")
    ck("级联清册非空", len(doc["resign_chain"]["generators_must_rerun"]) > 0
       and len(doc["resign_chain"]["handwritten_version_chain"]) > 0)
    ck("注入目标与 WIRABLE 一致", len(plan["wirable_targets"]) == s["wirable_additive"])

    # ── 签名锚 / 冻结面 exact 对齐现行归档基线（T44 / T47 仅留存史料）──
    governance = jread(ROOT / "parity" / "governance_rules.json")
    anchor_map = {a["id"]: a["source"] for a in governance["signature_anchors"]}
    sig_ok = True
    for aid, rel in anchor_map.items():
        now = jread(ROOT / rel).get("signature", "")
        if now != cur_base["signatures"].get(aid):
            sig_ok = False
    ck("6 份生成物签名对齐现行基线", sig_ok)
    fz = cur_base["freeze"]
    ck("冻结面 exact 锚对齐现行基线",
       freeze["apiVersion"] == fz["version"] and len(freeze["types"]) == fz["types"]
       and freeze["fingerprint"] == fz["fingerprint"])
    ver = re.search(r'__version__\s*=\s*"([^"]+)"', ABOUT.read_text(encoding="utf-8")).group(1)
    ck("包版本与现行冻结面一致", ver == freeze["apiVersion"])
    ck("api/ 最高冻结面与现行锚一致",
       freeze_path.name == "nova-api-" + freeze["apiVersion"] + ".json")
    ck("T43 scope_patch 保持 proposed_not_applied",
       d1.get("scope_patch_proposal", {}).get("status") == "proposed_not_applied")
    # 史料不圆场：T45 判定本体锚定自身归档基线，未被 T47 覆写
    ck("T45 生成物签名与自身归档基线一致",
       doc["signature"] == baseline["signature"] and doc["sources"] == baseline["sources"])

    # ── cadence / 无越权自动化 ──
    ck("cadence automation=false", rules["cadence"]["automation"] is False)
    ck("t45 门挂 dynamic", rules["cadence"]["gate_tier"] == "dynamic")
    gen_src = GEN.read_text(encoding="utf-8")
    # 修订原则：只检「实现方」生成器，不检检查器自身（forbidden 字面量在检查器内，
    # 与 T44 同类误伤）；按调用形态而非自然语言声明检查。
    forbidden = (r"automation_update\s*\(", r"scheduleType\s*=", r"crontab\s+-",
                 r"Start-Process", r"subprocess\.Popen\s*\(")
    ck("无越权自动化调用", not any(re.search(x, gen_src) for x in forbidden))

    return report(checks, args.quiet)


def stable_sig(doc: dict) -> str:
    stable = {k: v for k, v in doc.items() if k not in ("signature", "generated_at")}
    return hashlib.sha256(json.dumps(stable, sort_keys=True, ensure_ascii=False).encode("utf-8")).hexdigest()


def report(checks: list[tuple[str, bool, str]], quiet: bool) -> int:
    failed = [(n, d) for n, ok, d in checks if not ok]
    passed = len(checks) - len(failed)
    if failed:
        for n, d in failed:
            print(f"[t45-gate] FAIL · {n} {d}")
        print(f"[t45-gate] {passed}/{len(checks)} 项通过")
        return 1
    if not quiet:
        for n, _, _ in checks:
            print(f"  ✓ {n}")
    print(f"[t45-gate] PASS · {passed}/{len(checks)} 项 · 史料快照自洽 + 签名锚对齐现行归档基线（零 QML/零 api/零升版为 T45 时点史料事实）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
