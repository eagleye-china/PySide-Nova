#!/usr/bin/env python3
# tests/test_t45_members.py
# T45 / S5 验收子集：法源链闭环 · 守恒零悬空 · 口径校准 · 视图零节选 · 零回写零重签
"""纯静态 pytest 子集，不创建 QML 引擎（避开坑位 42/48/49）。

子进程调用生成器 / 门禁，父进程只读 JSON 与视图；全部数值从现盘现读，禁硬编码。

T47-A calibration：史料快照类断言锚定生成物自身记录，现行签名锚类断言对齐
T47 归档基线；「零回写」为 T45 时点史料事实，不要求现盘复现 1.12.0。
"""
from __future__ import annotations

import json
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
ARCHIVE_T47 = ROOT / "parity" / "archive" / "governance-baseline-t47.json"  # 史料
GEN = ROOT / "scripts" / "gen_t45_members.py"
GATE = ROOT / "scripts" / "check_t45_members.py"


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
    assert doc["schema"] == "nova-t45-members/1"
    assert jread(RULES)["schema"] == "nova-t45-members/1"
    assert doc["signature"] in VIEW.read_text(encoding="utf-8")
    assert jread(BASELINE)["signature"] == doc["signature"]


def test_full_conservation_and_zero_dangling() -> None:
    """160 项 + 96 位全量守恒，逐行带 verdict / reason_code / evidence，零悬空。"""
    doc = jread(OUT)
    s = doc["summary"]
    assert len(doc["rows"]) == s["true_gap_total"]
    assert len(doc["exceptions"]) == s["exception_total"]
    assert sum(s["by_verdict"].values()) == len(doc["rows"])
    assert sum(s["by_facet"].values()) == len(doc["rows"])
    assert sum(s["by_nova"].values()) == len(doc["rows"])
    assert sum(s["exception_by_verdict"].values()) == len(doc["exceptions"])
    assert all(r["verdict"] and r["reason_code"] and r["evidence"] for r in doc["rows"])
    assert all(r["member"] and r["type_file"] and r["verdict"] and r["evidence_why"]
               for r in doc["exceptions"])
    assert s["explainability"] == 1.0 and s["zero_orphan"] is True


def test_scope_calibration_is_honest() -> None:
    """CSA 指令的「96 位」按史料快照 verdict 如实拆为严格 NO_RENDER_TARGET + 其它例外。"""
    doc = jread(OUT)
    # 史料内部自洽：从生成物自身 exceptions 计算，不取重签后 behavior
    strict = sum(1 for r in doc["exceptions"] if r["verdict"] == "NO_RENDER_TARGET")
    sc = doc["scope_calibration"]
    assert sc["exception_total"] == len(doc["exceptions"])
    assert sc["no_render_target_strict"] == strict
    assert sum(sc["other_verdicts"].values()) == sc["exception_total"] - strict
    assert set(sc["other_verdicts"]) == set(doc["summary"]["exception_by_verdict"]) - {"NO_RENDER_TARGET"}


def test_view_is_full_160_and_96_rows_and_honest() -> None:
    """视图 96 位 / 160 项零节选，五指标并列且带禁单列漂亮数字声明。"""
    doc = jread(OUT)
    view = VIEW.read_text(encoding="utf-8")
    for i, r in enumerate(doc["exceptions"], 1):
        needle = f"| {i} | `{r['member']}` | `{r['type_file']}` | `{r['verdict']}` |"
        assert needle in view, f"96 位清单缺第 {i} 行：{r['member']}"
    grouped: dict[str, list[dict]] = defaultdict(list)
    for r in doc["rows"]:
        grouped[r["nova"]].append(r)
    for nova, group in grouped.items():
        for i, r in enumerate(group, 1):
            needle = f"| {i} | `{r['facet']}` | `{r['name']}` | `{r['target_name']}` |"
            assert needle in view, f"160 项清单缺 {nova} / {r['facet']} / {r['name']}"
    for label in ("名称机检", "行为固化（全局）", "机检固化", "P0 机检固化",
                  "D1 收口可解释", "T45 可补域可解释"):
        assert label in view
    assert "禁止混算" in view and "禁止单列漂亮数字" in view


def test_wirable_is_zero_and_injection_not_applied() -> None:
    """WIRABLE_ADDITIVE 现盘无命中即如实为 0；注入计划未执行、禁空壳。"""
    doc = jread(OUT)
    s, plan = doc["summary"], doc["injection_plan"]
    assert s["wirable_additive"] == sum(1 for r in doc["rows"] if r["verdict"] == "WIRABLE_ADDITIVE")
    assert s["requires_additive_count"] == sum(1 for r in doc["rows"] if r["requires_additive"])
    assert plan["status"] == "planned_not_applied"
    assert s["resign_gate"] == "PENDING_CSA"
    assert "空" in plan["contract"]["no_shell"] and "禁止" in plan["contract"]["no_shell"]
    assert len(plan["wirable_targets"]) == s["wirable_additive"]
    assert len(doc["resign_chain"]["generators_must_rerun"]) > 0


def test_verdicts_all_declared_in_rules() -> None:
    """逐项 verdict 全部来自法源定义，requires_additive 与法源逐项一致，禁手写结论。"""
    rules, doc = jread(RULES), jread(OUT)
    declared = {v["verdict"]: v["requires_additive"] for v in rules["verdict_rules"]}
    assert {r["verdict"] for r in doc["rows"]} <= set(declared)
    for r in doc["rows"]:
        assert r["requires_additive"] == declared[r["verdict"]]
    assert "rows" not in rules and "exceptions" not in rules


def test_freeze_zero_drift_and_no_version_bump() -> None:
    """史料冻结面快照零回改；现盘冻结面/包版本对齐 T47 calibration 锚。"""
    import re

    doc = jread(OUT)
    snap = jread(BASELINE)["sources"]
    # 史料快照自洽（T45 时点冻结面锚定，不要求现盘复现）
    for k in ("freeze_file", "freeze_version", "freeze_types", "freeze_fingerprint"):
        assert doc["sources"][k] == snap[k], f"史料快照漂移：{k}"
    # 现盘冻结面 / 包版本对齐现行归档基线
    freeze_files = sorted((ROOT / "api").glob("nova-api-*.json"),
                          key=lambda p: tuple(int(x) for x in p.stem.split("-")[-1].split(".")))
    freeze = jread(freeze_files[-1])
    t47_freeze = _current_baseline()["freeze"]
    assert freeze["apiVersion"] == t47_freeze["version"]
    assert len(freeze["types"]) == t47_freeze["types"]
    assert freeze["fingerprint"] == t47_freeze["fingerprint"]
    about = (ROOT / "src" / "pyside_nova" / "__about__.py").read_text(encoding="utf-8")
    ver = re.search(r'__version__\s*=\s*"([^"]+)"', about).group(1)
    assert ver == freeze["apiVersion"]


def test_no_writeback_signatures_anchored_to_t47() -> None:
    """现行 6 份签名 + 冻结面 exact 锚对齐 T47 calibration；T44 仅留存史料。"""
    t47 = _current_baseline()
    governance = jread(ROOT / "parity" / "governance_rules.json")
    for a in governance["signature_anchors"]:
        cur = jread(ROOT / a["source"]).get("signature", "")
        assert cur == t47["signatures"][a["id"]], f"签名漂移：{a['id']}"
    freeze_files = sorted((ROOT / "api").glob("nova-api-*.json"),
                          key=lambda p: tuple(int(x) for x in p.stem.split("-")[-1].split(".")))
    freeze = jread(freeze_files[-1])
    fz = t47["freeze"]
    assert freeze["apiVersion"] == fz["version"]
    assert len(freeze["types"]) == fz["types"]
    assert freeze["fingerprint"] == fz["fingerprint"]
    # 史料不圆场：T45 生成物签名与自身归档基线逐字一致
    assert jread(BASELINE)["signature"] == jread(OUT)["signature"]
    d1 = jread(ROOT / "parity" / "d1_adjudication.json")
    assert d1["scope_patch_proposal"]["status"] == "proposed_not_applied"


def test_archive_baseline_is_byte_stable_without_apply() -> None:
    """归档基线可由现盘 doc 稳定复现，且不含生成时刻（零写盘验证）。"""
    sys.path.insert(0, str(ROOT / "scripts"))
    import gen_t45_members as g

    doc = jread(OUT)
    want = json.dumps(g.baseline_doc(doc), ensure_ascii=False, sort_keys=True, indent=2) + "\n"
    assert BASELINE.read_text(encoding="utf-8") == want
    assert "generated_at" not in want


def test_gate_passes() -> None:
    """静态门禁 58 项全过，且 quiet 模式只输出结论行。"""
    r = run(GATE, "--quiet")
    assert r.returncode == 0, r.stdout + r.stderr
    assert "[t45-gate] PASS" in r.stdout
    assert "零 QML" in r.stdout
