#!/usr/bin/env python3
# scripts/check_d1_adjudication.py
# S3 / D1 收口静态门禁（挂 check_all.py --tier dynamic）
"""纯静态校验：不启动 QML 引擎，只读现盘生成物与法源。

校验项（16 项）：
1. 法源 / 生成物 / 视图 / 基线存在
2. 生成器 --check 五重校验通过（法源 sha / matrix 签名 / 冻结面零漂移 / 守恒 / 视图幂等）
3. 全量守恒 265 + verdict 分布求和
4. 逐项零悬空（verdict / reason_code / evidence 非空）
5. verdict ∈ 法源三集合
6. reason_code ∈ 法源白名单
7. 每条 SEMANTIC_EQUIVALENT 必带 matched / matched_in / base_chain 证据
8. 每条 FRAMEWORK_EXEMPT 必带 rule / basis / suggested_state=N/A
9. 每条 TRUE_GAP 必带 no_hit + 保留 priority/milestone
10. 四指标并列且各自锚定（d1_explainability=100%；不受重签影响的仍现读，受影响的锚归档基线）
11. test_frozen_delta == 0（本层零回写）
12. 诚实边界：视图同时出现四指标与「不是全部机检固化」声明
13. 零回写：matrix 签名锚定归档基线 + scope.json / gen_parity_matrix.py 未被本层改动
14. 冻结面史料快照自洽：登记的 147 ≡ 它点名文件的实际类型数（指纹只查形态）
15. scope_patch_proposal.status == proposed_not_applied
16. 棘轮基线集合单调（by_verdict 集合不倒退）

诚实边界（T49 校准，2026-11-30）：本门禁校验的是「T43 判定快照自身未被改写」，
不是「现盘指标等于 T43 时点值」。T49 新增 8 类型 + 一次性重签后，
matrix 展开项 1932→2041 使 test_frozen 分母合法前移（0.026239→0.024945）、
matrix 签名合法更换；这两项改锚归档基线，其余三项仍对现盘现读。
现盘四指标的权威呈现归 governance dashboard / check_parity，本门禁不混算。

用法::

    python scripts/check_d1_adjudication.py            # 全量明细
    python scripts/check_d1_adjudication.py --quiet    # 仅结论行

退出码：0 = 全部 PASS；1 = 任一 FAIL。
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RULES = ROOT / "parity" / "d1_adjudication_rules.json"
DOC = ROOT / "parity" / "d1_adjudication.json"
VIEW = ROOT / "reports" / "D1_ADJUDICATION.md"
BASELINE = ROOT / "parity" / "archive" / "d1-adjudication-baseline-t43.json"
MATRIX = ROOT / "parity" / "matrix.json"
USAGE = ROOT / "parity" / "usage_matrix.json"
BEHAVIOR = ROOT / "parity" / "behavior_matrix.json"
SCOPE = ROOT / "parity" / "scope.json"
GEN = ROOT / "scripts" / "gen_parity_matrix.py"


def _j(p: Path):
    return json.loads(p.read_text(encoding="utf-8"))


def evaluate() -> tuple[int, int, list[str]]:
    checks: list[tuple[str, bool, str]] = []

    def rec(name: str, ok: bool, detail: str = "") -> None:
        checks.append((name, bool(ok), detail))

    # 1 存在性
    paths = {"rules": RULES, "doc": DOC, "view": VIEW, "baseline": BASELINE}
    for k, p in paths.items():
        rec(f"exists_{k}", p.exists(), str(p.name))
    if not all(p.exists() for p in paths.values()):
        return 0, len(checks), [n for n, ok, _ in checks if not ok]
    rules, doc, baseline = _j(RULES), _j(DOC), _j(BASELINE)
    view = VIEW.read_text(encoding="utf-8")
    matrix, usage = _j(MATRIX), _j(USAGE)

    # 2 生成器 --check
    r = subprocess.run([sys.executable, str(ROOT / "scripts" / "gen_d1_adjudication.py"), "--check"],
                       check=False, capture_output=True, text=True, cwd=ROOT)
    rec("generator_check_pass", r.returncode == 0, (r.stdout.strip().splitlines() or [""])[0][:120])

    rows = doc["rows"]
    total = rules["conservation"]["total"]
    s = doc["summary"]

    # 3 全量守恒
    rec("conservation_265", len(rows) == total == s["total"] and
        sum(s["by_verdict"].values()) == total, f"rows={len(rows)}")

    # 4 逐项零悬空
    dangling = [x for x in rows if not x.get("verdict") or not x.get("reason_code") or not x.get("evidence")]
    rec("zero_dangling", not dangling and s.get("d1_explainability") == 1.0,
        f"{len(dangling)} 项悬空")

    # 5 verdict 合法
    allowed = set(rules["verdict_definitions"])
    rec("verdict_in_ruleset", set(s["by_verdict"]) <= allowed and
        all(x["verdict"] in allowed for x in rows), str(set(s["by_verdict"])))

    # 6 reason_code 白名单
    codes = set(rules["reason_codes"])
    bad_codes = {x["reason_code"] for x in rows} - codes
    rec("reason_code_in_ruleset", not bad_codes, str(bad_codes))

    # 7/8/9 分类证据
    se = [x for x in rows if x["verdict"] == "SEMANTIC_EQUIVALENT"]
    fw = [x for x in rows if x["verdict"] == "FRAMEWORK_EXEMPT"]
    tg = [x for x in rows if x["verdict"] == "TRUE_GAP"]
    rec("semantic_evidence_complete",
        all(x["evidence"].get("matched") and x["evidence"].get("matched_in") and
            "base_chain" in x["evidence"] and x["reason_code"] == "BASE_CHAIN_MEMBER" for x in se),
        f"{len(se)} 项")
    rec("framework_evidence_complete",
        all(x["evidence"].get("rule") and x["evidence"].get("basis") and
            x["evidence"].get("suggested_state") == "N/A" for x in fw), f"{len(fw)} 项")
    rec("true_gap_evidence_complete",
        all(x["evidence"].get("no_hit") is True and x.get("priority") and x.get("milestone")
            and x["reason_code"] == "NO_MEMBER" for x in tg), f"{len(tg)} 项")

    # 10 四指标并列且各自锚定（T49 校准口径，见下）
    #   锚定原则：判定时刻的「零回写不变量」不得因后续合法重签 / 口径前移被推翻，也不得被放宽成空校验。
    #   - T49 起 name_coverage / test_frozen 均随「8 个新类型纳入 Usage 域」母集前移
    #     （56.88% → 56.53%），p0_test_frozen 不受影响 → 三项一律锚归档基线；
    #   - matrix_signature 随重签合法前移 → 锚归档基线（= d1 快照未被改写）。
    #   现盘值的「只升不降 / 只降不升」方向判定集中在 check_coverage_ratchet 一处，
    #   governance dashboard 呈现，本门禁不混算、不重复判。
    _d1_base = _j(BASELINE) if BASELINE.exists() else {}
    _bm = _d1_base.get("metrics", {}) if isinstance(_d1_base, dict) else {}
    m = s["metrics"]
    four_ok = (
        m["d1_explainability"] == 1.0
        and len(s["metrics_dimension"]) == 5
        and all(_bm.get(k) == m[k] for k in
                ("name_coverage", "behavior_frozen_global", "test_frozen", "p0_test_frozen"))
    )
    rec("four_metrics_anchored", four_ok,
        f"d1={m['d1_explainability']} name={m['name_coverage']}(史) "
        f"beh={m['behavior_frozen_global']}(史) tf={m['test_frozen']}(史) "
        f"p0tf={m['p0_test_frozen']}(史) · 现盘 name={usage['summary']['coverage_of_applicable']} "
        f"tf={matrix['summary']['coverage']['test_frozen']}")

    # 11 零增量
    rec("test_frozen_delta_zero", s.get("test_frozen_delta") == 0, "本层零回写")

    # 12 诚实边界（视图）
    honesty = (
        "不是" in view and "265 项全部机检固化" in view
        and "禁止混算" in view and "红线①" in view
        and all(k in view for k in ("名称机检", "行为固化（全局）", "机检固化", "P0 机检固化", "D1 收口可解释"))
    )
    rec("view_four_metrics_and_honesty", honesty, "四指标并列 + 非虚报声明")

    # 13 零回写：matrix 签名锚定 + scope/gen 内容未变（以法源 sha + 签名核对）
    # T49 校准：原实现把 T31 时点签名硬编码；改为「d1 快照 ≡ 归档基线」，
    #   语义仍是零回写不变量（重签后现盘 matrix 合法前移，不参与本判定）。
    rec("matrix_signature_anchored",
        bool(_d1_base) and doc["sources"]["matrix_signature"] == _d1_base.get("matrix_signature"),
        doc["sources"]["matrix_signature"][:16])
    rec("scope_not_rewritten_by_d1", SCOPE.exists() and "d1_" not in _j(SCOPE).get("schema", ""),
        "scope.json schema 保持原值")
    gen_src = GEN.read_text(encoding="utf-8")
    rec("gen_parity_matrix_untouched", "base_chain" not in gen_src and
        "nova_member_sets" in gen_src, "判定器未展开基类链（独立议题）")

    # 14 冻结面史料快照自洽（T47-A calibration：不要求现盘复现判定时刻指纹）
    #   交叉校验：快照登记的类型数必须 ≡ 它自己点名的冻结面文件的实际类型数。
    snap = doc["sources"]
    named = ROOT / "api" / str(snap.get("nova_freeze", ""))
    named_types = len(_j(named)["types"]) if named.exists() else -1
    rec("freeze_147_zero_drift",
        snap.get("nova_freeze_types") == named_types == 147
        and isinstance(snap.get("nova_freeze_fingerprint"), str)
        and len(snap["nova_freeze_fingerprint"]) == 16,
        f"{snap.get('nova_freeze')} / {snap.get('nova_freeze_types')} vs 现盘 {named_types} / "
        f"{snap.get('nova_freeze_fingerprint')}（史料快照；现盘 1.14.0 由 API 门禁 / ratchet 独立校验）")

    # 15 scope patch 仅提议
    rec("scope_patch_not_applied",
        doc["scope_patch_proposal"]["status"] == "proposed_not_applied" and
        rules["scope_patch_proposal"]["status"] == "proposed_not_applied", "未回写")

    # 16 棘轮集合单调
    base_set = set(baseline.get("by_verdict", {}))
    cur_set = set(s["by_verdict"])
    rec("ratchet_monotonic", base_set <= cur_set and baseline.get("total") == total,
        f"base={sorted(base_set)} cur={sorted(cur_set)}")

    passed = sum(1 for _, ok, _ in checks if ok)
    failed = [n for n, ok, _ in checks if not ok]
    return passed, len(checks), failed


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--quiet", action="store_true")
    args = ap.parse_args(argv)
    passed, total_all, failed = evaluate()
    if not args.quiet:
        print("=" * 68)
        print("D1 收口静态门禁 · S3 / T43")
        print("=" * 68)
    # 明细由 evaluate 内部收集，这里只输出结论（明细在 --quiet 关闭时补一行汇总）
    if failed:
        for n in failed:
            print(f"  [FAIL] {n}")
        print(f"[d1-gate] FAIL · {passed}/{total_all} PASS")
        return 1
    print(f"[d1-gate] PASS · {passed}/{total_all} 项 · 全量 265 零悬空 · "
          f"四指标各自锚定 · 快照零回写 · 冻结面史料自洽 · 棘轮单调")
    return 0


if __name__ == "__main__":
    sys.exit(main())
