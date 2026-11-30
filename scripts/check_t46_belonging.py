#!/usr/bin/env python3
# scripts/check_t46_belonging.py
# T46 / S6 静态门禁：组件级归属判定 + 二级提案细分 + 账实校准 + 零回写/零重签边界
"""纯静态门禁（挂 ``check_all.py --tier dynamic``，static 恒 3/3 不动）。

校验 T46 法源链闭环、53/53 守恒与零悬空、二级提案细分守恒、账实校准（7/15 与 G 档差异）、
视图零节选、重签门禁、史料快照自洽，以及签名锚/冻结面 exact 对齐现行归档基线
（指针取自 governance_rules.json::ratchet_policy.baseline_body，T44/T47 基线降为史料）。

T47-A additive 重签后现盘冻结面已前移：冻结面快照类校验锚定生成物自身记录（禁圆场），
现行签名锚类校验对齐 T47 归档基线（calibration）。「零 QML / 零 api/ / 零版本号 /
零重签 / 零回写」为 T46 时点史料事实，不要求现盘复现。
所有数值从现盘 JSON 现读，禁硬编码。
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RULES = ROOT / "parity" / "t46_belonging_rules.json"
OUT = ROOT / "parity" / "t46_belonging.json"
VIEW = ROOT / "reports" / "T46_BELONGING.md"
BASELINE = ROOT / "parity" / "archive" / "t46-belonging-baseline-t46.json"
BREADTH = ROOT / "parity" / "breadth.json"
ARCHIVE_T44 = ROOT / "parity" / "archive" / "governance-baseline-t44.json"
ARCHIVE_T47 = ROOT / "parity" / "archive" / "governance-baseline-t47.json"
ARCHIVE_T45 = ROOT / "parity" / "archive" / "t45-members-baseline-t45.json"
ABOUT = ROOT / "src" / "pyside_nova" / "__about__.py"
GEN = ROOT / "scripts" / "gen_t46_belonging.py"


def jread(p: Path) -> dict:
    return json.loads(p.read_text(encoding="utf-8"))


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def latest_freeze() -> tuple[Path, dict]:
    files = sorted((ROOT / "api").glob("nova-api-*.json"),
                   key=lambda p: tuple(int(x) for x in p.stem[len("nova-api-"):].split(".")))
    return files[-1], jread(files[-1])


def current_baseline() -> dict:
    """现行归档基线（随 ``ratchet_policy.baseline_body`` 前移）。

    T49 calibration（2026-11-30）：原实现硬编码 ``governance-baseline-t47.json``，
    每次重签都会把本门禁判红——而门禁语义是「签名锚 / 冻结面 exact 锚 ≡ 现行基线」。
    T44 / T47 基线降为史料不回改，指针由 governance_rules 单一维护。
    """
    gov = jread(ROOT / "parity" / "governance_rules.json")
    rel = gov["ratchet_policy"]["baseline_body"].split("（")[0].strip()
    return jread(ROOT / rel)


def stable_sig(doc: dict) -> str:
    stable = {k: v for k, v in doc.items() if k not in ("signature", "generated_at")}
    return hashlib.sha256(json.dumps(stable, sort_keys=True, ensure_ascii=False).encode("utf-8")).hexdigest()


def run_generator_check() -> bool:
    r = subprocess.run([sys.executable, str(GEN), "--check"],
                       capture_output=True, text=True, cwd=ROOT, check=False)
    return r.returncode == 0


def report(checks: list[tuple[str, bool, str]], quiet: bool) -> int:
    failed = [(n, d) for n, ok, d in checks if not ok]
    passed = len(checks) - len(failed)
    if failed:
        for n, d in failed:
            print(f"[t46-gate] FAIL · {n} {d}")
        print(f"[t46-gate] {passed}/{len(checks)} 项通过")
        return 1
    if not quiet:
        for n, _, _ in checks:
            print(f"  ✓ {n}")
    print(f"[t46-gate] PASS · {passed}/{len(checks)} 项 · 史料快照自洽 + 签名锚对齐现行归档基线（零 QML/零 api/零升版为 T46 时点史料事实）")
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="T46 静态门禁")
    ap.add_argument("--quiet", action="store_true")
    args = ap.parse_args(argv)
    checks: list[tuple[str, bool, str]] = []

    def ck(name: str, ok: bool, detail: str = "") -> None:
        checks.append((name, bool(ok), detail))

    for p in (RULES, GEN, OUT, VIEW, BASELINE, BREADTH, ARCHIVE_T44, ARCHIVE_T47, ARCHIVE_T45, ABOUT):
        ck(f"存在 {p.relative_to(ROOT).as_posix()}", p.exists())
    if not all(x[1] for x in checks):
        return report(checks, args.quiet)

    rules, doc = jread(RULES), jread(OUT)
    view = VIEW.read_text(encoding="utf-8")
    baseline = jread(BASELINE)
    breadth = jread(BREADTH)
    cur_base = current_baseline()
    t45 = jread(ARCHIVE_T45)
    freeze_path, freeze = latest_freeze()

    # ── 法源链闭环 ──
    ck("法源 schema 正确", rules.get("schema") == "nova-t46-belonging/1")
    ck("生成物 schema 正确", doc.get("schema") == "nova-t46-belonging/1")
    ck("法源 sha 锁定", doc.get("rules_sha") == sha(RULES))
    ck("生成物签名自洽", doc.get("signature") == stable_sig(doc))
    ck("视图头部签名一致", doc["signature"] in view)
    ck("归档基线签名一致", baseline.get("signature") == doc["signature"])
    ck("生成器 --check 五重全过", run_generator_check())
    ck("法源内无逐项结论（禁手写）", "rows" not in rules)

    # ── 上游签名 / 冻结面零漂移（T49 calibration）──
    #  T46 生成物是 T46 时点史料：其中登记的 breadth 快照（矩阵签名 / B3 条数 / 未展开合计）
    #  不得随现盘前移改写 → 对自身归档基线自洽；现盘对照改为「单向棘轮」：
    #  组件级缺口只降不升（T49 新建 8 类型使 53 → 45，属真实收敛，记正向进度）。
    src = doc["sources"]
    snap0 = baseline["sources"]
    ck("breadth 上游清单签名现盘一致",
       src["breadth_upstream_manifest_signature"] == breadth["sources"]["upstream_manifest_signature"])
    ck("breadth 矩阵签名史料自洽", src["breadth_matrix_signature"] == snap0["breadth_matrix_signature"])
    ck("B3 条数史料自洽", src["breadth_summary_component_gap_entries"] == snap0["breadth_summary_component_gap_entries"])
    ck("unexpanded 合计史料自洽",
       src["breadth_summary_unexpanded_member_items"] == snap0["breadth_summary_unexpanded_member_items"])
    ck("组件级缺口只降不升（棘轮）",
       breadth["summary"]["component_gap_entries"] <= src["breadth_summary_component_gap_entries"],
       f"现盘 {breadth['summary']['component_gap_entries']} ≤ 史点 {src['breadth_summary_component_gap_entries']}")
    # 冻结面快照锚定生成物自身记录（T47-A calibration：不与重签后现盘硬比对）
    snap = baseline["sources"]
    ck("冻结面文件史料快照一致", src["freeze_file"] == snap["freeze_file"])
    ck("冻结面版本史料快照一致", src["freeze_version"] == snap["freeze_version"])
    ck("冻结面类型数史料快照一致", src["freeze_types"] == snap["freeze_types"])
    ck("冻结面指纹史料快照一致", src["freeze_fingerprint"] == snap["freeze_fingerprint"])

    # ── 守恒 / 零悬空 ──
    rows = doc["rows"]
    s = doc["summary"]
    ck("53 条全量守恒", len(rows) == s["total"] == 53)
    ck("53 行零悬空", all(r["verdict_state"] and r["reason_code"] and r["proposal_kind"] and r["evidence"] for r in rows))
    ck("可解释率 100%", s["zero_orphan"] is True)
    ck("by_state 求和守恒", sum(s["by_verdict_state"].values()) == len(rows))
    ck("by_reason_code 求和守恒", sum(s["by_reason_code"].values()) == len(rows))
    ck("by_proposal_kind 求和守恒", sum(s["by_proposal_kind"].values()) == len(rows))
    ck("unexpanded 合计守恒",
       s["unexpanded_sum"] == snap0["breadth_summary_unexpanded_member_items"],
       f"{s['unexpanded_sum']} ≡ 史点 {snap0['breadth_summary_unexpanded_member_items']}"
       f"（现盘 {breadth['summary']['unexpanded_member_items']} 为 T49 后可展开面，只降不升）")
    ck("additive 计数守恒", s["additive_pipeline_total"] == sum(1 for r in rows if r["requires_additive"]))

    # ── 判定合法性 ──
    allowed_state = {v["verdict_state"] for v in rules["verdict_rules"]}
    allowed_rc = {v["reason_code"] for v in rules["verdict_rules"]}
    ck("verdict_state 全部在法源内", {r["verdict_state"] for r in rows} <= allowed_state)
    ck("reason_code 全部在法源内", {r["reason_code"] for r in rows} <= allowed_rc)
    ck("proposal_kind 全部在法源内", {r["proposal_kind"] for r in rows} <= set(rules["proposal_kinds"]))
    ck("requires_additive 与 kind 一致",
       all(r["requires_additive"] == (r["proposal_kind"] != "N/A") for r in rows))
    actual_pk = {r["proposal_kind"]: sum(1 for x in rows if x["proposal_kind"] == r["proposal_kind"]) for r in rows}
    ck("by_proposal_kind 与 rows 一致", all(s["by_proposal_kind"].get(k) == v for k, v in actual_pk.items()))

    # ── 账实校准（账实不符必校准）──
    sc = doc["scope_calibration"]
    sc_actual_hit = sum(1 for r in rows if r["reason_code"] == "VARIANT_EQUIVALENT")
    sc_actual_miss = sum(1 for r in rows if r["reason_code"] == "NO_VARIANT_IMPLEMENTATION")
    sc_actual_total = sc_actual_hit + sc_actual_miss
    ck("QSpinner 命中数现盘一致", sc["spinner_variant_hit"] == sc_actual_hit)
    ck("QSpinner 未实现数现盘一致", sc["spinner_variant_miss"] == sc_actual_miss)
    ck("QSpinner 总数守恒", sc["spinner_upstream_total"] == sc_actual_total == 22)
    ck("8+22 史料不圆场", sc["csa_wording_variant"] and "史料" in sc["csa_wording_variant"])
    ck("ring 口径校准在案", "ring" in sc["ring_note"])
    ck("G 档差异如实登记", "14" in sc["g_tier_discrepancy"] and "独立议题" in sc["g_tier_discrepancy"])
    ck("账实校准说明在视图", "账实不符必校准" in view and "源码实扫" in view)

    # ── 对标锚点现读（法源链不留悬空）──
    anchors = rules["counterpart_anchors"]["anchors"]
    anchor_ups = {u for a in anchors for u in a["upstream"]}
    naive = [r for r in rows if r["reason_code"] == "SEMANTIC_EQUIVALENT"]
    ck("语义承接全部来自锚点", all(r["upstream"][:-5] in anchor_ups for r in naive))
    ck("对标锚点已现读校验", src["counterpart_anchors_verified"] == len(anchor_ups))

    # ── 视图零节选 ──
    missing = [i for i, r in enumerate(rows, 1)
               if f"| {i} | `{r['upstream']}` | `{r['upstream_type']}` |" not in view]
    ck("53 条视图零节选", not missing, f"缺 {len(missing)} 行")
    ck("五指标并列", all(k in view for k in ("名称机检", "行为固化", "机检固化", "P0 机检固化", "D1 收口可解释", "T46 归属判定可解释")))
    ck("禁单列漂亮数字声明", "禁止混算" in view and "禁止单列漂亮数字" in view)

    # ── 重签门禁 / 提案未执行 ──
    ck("重签门禁 PENDING_CSA", s["resign_gate"] == "PENDING_CSA")
    ck("级联清册引用非空", bool(rules["resign_chain"]["reference"]))
    ck("级联清册引用指向 T45", "t45_member_rules.json" in rules["resign_chain"]["reference"])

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
    ck("T45 归档基线不回改", t45["signature"] == jread(ROOT / "parity/t45_members.json")["signature"])
    # 史料不圆场：T46 判定本体锚定自身归档基线，未被 T47 覆写
    ck("T46 生成物签名与自身归档基线一致",
       doc["signature"] == baseline["signature"] and doc["sources"] == baseline["sources"])

    # ── cadence / 无越权自动化 ──
    ck("cadence automation=false", rules["cadence"]["automation"] is False)
    ck("t46 门挂 dynamic", rules["cadence"]["gate_tier"] == "dynamic")
    gen_src = GEN.read_text(encoding="utf-8")
    forbidden = (r"automation_update\s*\(", r"scheduleType\s*=", r"crontab\s+-",
                 r"Start-Process", r"subprocess\.Popen\s*\(")
    ck("无越权自动化调用", not any(re.search(x, gen_src) for x in forbidden))

    return report(checks, args.quiet)


if __name__ == "__main__":
    sys.exit(main())
