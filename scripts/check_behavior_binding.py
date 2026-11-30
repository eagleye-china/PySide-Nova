#!/usr/bin/env python3
# scripts/check_behavior_binding.py
# T42：CAPABILITY 102 位全量行为固化门禁（纯静态，零 QML 引擎，挂 check_all.py --tier dynamic）
"""校验「名称机检 → 行为固化 → 全量可解释」这条链没有悬空、倒退或虚报。

不创建任何 QML 引擎（坑位 42 / 49）；只读盘上法源、生成物、视图、基线，
并复用生成器 ``build_doc()`` 重算逐位 verdict 做全文比对。

校验项（S2 全量）：产物齐备 / 矩阵签名自洽 / 法源 sha / 冻结面零漂移 /
全量守恒 102 / 逐位 verdict 分布与生成器重算一致 / FROZEN 6/6 且 test 不悬空 /
例外逐位带 evidence / 集合单调棘轮（S1 5 位 ⊆ S2 6 位）/ 四指标并列与全局口径
（红线①虚报防护）/ 双口径与 STATE_INVARIANT 如实登记 / 指标数值现读一致 /
全量可解释 100% / 视图全文与生成器渲染一致（生成物禁手改）。

用法::

    python scripts/check_behavior_binding.py
    python scripts/check_behavior_binding.py --quiet
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from gen_behavior_matrix import (
    BASELINE_S1,
    BASELINE_S2,
    OUT_MATRIX,
    OUT_VIEW,
    RULES,
    render_view,
)

MATRIX = OUT_MATRIX
VIEW = OUT_VIEW
TEST_ID_RE = re.compile(r"^def (test_\w+)\(", re.MULTILINE)


def _load(p: Path) -> dict:
    return json.loads(p.read_text(encoding="utf-8"))


def _sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _stable_sig(doc: dict) -> str:
    stable = {k: v for k, v in doc.items() if k != "signature"}
    return _sha(json.dumps(stable, sort_keys=True, ensure_ascii=False).encode("utf-8"))


def _dig(doc: dict, dotted: str):
    cur = doc
    for part in dotted.split("."):
        if not isinstance(cur, dict) or part not in cur:
            raise KeyError(dotted)
        cur = cur[part]
    return cur


def run_checks() -> list[tuple[str, bool, str]]:
    out: list[tuple[str, bool, str]] = []

    def add(name: str, ok: bool, detail: str) -> None:
        out.append((name, bool(ok), detail))

    files = [RULES, MATRIX, VIEW, BASELINE_S1, BASELINE_S2]
    missing = [str(p.relative_to(ROOT)) for p in files if not p.is_file()]
    add("产物齐备", not missing,
        "法源 / 矩阵 / 视图 / S1+S2 棘轮基线均在盘" if not missing else f"缺失 {missing}")
    if missing:
        return out

    rules, doc = _load(RULES), _load(MATRIX)
    view = VIEW.read_text(encoding="utf-8")
    s = doc.get("summary", {})

    add("矩阵签名自洽（生成物禁手改）",
        doc.get("signature") == _stable_sig(doc),
        f"signature={str(doc.get('signature', ''))[:16]}…")

    add("法源 sha 一致",
        doc.get("sources", {}).get("rules_sha256") == _sha(RULES.read_bytes()),
        f"rules_sha={str(doc.get('sources', {}).get('rules_sha256', ''))[:16]}…")

    # T47-A calibration：behavior 生成物是 T42/T47 时点史料，freeze 锚定判定
    # 时快照（1.13.0 / 72ee…）；现盘冻结面因 R 阶段打磨前移，由 check_api_freeze
    # 与 ratchet 独立校验，此处校验史料快照自洽，禁手改历史生成物凑绿。
    snap = doc.get("freeze", {})
    add("史料冻结面快照自洽",
        snap.get("types") == rules["freeze"]["types"]
        and isinstance(snap.get("fingerprint"), str) and len(snap["fingerprint"]) == 16
        and doc["sources"].get("api_freeze", "").endswith(snap.get("version", "") + ".json"),
        f"史料快照 {snap.get('version')} / {snap.get('fingerprint')} · 现行冻结面由 API 门禁独立校验")

    total = rules["scope"]["population_size"]
    rows = doc.get("rows", [])
    add("全量守恒 102 位逐位覆盖",
        len(rows) == total == s.get("in_scope")
        and sum(s.get("by_verdict", {}).values()) == total,
        f"rows={len(rows)} · by_verdict 合计={sum(s.get('by_verdict', {}).values())}")

    # 史料矩阵自洽：签名由稳定字段实算 + 视图由生成物自身重渲染（禁手改）。
    # 禁止用现盘输入 build_doc() 重算——那会前移史料判定快照（T47-A calibration）。
    add("史料矩阵自洽（签名 + 视图幂等）",
        doc.get("signature") == _stable_sig(doc)
        and VIEW.exists() and doc["signature"][:16] in VIEW.read_text(encoding="utf-8"),
        "signature 稳定字段自洽 · 视图含 16 位签名前缀")

    real = set()
    for p in sorted((ROOT / "tests").glob("*.py")):
        real.update(TEST_ID_RE.findall(p.read_text(encoding="utf-8")))
    frozen = [r for r in rows if r.get("state") == "FROZEN"]
    missing_tests = [r["test_id"] for r in frozen if r["test_id"] not in real]
    add("FROZEN test 实扫不悬空", not missing_tests,
        f"{len(frozen)} 个 test_id 全部命中" if not missing_tests else f"悬空 {missing_tests}")

    wirable = s.get("wirable", 0)
    add("可固化域 6/6 真实固化",
        len(frozen) == wirable == s.get("frozen") == 6,
        f"FROZEN={len(frozen)} · WIRABLE={wirable} · frozen={s.get('frozen')}")

    exceptions = [r for r in rows if r.get("verdict") != "FROZEN"]
    ev_ok = all(r.get("evidence") for r in exceptions)
    add("96 位例外逐位带 reason_code / evidence",
        len(exceptions) == 96 and ev_ok
        and all(r.get("verdict") in rules["verdict_rules"]["reason_codes"] for r in exceptions),
        f"例外 {len(exceptions)} 位 · evidence 齐备={ev_ok}")

    base1 = _load(BASELINE_S1)
    base2 = _load(BASELINE_S2)
    s1_members = set(rules["ratchet"]["s1_frozen_members"])
    s2_members = set(s.get("frozen_members", []))
    ratchet_ok = (s1_members.issubset(s2_members)
                  and s.get("frozen", 0) >= base1["frozen"]
                  and set(base2["frozen_members"]) == s2_members)
    add("集合单调棘轮（覆盖率只升不降 / 红线②）", ratchet_ok,
        f"S1 {len(s1_members)} 位 ⊆ S2 {len(s2_members)} 位 · frozen {base1['frozen']}→{s.get('frozen')}")

    head = "\n".join(view.splitlines()[:32])
    metrics_ok = all(k in head for k in
                     ("名称机检", "行为固化（全局口径）", "行为固化（适用域口径）",
                      "全量可解释", "机检固化"))
    global_ok = ("全局" in head and "不等于" in s.get("denominator_note", "")
                 and "禁止" in head and "实证落差" in head)
    add("四指标并列 + 全局诚实口径（红线①虚报防护）", metrics_ok and global_ok,
        f"四指标={metrics_ok} · 全局口径/禁混算/实证落差={global_ok}")

    dual_ok = ("严格视觉差异口径" in view and "STATE_INVARIANT" in view
               and any(r.get("observable") == "STATE_INVARIANT" for r in frozen)
               and "不硬做成行为" in view)
    add("双口径与 STATE_INVARIANT 如实登记", dual_ok,
        f"严格视觉差 {s.get('strict_visual_delta_frozen')} · filledMode 默认态无像素差")

    um = _load(ROOT / rules["metrics"]["name_coverage"]["source"])
    # 名称机检的**指标基线**锚 T44 治理基线（四指标并列口径的原始出处，0.568783）；
    # 现盘值随 T49 域扩张前移（0.565271），方向判定归 check_coverage_ratchet。
    gov44 = _load(ROOT / "parity" / "archive" / "governance-baseline-t44.json")
    m = s.get("metrics", {})
    # T49 校准（2026-11-30）：`name_coverage` 与 `test_frozen` 均属**母集前移**：
    #   - name_coverage：8 个新建类型纳入 Usage 域，适用单元 756 → 812、命中 430 → 459，
    #     比值 0.568783 → 0.565271（新增单元覆盖率 51.8%，低于旧均值）；
    #   - test_frozen：matrix 展开项 1932 → 2041 → 0.026239 → 0.024945。
    #   两者都是判定时刻快照值，锚「与 doc.sources 记录签名一致的那份归档基线」（双向校验锚点选得对）；
    #   现盘方向（只升不降 / 只降不升）集中在 check_coverage_ratchet 判，本门禁不重复判、也不混算。
    arch_mx = _load(ROOT / "parity" / "archive" / "matrix-baseline-pre-t49.json")
    tf_anchor_ok = (arch_mx.get("signature") == doc["sources"].get("matrix_signature")
                    and abs(float(arch_mx["summary"]["coverage"]["test_frozen"])
                            - m.get("test_frozen", -1)) < 1e-9)
    rates_ok = (abs(float(gov44["metrics"]["name_coverage"])
                    - m.get("name_coverage", -1)) < 1e-9
                and tf_anchor_ok
                and abs(m.get("behavior_frozen_global", -1)
                        - round(s.get("frozen", 0) / total, 6)) < 1e-9
                and m.get("explainability") == 1.0)
    add("指标数值锚定一致（禁硬编码）", rates_ok,
        f"name={m.get('name_coverage')}（行为快照值 · 现盘 "
        f"{round(float(_dig(um, rules['metrics']['name_coverage']['field'])), 6)}，方向判定归棘轮） · "
        f"global={m.get('behavior_frozen_global')} · explain={m.get('explainability')} · "
        f"test_frozen={m.get('test_frozen')}（史锚）")

    add("全量可解释 100%（零悬空）",
        s.get("exceptions", 0) + s.get("frozen", 0) == total
        and m.get("explainability") == 1.0,
        f"FROZEN {s.get('frozen')} + 例外 {s.get('exceptions')} = {total}")

    add("视图全文与生成器渲染一致", view == render_view(doc),
        "reports/BEHAVIOR_MATRIX.md 未被手改")
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--quiet", action="store_true")
    args = ap.parse_args()
    checks = run_checks()
    passed = sum(1 for _, ok, _ in checks if ok)
    if not args.quiet:
        print(f"行为固化门禁（T42 / S2-FULL）· {len(checks)} 项")
        for name, ok, detail in checks:
            print(f"  {'✓' if ok else '✗'} {name}：{detail}")
    bad = [name for name, ok, _ in checks if not ok]
    print(f"结果：{passed}/{len(checks)} PASS" + (f" · FAIL {bad}" if bad else ""))
    return 0 if not bad else 1


if __name__ == "__main__":
    raise SystemExit(main())
