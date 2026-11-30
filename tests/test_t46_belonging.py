#!/usr/bin/env python3
# tests/test_t46_belonging.py
# T46 / S6 验收子集：法源链闭环 · 53/53 守恒 · 账实校准 · 视图零节选 · 零回写零重签
"""纯静态 pytest 子集，不创建 QML 引擎（避开坑位 42/48/49）。

子进程调用生成器 / 门禁，父进程只读 JSON 与视图；全部数值从现盘现读，禁硬编码。

T47-A calibration：现行签名锚对齐 T47 归档基线；「零回写」为 T46 时点史料事实，
以生成物自身归档基线校验，不要求现盘复现 1.12.0。
"""
from __future__ import annotations

import json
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
ARCHIVE_T47 = ROOT / "parity" / "archive" / "governance-baseline-t47.json"  # 史料
ARCHIVE_T45 = ROOT / "parity" / "archive" / "t45-members-baseline-t45.json"
GEN = ROOT / "scripts" / "gen_t46_belonging.py"
GATE = ROOT / "scripts" / "check_t46_belonging.py"


def _current_baseline() -> dict:
    """现行归档基线（随 `ratchet_policy.baseline_body` 指针前移）。

    T49 校准：原实现硬编码 `governance-baseline-t47.json`，每次重签都会把断言判红；
    本文件校验的是「签名锚 / 冻结面 exact 锚 ≡ 现行基线」，故改读指针。
    T44 / T47 / T49 基线降为史料不回改。
    """
    gov = jread(ROOT / "parity" / "governance_rules.json")
    rel = gov["ratchet_policy"]["baseline_body"].split("（")[0].strip()
    return jread(ROOT / rel)


def jread(p: Path) -> dict:
    return json.loads(p.read_text(encoding="utf-8"))


def run(script: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run([sys.executable, str(script), *args], capture_output=True,
                          text=True, cwd=ROOT, check=False)


def test_generator_chain_is_closed() -> None:
    """唯一手写法源 → 生成器 → 三件生成物 → --check 五重幂等闭环。"""
    r = run(GEN, "--check")
    assert r.returncode == 0, r.stdout + r.stderr
    for p in (RULES, GEN, OUT, VIEW, BASELINE):
        assert p.exists(), f"法源链缺失：{p}"
    doc = jread(OUT)
    assert doc["schema"] == "nova-t46-belonging/1"
    assert jread(RULES)["schema"] == "nova-t46-belonging/1"
    assert doc["signature"] in VIEW.read_text(encoding="utf-8")
    assert jread(BASELINE)["signature"] == doc["signature"]


def test_full_conservation_and_zero_dangling() -> None:
    """53 条全量守恒，逐行带 verdict_state / reason_code / proposal_kind / evidence，零悬空。"""
    doc = jread(OUT)
    s = doc["summary"]
    rows = doc["rows"]
    assert len(rows) == s["total"] == 53
    assert sum(s["by_verdict_state"].values()) == len(rows)
    assert sum(s["by_reason_code"].values()) == len(rows)
    assert sum(s["by_proposal_kind"].values()) == len(rows)
    assert all(r["verdict_state"] and r["reason_code"] and r["proposal_kind"] and r["evidence"]
               for r in rows)
    assert s["zero_orphan"] is True


def test_unexpanded_sum_matches_breadth() -> None:
    """unexpanded 合计与「T46 时点 breadth 快照」一致；现盘只做单向棘轮（只降不升）。

    T49 校准：T49 新建 8 类型后 breadth 由 400 → 291、组件级缺口 53 → 45（真实收敛），
    故历史快照锚自身归档基线；现盘对照改为「缺口不得变大」。
    """
    doc = jread(OUT)
    breadth = jread(BREADTH)
    snap = _current_baseline()  # t46 归档基线
    t46_snap = jread(ROOT / "parity" / "archive" / "t46-belonging-baseline-t46.json")["sources"]
    assert doc["summary"]["unexpanded_sum"] == t46_snap["breadth_summary_unexpanded_member_items"]
    assert doc["sources"]["breadth_summary_component_gap_entries"] == \
        t46_snap["breadth_summary_component_gap_entries"]
    assert breadth["summary"]["unexpanded_member_items"] <= doc["summary"]["unexpanded_sum"]
    assert breadth["summary"]["component_gap_entries"] <= \
        doc["sources"]["breadth_summary_component_gap_entries"]
    assert snap  # 现行基线可用（比值判定归 check_coverage_ratchet）


def test_proposal_kind_subclassification() -> None:
    """二级提案细分五类自洽：N/A 19 / ADD_VARIANT 15 / NEW_COMPONENT 13 / NEW_SERVICE 4 / NEW_BEHAVIOR 2。"""
    doc = jread(OUT)
    s = doc["summary"]
    pk = s["by_proposal_kind"]
    assert set(pk) == {"N/A", "ADD_VARIANT", "NEW_COMPONENT", "NEW_SERVICE", "NEW_BEHAVIOR"}
    assert sum(pk.values()) == 53
    assert pk["N/A"] + pk["ADD_VARIANT"] + pk["NEW_COMPONENT"] + pk["NEW_SERVICE"] + pk["NEW_BEHAVIOR"] == 53
    assert all(r["requires_additive"] == (r["proposal_kind"] != "N/A") for r in doc["rows"])


def test_spinner_calibration() -> None:
    """账实校准：22 个 QSpinner 中命中 7 / 未实现 15，ring 口径在案。"""
    doc = jread(OUT)
    sc = doc["scope_calibration"]
    assert sc["spinner_upstream_total"] == 22
    assert sc["spinner_variant_hit"] == 7
    assert sc["spinner_variant_miss"] == 15
    assert sc["spinner_variant_hit"] + sc["spinner_variant_miss"] == sc["spinner_upstream_total"]
    assert "史料" in sc["csa_wording_variant"]
    assert "ring" in sc["ring_note"]


def test_g_tier_discrepancy_registered() -> None:
    """G 档 14 生成器硬清单未登记 T45/T46 的差异如实登记为独立议题。"""
    doc = jread(OUT)
    disc = doc["scope_calibration"]["g_tier_discrepancy"]
    assert "14" in disc and "独立议题" in disc
    assert jread(RULES)["cadence"]["g_tier_discrepancy"] == disc


def test_view_zero_omission() -> None:
    """53 条视图零节选，签名与五指标并列声明在视图。"""
    doc = jread(OUT)
    view = VIEW.read_text(encoding="utf-8")
    assert doc["signature"] in view
    for i, r in enumerate(doc["rows"], 1):
        assert f"| {i} | `{r['upstream']}` | `{r['upstream_type']}` |" in view
    for k in ("名称机检", "行为固化", "机检固化", "P0 机检固化", "D1 收口可解释", "T46 归属判定可解释"):
        assert k in view
    assert "禁止混算" in view and "禁止单列漂亮数字" in view


def test_no_resign_and_zero_writeback() -> None:
    """重签门禁 PENDING_CSA + 史料不圆场；现行签名锚对齐 T47 calibration。"""
    doc = jread(OUT)
    rules = jread(RULES)
    assert doc["summary"]["resign_gate"] == "PENDING_CSA"
    assert "t45_member_rules.json" in rules["resign_chain"]["reference"]
    assert jread(ARCHIVE_T45)["signature"] == jread(ROOT / "parity/t45_members.json")["signature"]
    # 史料不圆场：T46 判定本体锚定自身归档基线
    assert jread(BASELINE)["signature"] == doc["signature"]
    assert jread(BASELINE)["sources"] == doc["sources"]
    t47 = _current_baseline()
    governance = jread(ROOT / "parity/governance_rules.json")
    for a in governance["signature_anchors"]:
        assert jread(ROOT / a["source"]).get("signature", "") == t47["signatures"].get(a["id"])


def test_static_gate_passes() -> None:
    """静态门禁 check_t46_belonging.py 全过。"""
    r = run(GATE, "--quiet")
    assert r.returncode == 0, r.stdout + r.stderr
    assert "PASS" in r.stdout
