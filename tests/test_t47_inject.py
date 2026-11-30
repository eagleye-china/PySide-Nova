"""T47 additive 注入的纯静态测试（无 QML 引擎，避开坑位 42/48/49）。"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def _load(rel: str) -> dict:
    return json.loads((ROOT / rel).read_text(encoding="utf-8"))


def test_rules_schema_and_decisions():
    rules = _load("parity/t47_inject_rules.json")
    assert rules["schema"] == "nova-t47-inject-rules/1"
    assert len(rules["case"]["decisions"]) == 8
    for key in ("D1_charter", "D2_batch", "D3_version", "D4_alias",
                "D5_calibration", "D6_g_tier", "D7_scope", "D8_logo"):
        assert key in rules["case"]["decisions"]


def test_plan_signature_and_sources():
    plan = _load("parity/t47_inject_plan.json")
    assert plan["schema"] == "nova-t47-inject-plan/1"
    assert len(plan["signature"]) == 64
    for key in ("t45_sha", "t46_sha", "freeze_sha"):
        assert len(plan["sources"][key]) == 16


def test_conservation():
    plan = _load("parity/t47_inject_plan.json")
    s = plan["summary"]
    assert s["t45_needs_design"] == 51
    assert s["t45_injected"] + s["t45_skipped"] == 51
    assert s["variant_targets"] == 15
    assert s["variants_injected"] + s["variant_orphan"] == 15
    assert s["deferred_new_types"] == 19
    assert len(plan["deferred"]) == 19
    # T49-F1 校准：`NovaTable::selection` 因与既有 `signal selectionChanged` 撞名退场
    # （属性变更信号撞名，整类型不可加载），additive 65 → 64；守恒式本身不变。
    assert s["total_additive"] == s["t45_injected"] + s["variants_injected"] == 64


def test_no_orphan_and_skip_strictly_declared():
    plan = _load("parity/t47_inject_plan.json")
    rules = _load("parity/t47_inject_rules.json")
    assert plan["variant_orphan"] == []
    # 两类跳过都必须逐条登记在法源：继承撞名 + 属性变更信号撞名
    expect = {(e["nova"], e["name"])
              for e in rules["inherit_collision_skip"]["entries"]} | \
             {(e["nova"], e["name"])
              for e in rules["change_signal_collision_skip"]["entries"]}
    actual = {(x["nova"], x["name"]) for x in plan["skipped"]}
    assert actual == expect  # 禁静默跳过；跳过项须逐条写入法源


def test_target_names_match_t45():
    plan = _load("parity/t47_inject_plan.json")
    t45 = _load("parity/t45_members.json")
    expected = {r["target_name"] for r in t45["rows"] if r["verdict"] == "NEEDS_DESIGN"}
    injected = {p["name"] for v in plan["types"].values() for p in v["properties"]}
    # T49-F1 校准：撞名退场项须从期望集中扣除，且必须真的登记在法源跳过表里
    rules = _load("parity/t47_inject_rules.json")
    signal_skip = {e["name"] for e in rules["change_signal_collision_skip"]["entries"]}
    assert injected == expected - signal_skip


def test_variants_match_t46():
    plan = _load("parity/t47_inject_plan.json")
    t46 = _load("parity/t46_belonging.json")
    expected = {
        r["upstream"][len("QSpinner"):-len(".json")].lower()
        for r in t46["rows"] if r["reason_code"] == "NO_VARIANT_IMPLEMENTATION"
    }
    assert set(plan["variants"]) == expected


def test_state_mirror_reads_every_property():
    plan = _load("parity/t47_inject_plan.json")
    for nova, v in plan["types"].items():
        text = (ROOT / v["file"]).read_text(encoding="utf-8")
        ts = nova.split(".")[-1]
        assert f"t47Caps{ts}" in text
        for p in v["properties"]:
            assert f'"{p["name"]}":' in text, f"{p['name']}@{ts} 未被状态镜像读取"


def test_variant_cases_phase_driven():
    rules = _load("parity/t47_inject_rules.json")
    plan = _load("parity/t47_inject_plan.json")
    text = (ROOT / "src/pyside_nova/qml/Nova/Controls/NovaSpinner.qml").read_text(encoding="utf-8")
    start = rules["variant_injection"]["marker_start"]
    end = rules["variant_injection"]["marker_end"]
    assert start in text and end in text
    block = text.split(start, 1)[1].split(end, 1)[0]
    assert block.count('case "') == 15
    for v in plan["variants"]:
        assert f'case "{v}"' in block
    # 每个 case 引用 phase(t) 且有绘制调用
    assert block.count("ctx.") >= 15
    assert " t " in block or "(t " in block or "t *" in block


def test_deferred_not_injected():
    plan = _load("parity/t47_inject_plan.json")
    # 19 个 NEW_* 仅登记，不进 plan.types；按 (nova, name) 计数避免重名折叠
    injected_pairs = [(nova, p["name"])
                      for nova, v in plan["types"].items() for p in v["properties"]]
    for d in plan["deferred"]:
        assert d["proposal_kind"] in ("NEW_COMPONENT", "NEW_SERVICE", "NEW_BEHAVIOR")
    # 51 项 − NovaInput::itemAligned（继承撞名）− NovaTable::selection（变更信号撞名，T49-F1）= 49
    assert len(injected_pairs) == 49


def test_honesty_boundary():
    plan = _load("parity/t47_inject_plan.json")
    joined = " ".join(plan["honesty_boundary"])
    assert "名称覆盖" in joined
    assert "DEFERRED" in joined
    assert "零回写" in joined
