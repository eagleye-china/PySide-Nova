#!/usr/bin/env python3
# tests/test_governance_baseline.py
# T44 / S4 治理链产品化机检子集（纯静态，不启动 QML 引擎 → 避开坑位 49）
"""治理链闭环机检：法源 → 生成器 → 四件套 → --check 幂等 → 棘轮门禁。

口径：与 T41/T42/T43 一致，pytest 子集承载、父进程不创建 QML 引擎；
全库 pytest / perf / visual 的 Qt 6.12 SIGSEGV 属既有坑位 49，不在本子集范围。
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RULES = ROOT / "parity" / "governance_rules.json"
BASELINE = ROOT / "parity" / "baseline.json"
# T49 校准：现行归档基线读 `ratchet_policy.baseline_body` 指针；t44/t47/t49 降为史料
ARCHIVE = ROOT / json.loads((ROOT / "parity" / "governance_rules.json").read_text(encoding="utf-8"))["ratchet_policy"]["baseline_body"].split("（")[0].strip()
VIEW = ROOT / "reports" / "GOVERNANCE_DASHBOARD.md"
SITE = ROOT / "reports" / "parity_dashboard.html"
GEN = ROOT / "scripts" / "gen_governance_baseline.py"
GATE = ROOT / "scripts" / "check_coverage_ratchet.py"
CADENCE = ROOT / "scripts" / "run_governance_cadence.py"
CHECK_ALL = ROOT / "scripts" / "check_all.py"
MATRIX = ROOT / "parity" / "matrix.json"
SCOPE = ROOT / "parity" / "scope.json"
D1 = ROOT / "parity" / "d1_adjudication.json"
# T49 校准：冻结面由 `frozen_anchors.freeze_file` 单一指针给出（禁硬编码版本号）
FREEZE = ROOT / json.loads((ROOT / "parity" / "governance_rules.json")
                          .read_text(encoding="utf-8"))["frozen_anchors"]["freeze_file"]


def _j(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def _run(args: list[str]) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, *args], check=False,
                          capture_output=True, text=True, cwd=str(ROOT))


def _dig(doc, path: list[str]):
    cur = doc
    for key in path:
        cur = cur[key]
    return cur


def _load_gate():
    spec = importlib.util.spec_from_file_location("nova_ratchet_gate", GATE)
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


def test_generator_chain_is_closed() -> None:
    """法源 → 生成器 → 四件套 → --check 幂等 → 棘轮门禁全链闭环。"""
    for p in (RULES, BASELINE, ARCHIVE, VIEW, SITE, GEN, GATE, CADENCE):
        assert p.exists(), f"缺失：{p}"
    r = _run([str(GEN), "--check"])
    assert r.returncode == 0, r.stdout + r.stderr
    g = _run([str(GATE)])
    assert g.returncode == 0, g.stdout + g.stderr
    assert "[ratchet] PASS" in g.stdout
    assert _j(RULES)["schema"] == "nova-governance-rules/1"
    assert _j(BASELINE)["schema"] == "nova-governance-snapshot/1"
    assert _j(ARCHIVE)["schema"] == "nova-governance-baseline/1"


def test_all_metrics_current_read_and_zero_dangling() -> None:
    """每个指标的 JSON path 可解析；baseline.json 的 current 与现盘逐项一致；零 FAIL。"""
    rules, snap = _j(RULES), _j(BASELINE)
    cache: dict[str, dict] = {}
    for m in [*rules["metric_catalog"], *rules["set_metrics"]]:
        if m["source"] not in cache:
            cache[m["source"]] = _j(ROOT / m["source"])
        live = _dig(cache[m["source"]], m["path"])
        if m["kind"] == "set":
            live = sorted(live)
        row = next(x for x in snap["metrics"] if x["id"] == m["id"])
        assert row["current"] == live, f"{m['id']} 现读漂移"
        assert row["baseline"] is not None and row["status"] == "PASS", m["id"]
    assert snap["ratchet"]["all_pass"] is True and snap["ratchet"]["failed"] == []
    assert snap["ratchet"]["total"] == len(snap["metrics"]) + len(snap["anchors"])


def test_ratchet_detects_regression() -> None:
    """棘轮判据本身可机检：倒退 FAIL、增长 PASS、四类方向各自正确。"""
    gate = _load_gate()
    c = gate.compare
    assert c("monotone_non_decreasing", 0.5, 0.4, 1e-9) is False
    assert c("monotone_non_decreasing", 0.5, 0.5, 1e-9) is True
    assert c("monotone_non_decreasing", 0.5, 0.6, 1e-9) is True
    assert c("monotone_non_increasing", 160, 161, 1e-9) is False
    assert c("monotone_non_increasing", 160, 159, 1e-9) is True
    assert c("exact", "bcfe4b9e5ea3e2c8", "deadbeef", 1e-9) is False
    assert c("set_monotonic", ["a", "b"], ["a"], 1e-9) is False
    assert c("set_monotonic", ["a"], ["a", "b"], 1e-9) is True


def test_set_monotonic_and_freeze_exact() -> None:
    """FROZEN 集合单调 + 冻结面三方一致（rules / api / archive）。"""
    rules, archive, snap = _j(RULES), _j(ARCHIVE), _j(BASELINE)
    freeze = _j(FREEZE)
    want = rules["frozen_anchors"]
    assert freeze[want["version_field"]] == want["version"] == snap["freeze"]["version"]
    assert len(freeze["types"]) == want["types"] == snap["freeze"]["types"]
    assert freeze["fingerprint"] == want["fingerprint"] == snap["freeze"]["fingerprint"]
    assert archive["freeze"] == snap["freeze"]
    sets = _j(ROOT / rules["set_metrics"][0]["source"])
    live = sorted(_dig(sets, rules["set_metrics"][0]["path"]))
    assert set(archive["sets"]["behavior_frozen_members"]) <= set(live)
    assert len(live) == _j(ROOT / "parity" / "behavior_matrix.json")["summary"]["frozen"]


def test_dashboard_lists_all_metrics_and_honest() -> None:
    """人读视图与站点单页并列全指标 + 红线① 诚实声明 + 零外链。"""
    rules = _j(RULES)
    md, page = VIEW.read_text(encoding="utf-8"), SITE.read_text(encoding="utf-8")
    labels = [m["label"] for m in [*rules["metric_catalog"], *rules["set_metrics"]]]
    for label in labels:
        assert label in md and label in page, f"dashboard 漏列指标：{label}"
    assert "禁止混算" in md and "禁止单列漂亮数字" in md
    assert "名称覆盖 ≠ 行为覆盖" in md and "名称覆盖 ≠ 行为覆盖" in page
    assert "非像素级复刻" in md
    assert "http://" not in page and "https://" not in page
    assert "<script src" not in page and "<link" not in page
    assert SITE.parent.name == "reports" and VIEW.parent.name == "reports"


def test_no_automation_and_static_unchanged() -> None:
    """不创建定时自动化任务；ratchet 挂 dynamic；static 恒 3/3；cadence 法源未被改写。"""
    rules = _j(RULES)
    cad = rules["cadence_plan"]
    assert cad["automation"] is False
    assert rules["dashboard"]["not_in_mkdocs_nav"] is True
    runner = CADENCE.read_text(encoding="utf-8")
    for call in ("automation_update(", "scheduleType", "crontab -", "Start-Process"):
        assert call not in runner
    all_src = CHECK_ALL.read_text(encoding="utf-8")
    assert 'Gate("ratchet"' in all_src
    # 账实校准（T45）：dynamic 门清单随轮次追加，T44 七道为前缀、新增门在后；static 恒 3/3 不动。
    dyn_line = next(ln for ln in all_src.splitlines() if '"dynamic":' in ln)
    tier = [x.strip().strip('"') for x in dyn_line.split("[", 1)[1].split("]", 1)[0].split(",")]
    assert tier[:7] == ["perf", "visual", "soak", "hidpi", "behavior", "d1", "ratchet"]
    assert "t45" in tier
    assert '"static": ["a11y", "api", "qmllint"]' in all_src
    upstream_cadence = _j(ROOT / "upstream" / "cadence.json")
    assert upstream_cadence["status"] == "ratified"
    assert any("定时自动化" in x for x in upstream_cadence["non_goals"])
    assert any("定时自动化" in x for x in upstream_cadence["deferred_to_p3"])


def test_archive_baseline_not_rewritten() -> None:
    """重复 --apply 后归档基线本体字节不变（首轮写入后不回改），--check 仍幂等。"""
    before = hashlib.sha256(ARCHIVE.read_bytes()).hexdigest()
    r = _run([str(GEN), "--apply"])
    assert r.returncode == 0, r.stdout + r.stderr
    assert "已存在不回改" in r.stdout
    assert hashlib.sha256(ARCHIVE.read_bytes()).hexdigest() == before
    c = _run([str(GEN), "--check"])
    assert c.returncode == 0, c.stdout + c.stderr


def test_freeze_zero_drift_and_no_writeback() -> None:
    """冻结面零漂移 + T43 零回写边界仍成立（本层未改既有 parity 法源/生成物）。"""
    matrix, scope, d1 = _j(MATRIX), _j(SCOPE), _j(D1)
    # T49 校准：矩阵签名随重签合法前移，改为「现盘 ≡ 现行归档基线记录」的零回写不变量
    assert matrix["signature"] == _j(ARCHIVE)["signatures"]["matrix"]
    assert "d1_" not in scope.get("schema", "")
    gen_src = (ROOT / "scripts" / "gen_parity_matrix.py").read_text(encoding="utf-8")
    assert "base_chain" not in gen_src and "nova_member_sets" in gen_src
    assert (ROOT / "docs" / "PARITY_MATRIX.md").exists()
    assert d1["scope_patch_proposal"]["status"] == "proposed_not_applied"
    pin = _j(ROOT / "upstream" / "quasar-pin.json")
    assert pin["observed_version"] != pin["pinned_version"], "D4 已知欠账应如实保留"


def test_cadence_step_list_is_complete() -> None:
    """一键周巡 --list 可执行且覆盖法源全部档位（不执行、不写报告）。"""
    rules = _j(RULES)
    r = _run([str(CADENCE), "--list"])
    assert r.returncode == 0, r.stdout + r.stderr
    for step in rules["cadence_plan"]["steps"]:
        assert f"[{step['id']}]" in r.stdout
    assert "automation=false" in r.stdout
    assert "未执行、未写报告" in r.stdout
