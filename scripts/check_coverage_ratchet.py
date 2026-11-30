#!/usr/bin/env python3
# scripts/check_coverage_ratchet.py
# T44 / S4 覆盖率棘轮静态门禁（挂 check_all.py --tier dynamic；static 恒 3/3 不动）
"""独立现读棘轮门禁：不信任 ``parity/baseline.json`` 的 current 字段。

本门禁自己从唯一手写法源 ``parity/governance_rules.json`` 的 JSON path 现读
现盘 6 份矩阵 + 冻结面 + 6 份生成物签名，与 ``parity/archive/governance-baseline-t44.json``
首轮不回改基线逐项比较：

* ``monotone_non_decreasing``：现值低于基线即 FAIL（覆盖率只升不降，章程 §3 红线②）
* ``monotone_non_increasing``：欠账高于基线即 FAIL
* ``exact``：冻结面 / 生成物签名漂移即 FAIL（须 CSA 明示重签）
* ``set_monotonic``：FROZEN 集合缩减即 FAIL

另校验视图/站点单页并列全指标、生成器 --check 幂等、零回写、无越权自动化、
``check_all.py`` 的 ratchet 门挂在 dynamic 且 static 仍为三道。

用法::

    python scripts/check_coverage_ratchet.py            # 全量明细
    python scripts/check_coverage_ratchet.py --quiet    # 仅结论行

退出码：0 = 全部 PASS；1 = 任一 FAIL。
"""
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RULES = ROOT / "parity" / "governance_rules.json"
BASELINE = ROOT / "parity" / "baseline.json"
def _archive_path() -> Path:
    """从 ratchet_policy.baseline_body 法源提取归档基线路径（T47 起 calibration 可切换）。"""
    import re as _re
    rules = json.loads((ROOT / "parity" / "governance_rules.json").read_text(encoding="utf-8"))
    m = _re.search(r"(parity/archive/governance-baseline-[\w.-]+\.json)",
                   rules["ratchet_policy"]["baseline_body"])
    return ROOT / m.group(1) if m else ROOT / "parity" / "archive" / "governance-baseline-t44.json"


ARCHIVE = _archive_path()
VIEW = ROOT / "reports" / "GOVERNANCE_DASHBOARD.md"
SITE = ROOT / "reports" / "parity_dashboard.html"
GEN = ROOT / "scripts" / "gen_governance_baseline.py"
CHECK_ALL = ROOT / "scripts" / "check_all.py"
CADENCE_RUNNER = ROOT / "scripts" / "run_governance_cadence.py"
SCOPE = ROOT / "parity" / "scope.json"
MATRIX = ROOT / "parity" / "matrix.json"
D1 = ROOT / "parity" / "d1_adjudication.json"
PARITY_GEN = ROOT / "scripts" / "gen_parity_matrix.py"
PARITY_VIEW = ROOT / "docs" / "PARITY_MATRIX.md"
def _latest_freeze() -> Path:
    """按版本元组探测最新冻结面（与 gen_api_freeze.py 同口径），避免重签后硬编码漂移。"""
    import re as _re
    cands = list((ROOT / "api").glob("nova-api-*.json"))
    return max(cands, key=lambda p: tuple(int(x) for x in _re.search(r"nova-api-([\d.]+)\.json", p.name).group(1).split(".")))


FREEZE = _latest_freeze()


def _j(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def dig(doc, path: list[str]):
    cur = doc
    for key in path:
        if not isinstance(cur, dict) or key not in cur:
            raise KeyError(".".join(path))
        cur = cur[key]
    return cur


def stable_signature(obj: dict) -> str:
    return hashlib.sha256(json.dumps(obj, sort_keys=True, ensure_ascii=False,
                                     separators=(",", ":")).encode("utf-8")).hexdigest()


def compare(direction: str, base, cur, tol: float) -> bool:
    """与 gen_governance_baseline.py 同语义的独立实现（门禁不 import 生成器）。"""
    if direction == "monotone_non_decreasing":
        return cur >= base - tol
    if direction == "monotone_non_increasing":
        return cur <= base + tol
    if direction == "exact":
        return cur == base
    if direction == "set_monotonic":
        return set(base) <= set(cur)
    raise ValueError(f"未知 direction：{direction}")


def evaluate() -> tuple[int, int, list[str]]:
    checks: list[tuple[str, bool, str]] = []

    def rec(name: str, ok: bool, detail: str = "") -> None:
        checks.append((name, bool(ok), detail))

    paths = {"rules": RULES, "baseline": BASELINE, "archive": ARCHIVE,
             "view": VIEW, "site": SITE, "generator": GEN}
    for k, p in paths.items():
        rec(f"exists_{k}", p.exists(), p.name)
    if not all(p.exists() for p in paths.values()):
        return 0, len(checks), [n for n, ok, _ in checks if not ok]

    rules, snap, archive = _j(RULES), _j(BASELINE), _j(ARCHIVE)
    view = VIEW.read_text(encoding="utf-8")
    site = SITE.read_text(encoding="utf-8")
    tol = rules["ratchet_policy"]["numeric_tolerance"]

    # 1 生成器 --check 五重幂等
    r = subprocess.run([sys.executable, str(GEN), "--check"], check=False,
                       capture_output=True, text=True, cwd=ROOT)
    rec("generator_check_pass", r.returncode == 0,
        (r.stdout.strip().splitlines() or [""])[0][:120])

    # 2/3 逐指标独立现读（不信任 baseline.json current）
    cache: dict[str, dict] = {}
    snap_by_id = {x["id"]: x for x in snap["metrics"]}
    for m in rules["metric_catalog"]:
        src = m["source"]
        if src not in cache:
            cache[src] = _j(ROOT / src)
        try:
            cur = dig(cache[src], m["path"])
        except KeyError:
            rec(f"metric_readable_{m['id']}", False, src)
            continue
        base = archive["metrics"][m["id"]]
        ok_cmp = compare(m["direction"], base, cur, tol)
        ok_snap = snap_by_id[m["id"]]["current"] == cur
        ok_base = snap_by_id[m["id"]]["baseline"] == base
        rec(f"metric_ratchet_{m['id']}", ok_cmp, f"base={base} cur={cur}")
        rec(f"metric_snapshot_consistent_{m['id']}", ok_snap and ok_base,
            f"status={snap_by_id[m['id']]['status']}")

    # 4 集合单调
    for m in rules["set_metrics"]:
        src = m["source"]
        if src not in cache:
            cache[src] = _j(ROOT / src)
        cur = sorted(dig(cache[src], m["path"]))
        base = archive["sets"][m["id"]]
        rec(f"set_monotonic_{m['id']}", compare("set_monotonic", base, cur, tol),
            f"base={len(base)} cur={len(cur)}")
        rec(f"set_snapshot_consistent_{m['id']}",
            snap_by_id[m["id"]]["current"] == cur, "FROZEN 集合")

    # 5 冻结面 exact（archive / 现盘 api / 基线快照三方一致）
    freeze = _j(FREEZE)
    live = {"version": freeze[rules["frozen_anchors"]["version_field"]],
            "types": len(freeze["types"]),
            "fingerprint": freeze["fingerprint"]}
    want = rules["frozen_anchors"]
    rec("freeze_exact_vs_archive", live == archive["freeze"], f"{live}")
    rec("freeze_exact_vs_rules",
        live["version"] == want["version"] and live["types"] == want["types"]
        and live["fingerprint"] == want["fingerprint"], "1.12.0 / 147 / fingerprint")
    rec("freeze_snapshot_consistent", snap["freeze"] == live, "baseline.json freeze")

    # 6 生成物签名 exact（现盘 vs archive 基线）+ 快照一致
    anchors_by_id = {x["id"]: x for x in snap["anchors"]}
    for a in rules["signature_anchors"]:
        cur = _j(ROOT / a["source"])["signature"]
        base = archive["signatures"][a["id"]]
        rec(f"signature_exact_{a['id']}", cur == base, f"{cur[:16]}…")
        rec(f"signature_snapshot_consistent_{a['id']}",
            anchors_by_id[f"signature.{a['id']}"]["current"] == cur, "防手改")

    # 7 archive 基线本体签名未回改
    core = {"metrics": archive["metrics"], "sets": archive["sets"],
            "freeze": archive["freeze"], "signatures": archive["signatures"]}
    rec("archive_signature_intact", archive["signature"] == stable_signature(core),
        archive["signature"][:16])
    rec("archive_reference_intact", snap["archive_signature"] == archive["signature"],
        "baseline.json → archive")

    # 8 棘轮汇总一致
    rt = snap["ratchet"]
    rec("ratchet_summary_all_pass", rt["all_pass"] and not rt["failed"],
        f"{rt['passed']}/{rt['total']}")

    # 9 视图 / 站点单页并列全指标 + 诚实声明
    labels = [m["label"] for m in [*rules["metric_catalog"], *rules["set_metrics"]]]
    rec("view_all_metrics_listed", all(x in view for x in labels), f"{len(labels)} 个指标")
    rec("view_honesty_declaration",
        "禁止混算" in view and "禁止单列漂亮数字" in view and "名称覆盖 ≠ 行为覆盖" in view,
        "红线① 声明")
    rec("site_all_metrics_listed", all(x in site for x in labels), f"{len(labels)} 个指标")
    rec("site_no_external_assets",
        "http://" not in site and "https://" not in site
        and "<script src" not in site and "<link" not in site, "零外部依赖单页")
    rec("site_not_in_docs_nav", SITE.parent.name == "reports", "reports/ 不进 mkdocs nav")

    # 10 越权自动化 / static 3/3 边界
    cad = rules["cadence_plan"]
    rec("cadence_automation_false", cad["automation"] is False, "不创建定时自动化任务")
    runner_src = CADENCE_RUNNER.read_text(encoding="utf-8") if CADENCE_RUNNER.exists() else ""
    # 按「调用形态」检查，避免把 docstring 里「不写 crontab」的边界声明误判为实现。
    scheduler_calls = ("automation_update(", "scheduleType", "crontab -",
                       "Start-Process", "subprocess.Popen")
    rec("cadence_runner_is_not_scheduler",
        bool(runner_src) and not any(x in runner_src for x in scheduler_calls),
        "一键执行器 ≠ 调度器")
    all_src = CHECK_ALL.read_text(encoding="utf-8")
    rec("ratchet_gate_in_dynamic",
        'Gate("ratchet"' in all_src and '"ratchet"' in all_src
        and 'TIER_KEYS: dict' in all_src, "挂 dynamic")
    rec("static_still_three", '"static": ["a11y", "api", "qmllint"]' in all_src,
        "static 恒 3/3 不动")

    # 11 零回写（与 T43 同口径）
    matrix = _j(MATRIX)
    # T49 校准：原实现把 T31 时点签名硬编码为第二重等号锚，重签后必然假红；
    # 改为「现盘 ≡ 归档基线」双重等号，口径不变、基线随 ratchet_policy.baseline_body 切换。
    rec("matrix_signature_anchored",
        matrix["signature"] == archive["signatures"]["matrix"],
        matrix["signature"][:16])
    rec("scope_not_rewritten", "d1_" not in _j(SCOPE).get("schema", ""), "scope.json 原值")
    gen_src = PARITY_GEN.read_text(encoding="utf-8")
    rec("gen_parity_matrix_untouched",
        "base_chain" not in gen_src and "nova_member_sets" in gen_src, "未展开基类链")
    rec("parity_view_exists", PARITY_VIEW.exists(), "PARITY_MATRIX.md")
    rec("scope_patch_not_applied",
        _j(D1)["scope_patch_proposal"]["status"] == "proposed_not_applied", "T43 提议未回写")

    # 12 归档基线齐备（T37/T41/T42/T43/T44）
    n_archive = len(list((ROOT / "parity" / "archive").glob("*.json")))
    rec("archive_baselines_present", n_archive >= 8, f"{n_archive} 份")

    passed = sum(1 for _, ok, _ in checks if ok)
    failed = [n for n, ok, _ in checks if not ok]
    return passed, len(checks), failed


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="T44 / S4 覆盖率棘轮门禁")
    ap.add_argument("--quiet", action="store_true", help="仅输出结论行")
    args = ap.parse_args(argv)
    passed, total, failed = evaluate()
    if failed:
        if not args.quiet:
            for n in failed:
                print(f"  [FAIL] {n}")
        print(f"[ratchet] FAIL · {passed}/{total} PASS · 倒退项：{', '.join(failed[:6])}")
        return 1
    print(f"[ratchet] PASS · {passed}/{total} 项 · 全指标独立现读 · "
          f"覆盖率只升不降 / 欠账只降不升 / 冻结面与签名 exact / 集合单调 · "
          f"零回写 · 无越权自动化 · static 3/3 不动")
    return 0


if __name__ == "__main__":
    sys.exit(main())
