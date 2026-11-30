#!/usr/bin/env python3
# scripts/gen_t46_belonging.py
# 超越 Quasar · T46 / S6：53 条 NO_NOVA_COUNTERPART 组件级归属判定 + 二级提案细分
"""生成 ``parity/t46_belonging.json`` / ``reports/T46_BELONGING.md`` / 归档基线（均为生成物，禁手改）。

**输入（全部机读，逐项结论禁手写）**：

1. ``parity/t46_belonging_rules.json`` —— 唯一手写法源：判定口径 / 对标承接锚点 / variant 锚点 /
   internal 锚点 / 二级提案细分 / 账实校准 / 诚实边界 / 零回写
2. ``parity/breadth.json::entries`` —— B3 批次 53 条唯一机读靶面（reason_code == NO_NOVA_COUNTERPART）
3. ``src/pyside_nova/qml/**/*.qml`` —— 对标承接锚点头部注释现读校验 + NovaSpinner._variants 源码实扫
4. ``upstream/cache/api-2.35.5/*.json`` —— type / internal 标记 / 成员形态，desc 仅作 evidence
5. ``api/nova-api-*.json::types`` —— 冻结面（自动探测最新，同 gen_parity_matrix.py）

**判定优先级 V1(internal) > V2(对标承接) > V3(variant命中) > V4~V7(新增提案)**，全部基于磁盘事实；
对标锚点若头部注释缺失即 FAIL（法源链不留悬空）。本生成器只做判定，零 QML / 零 api/ / 零版本号 / 零重签。

用法::

    python scripts/gen_t46_belonging.py --dry-run   # 只打印汇总，不写盘
    python scripts/gen_t46_belonging.py --apply     # 写 parity + reports + 归档基线
    python scripts/gen_t46_belonging.py --check     # 五重校验

退出码：0 = 成功 / 一致；1 = 幂等漂移 / 法源链悬空 / 守恒破坏 / 前置缺失。
零时间戳参与签名：signature 由稳定字段 sha256 得出。
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from collections import Counter
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RULES_PATH = ROOT / "parity" / "t46_belonging_rules.json"
BREADTH_PATH = ROOT / "parity" / "breadth.json"
OUT_PATH = ROOT / "parity" / "t46_belonging.json"
VIEW_PATH = ROOT / "reports" / "T46_BELONGING.md"
BASELINE_PATH = ROOT / "parity" / "archive" / "t46-belonging-baseline-t46.json"
QML_ROOT = ROOT / "src" / "pyside_nova" / "qml"
UP_DIR = ROOT / "upstream" / "cache" / "api-2.35.5"


def _sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _stable_signature(doc: dict) -> str:
    stable = {k: v for k, v in doc.items() if k not in ("signature", "generated_at")}
    return _sha256(json.dumps(stable, sort_keys=True, ensure_ascii=False).encode("utf-8"))


def read_json(path: Path) -> dict:
    if not path.exists():
        raise FileNotFoundError(f"法源缺失：{path}")
    return json.loads(path.read_text(encoding="utf-8"))


def latest_freeze() -> tuple[Path, dict]:
    files = sorted(
        (ROOT / "api").glob("nova-api-*.json"),
        key=lambda p: tuple(int(x) for x in p.stem[len("nova-api-"):].split(".")),
    )
    if not files:
        raise FileNotFoundError("冻结面缺失")
    return files[-1], json.loads(files[-1].read_text(encoding="utf-8"))


def load_qml() -> dict[str, str]:
    return {p.relative_to(ROOT).as_posix(): p.read_text(encoding="utf-8")
            for p in QML_ROOT.rglob("*.qml")}


def head_text(text: str, lines: int = 8) -> str:
    return "\n".join(text.splitlines()[:lines])


def spinner_variants(allqml: dict[str, str], va: dict) -> set[str]:
    """NovaSpinner._variants 源码实扫，禁手写。"""
    path = va["source"]
    text = allqml.get(path)
    if text is None:
        raise ValueError(f"variant 锚点文件缺失：{path}")
    for ln in text.splitlines():
        if va["field"] in ln and "var" in ln:
            return set(re.findall(r'"([a-z]+)"', ln))
    raise ValueError(f"variant 锚点字段缺失：{path}::{va['field']}")


def verify_counterpart_anchors(rules: dict, allqml: dict[str, str]) -> list[dict]:
    """对标承接锚点现读校验：头部注释 keyword 缺失即 FAIL（法源链不留悬空）。"""
    out: list[dict] = []
    for a in rules["counterpart_anchors"]["anchors"]:
        text = allqml.get(a["evidence_file"])
        if text is None:
            raise ValueError(f"对标承接证据文件缺失：{a['evidence_file']}")
        head = head_text(text)
        for up in a["upstream"]:
            if a["evidence_keyword"] not in head:
                raise ValueError(f"对标承接证据缺失：{a['evidence_file']} 头部无「{a['evidence_keyword']}」(上游 {up})")
            out.append({"upstream": up, "nova": a["nova"],
                        "evidence_file": a["evidence_file"], "evidence_keyword": a["evidence_keyword"]})
    return out


def upstream_meta(upstream: str) -> dict:
    p = UP_DIR / upstream
    if not p.exists():
        raise FileNotFoundError(f"上游 meta 缺失：{upstream}")
    return json.loads(p.read_text(encoding="utf-8"))


def member_shape(j: dict) -> dict:
    return {k: len(v) for k, v in j.items()
            if k not in ("type", "meta", "internal") and isinstance(v, dict)}


def adjudicate(rules: dict, breadth: dict, allqml: dict[str, str]) -> dict:
    # 现读锚点
    anchor_map = {a["upstream"]: a for a in verify_counterpart_anchors(rules, allqml)}
    variants = spinner_variants(allqml, rules["variant_anchor"])
    va_src = rules["variant_anchor"]["source"]

    b3 = [e for e in breadth["entries"] if e.get("reason_code") == "NO_NOVA_COUNTERPART"]
    if not b3:
        raise ValueError("B3 靶面为空")

    rows: list[dict] = []
    for e in b3:
        up = e["upstream"].removesuffix(".json")
        j = upstream_meta(e["upstream"])
        shape = member_shape(j)
        base_ev = {
            "upstream_type": e["upstream_type"], "upstream": up,
            "meta_docs_url": (j.get("meta") or {}).get("docsUrl", ""),
            "member_shape": shape, "unexpanded_member_items": e["unexpanded_member_items"],
        }

        # V1 internal
        if j.get("internal") is True:
            state, rc, pk = "N/A", "INTERNAL_META", "N/A"
            ev = {**base_ev, "internal": True, "basis": "上游 internal=true，内部元数据非公共组件 API"}
        # V2 对标承接
        elif up in anchor_map:
            a = anchor_map[up]
            state, rc, pk = "N/A", "SEMANTIC_EQUIVALENT", "N/A"
            ev = {**base_ev, "counterpart": a["nova"], "evidence_file": a["evidence_file"],
                  "evidence_keyword": a["evidence_keyword"], "basis": "Nova QML 头部注释显式对标承接"}
        # V3/V4 QSpinner 族
        elif up.startswith("QSpinner"):
            sp_shape = up[len("QSpinner"):].lower()
            if sp_shape in variants:
                state, rc, pk = "N/A", "VARIANT_EQUIVALENT", "N/A"
                ev = {**base_ev, "variant": sp_shape, "variant_source": va_src,
                      "basis": "NovaSpinner._variants 源码命中该 shape"}
            else:
                state, rc, pk = "NEW_COMPONENT", "NO_VARIANT_IMPLEMENTATION", "ADD_VARIANT"
                ev = {**base_ev, "shape": sp_shape, "variant_source": va_src,
                      "basis": "NovaSpinner._variants 现盘无此 shape，须新增 variant 分支"}
        # V5 plugin
        elif e["upstream_type"] == "plugin":
            state, rc, pk = "NEW_COMPONENT", "NO_SERVICE_COUNTERPART", "NEW_SERVICE"
            ev = {**base_ev, "basis": "冻结面无对应服务单例类型，须新增 Service"}
        # V6 directive
        elif e["upstream_type"] == "directive":
            state, rc, pk = "NEW_COMPONENT", "NO_BEHAVIOR_COUNTERPART", "NEW_BEHAVIOR"
            ev = {**base_ev, "basis": "冻结面无对应 Behavior 类型，须新增行为"}
        # V7 component
        elif e["upstream_type"] == "component":
            state, rc, pk = "NEW_COMPONENT", "NO_COMPONENT_COUNTERPART", "NEW_COMPONENT"
            note = ""
            if not shape:
                note = "空 API（trigger 形态）"
            elif set(shape) == {"methods"}:
                note = "仅 methods（Vue mixin 形态）"
            ev = {**base_ev, "basis": "冻结面无对应组件类型，须新增组件", "shape_note": note}
        else:
            raise ValueError(f"未知 upstream_type：{e['upstream_type']} ({up})")

        vrule = next((v for v in rules["verdict_rules"] if v["reason_code"] == rc), None)
        if vrule is None or vrule["verdict_state"] != state:
            raise ValueError(f"判定无对应法源规则：{state}/{rc}")

        rows.append({
            "upstream": e["upstream"], "upstream_type": e["upstream_type"],
            "layer": e["layer"], "family": e["family"],
            "verdict_state": state, "reason_code": rc, "proposal_kind": pk,
            "requires_additive": pk != "N/A",
            "outcome": vrule["outcome"], "evidence": ev,
        })

    # 守恒与校准
    total = len(rows)
    by_state = dict(Counter(r["verdict_state"] for r in rows))
    by_rc = dict(Counter(r["reason_code"] for r in rows))
    by_pk = dict(Counter(r["proposal_kind"] for r in rows))
    spinner_total = sum(1 for r in rows if r["upstream"][:-5].startswith("QSpinner"))
    spinner_hit = sum(1 for r in rows if r["reason_code"] == "VARIANT_EQUIVALENT")
    spinner_miss = sum(1 for r in rows if r["reason_code"] == "NO_VARIANT_IMPLEMENTATION")

    freeze_path, freeze_doc = latest_freeze()
    doc = {
        "schema": "nova-t46-belonging/1",
        "case": rules["case"],
        "rules_sha": _sha256(RULES_PATH.read_bytes()),
        "sources": {
            "breadth_upstream_manifest_signature": breadth["sources"]["upstream_manifest_signature"],
            "breadth_matrix_signature": breadth["sources"]["matrix_signature"],
            "breadth_summary_component_gap_entries": breadth["summary"]["component_gap_entries"],
            "breadth_summary_unexpanded_member_items": breadth["summary"]["unexpanded_member_items"],
            "freeze_file": freeze_path.name,
            "freeze_version": freeze_doc["apiVersion"],
            "freeze_types": len(freeze_doc["types"]),
            "freeze_fingerprint": freeze_doc["fingerprint"],
            "variant_source": va_src,
            "counterpart_anchors_verified": len(anchor_map),
        },
        "scope_calibration": {
            "csa_wording_variant": "旧表述「8 型承接 22 变体」（史料，不圆场）",
            "spinner_upstream_total": spinner_total,
            "spinner_variant_hit": spinner_hit,
            "spinner_variant_miss": spinner_miss,
            "ring_note": "ring 为 NovaSpinner 第 8 变体，但上游无 QSpinnerRing.json，不计入 22 条命中。",
            "g_tier_discrepancy": rules["cadence"]["g_tier_discrepancy"],
            "note": "按现盘源码实扫校准，不圆场、不静默跳过。",
        },
        "summary": {
            "total": total,
            "by_verdict_state": by_state,
            "by_reason_code": by_rc,
            "by_proposal_kind": by_pk,
            "zero_orphan": all(r["verdict_state"] and r["reason_code"] and r["proposal_kind"] and r["evidence"] for r in rows),
            "unexpanded_sum": sum(r["evidence"]["unexpanded_member_items"] for r in rows),
            "additive_pipeline_total": sum(1 for r in rows if r["requires_additive"]),
            "resign_gate": "PENDING_CSA",
        },
        "rows": rows,
        "resign_chain": rules["resign_chain"],
        "honesty": {
            "boundary": rules["honesty_boundary"],
            "zero_writeback": rules["zero_writeback"],
            "all_metrics_parallel": True,
            "forbid_single_pretty_number": True,
        },
    }
    doc["signature"] = _stable_signature(doc)
    return doc


def render_view(doc: dict, rules: dict) -> str:
    s = doc["summary"]
    sc = doc["scope_calibration"]
    L: list[str] = []
    add = L.append

    add("# T46 · 组件级归属判定（B3 · 53 条 NO_NOVA_COUNTERPART）")
    add("")
    add("> **生成物，禁手改** · 唯一手写法源 `parity/t46_belonging_rules.json` · 生成器 `scripts/gen_t46_belonging.py`")
    add(f"> 签名 `{doc['signature']}` · 冻结面 `{doc['sources']['freeze_file']}` / `{doc['sources']['freeze_version']}` / `{doc['sources']['freeze_types']}` 类型 / `{doc['sources']['freeze_fingerprint']}`")
    add("")
    add("## 0. 诚实声明（红线①②）")
    add("")
    add("53 条是「在冻结面 147 类型中无同名对应类型」，**不等于功能缺失**。承接面由三类磁盘事实推导：")
    add("QML 头部注释显式对标、NovaSpinner._variants 源码实扫、上游 internal 标记。未被承接者如实落为新增提案，不凭印象判。")
    add("")
    add("**本轮是「归属判定 + 提案细分」，不是覆盖率提升**：零 QML / 零 `api/` / 零版本号 / 零重签；既有五指标相对 T45 零增量。")
    add("")
    add("### 五指标并列（口径不同，禁止混算 / 禁止单列漂亮数字）")
    add("")
    add("| 指标 | 口径 | 本轮变化 |")
    add("|---|---|---|")
    add("| 名称机检 | Usage 用法单元 · 名称可机检命中（非像素级复刻） | 零增量 |")
    add("| 行为固化（全局 / 适用域） | T38 能力位 · 全量 / WIRABLE 分母 | 零增量 |")
    add("| 机检固化 | API 成员展开项 | 零增量 |")
    add("| P0 机检固化 | 矩阵 P0 适用项 | 零增量 |")
    add("| D1 收口可解释 | D1 收口 · 逐条终局判定 | 零增量 |")
    add(f"| **T46 归属判定可解释** | 本轮新增 · {s['total']} 条逐条判定 | 零悬空 `{s['zero_orphan']}` |")
    add("")
    add(f"- 逐条守恒 **{s['total']}/{s['total']}**，`unexpanded` 合计 **{s['unexpanded_sum']}**（与 breadth 台账一致）。")
    add(f"- **additive 提案合计 {s['additive_pipeline_total']}**，重签门禁 **`{s['resign_gate']}`**：全部为待立项提案、`proposed_not_applied`，不搭车。")
    add("")
    add("## 1. 账实校准（账实不符必校准）")
    add("")
    add("### ① QSpinner 变体数收紧")
    add("")
    add(f"> 旧表述「8 型承接 22 变体」为史料、不圆场。按 `{doc['sources']['variant_source']}` 源码实扫：22 个 QSpinner* 中精确命中 **{sc['spinner_variant_hit']}** 个，未实现 **{sc['spinner_variant_miss']}** 个。")
    add(f"> {sc['ring_note']}")
    add("")
    add("### ② 治理周巡 G 档账实差异")
    add("")
    add(f"> {sc['g_tier_discrepancy']}")
    add("")
    add("## 2. 判定总览")
    add("")
    add("| verdict_state | 条数 |")
    add("|---|---:|")
    for k, v in sorted(s["by_verdict_state"].items(), key=lambda x: -x[1]):
        add(f"| `{k}` | {v} |")
    add(f"| **合计** | **{s['total']}** |")
    add("")
    add("| reason_code | 条数 |")
    add("|---|---:|")
    for k, v in sorted(s["by_reason_code"].items(), key=lambda x: -x[1]):
        add(f"| `{k}` | {v} |")
    add("")
    add("| proposal_kind（二级细分） | 条数 | 含义 |")
    add("|---|---:|---|")
    for k, v in sorted(s["by_proposal_kind"].items(), key=lambda x: -x[1]):
        add(f"| `{k}` | {v} | {rules['proposal_kinds'][k]} |")
    add("")
    add("## 3. 逐条归属判定（53 条零节选）")
    add("")
    add("| # | 上游条目 | type | 层 | verdict | reason_code | proposal_kind | 承接/提案依据 |")
    add("|---:|---|---|---|---|---|---|---|")
    for i, r in enumerate(doc["rows"], 1):
        ev = r["evidence"]
        if ev.get("counterpart"):
            basis = f"对标承接 → `{ev['counterpart']}`"
        elif ev.get("variant"):
            basis = f"variant 命中 `{ev['variant']}`"
        elif ev.get("shape"):
            basis = f"未实现 shape `{ev['shape']}`"
        elif ev.get("internal"):
            basis = "上游 internal=true"
        else:
            basis = ev.get("basis", "")
        note = ev.get("shape_note", "")
        basis = (basis + (f" · {note}" if note else "")).replace("|", "\\|")
        add(f"| {i} | `{r['upstream']}` | `{r['upstream_type']}` | `{r['layer']}` | `{r['verdict_state']}` | `{r['reason_code']}` | `{r['proposal_kind']}` | {basis} |")
    add("")
    add("> 每条 evidence 含上游 meta.docsUrl / member_shape / unexpanded_member_items，机读详见生成物 `parity/t46_belonging.json`。")
    add("")
    add("## 4. additive 重签级联（T46-B 前置）")
    add("")
    add(f"> {rules['resign_chain']['note']}")
    add("")
    add(f"- 级联清册引用 `{rules['resign_chain']['reference']}`（本层不复制逐项清单，避免悬空）。")
    add(f"- 门禁 `{rules['resign_chain']['status']}`：{rules['resign_chain']['charter_boundary']}")
    add(f"- {rules['resign_chain']['release']}")
    add("")
    add("## 5. 法源链 / 门禁 / 边界")
    add("")
    add("```text")
    add("parity/t46_belonging_rules.json（唯一手写法源，逐项结论禁手写）")
    add("  └─ scripts/gen_t46_belonging.py  --dry-run / --apply / --check")
    add("       ├─ parity/t46_belonging.json            机读生成物（53 条逐项判定 + 二级提案细分）")
    add("       ├─ reports/T46_BELONGING.md             人读视图（53 条零节选）")
    add("       └─ parity/archive/t46-belonging-baseline-t46.json  棘轮基线（首轮写入后不回改）")
    add("  └─ scripts/check_t46_belonging.py          静态门禁（挂 check_all.py --tier dynamic）")
    add("  └─ tests/test_t46_belonging.py             pytest 子集（纯静态，无 QML 引擎）")
    add("```")
    add("")
    add("### 诚实边界")
    add("")
    for x in rules["honesty_boundary"]:
        add(f"- {x}")
    add("")
    add("### 零回写清单")
    add("")
    for x in rules["zero_writeback"]:
        add(f"- `{x}`")
    add("")
    add("---")
    add("")
    add(f"*零 QML / 零 `api/` / 零版本号 / 零重签 / 零发布 · 冻结面 `{doc['sources']['freeze_version']}` / `{doc['sources']['freeze_types']}` 类型 / `{doc['sources']['freeze_fingerprint']}` 零漂移 · 发布归 CSA。*")
    return "\n".join(L) + "\n"


def baseline_doc(doc: dict) -> dict:
    return {
        "schema": "nova-t46-baseline/1",
        "case_id": "T46",
        "signature": doc["signature"],
        "rules_sha": doc["rules_sha"],
        "sources": doc["sources"],
        "summary": doc["summary"],
        "scope_calibration": doc["scope_calibration"],
        "note": "首轮 --apply 写入后不回改；口径变更须登记 calibration 并经 CSA 明示，以独立议题新增基线。",
    }


def check() -> int:
    """史料自洽校验（T47-A calibration）。

    T47 additive 重签后现盘冻结面已前移。本校验锁定生成物记录的史料时点快照：
    用生成物自身重渲染视图与基线，验证史料未被篡改。**禁止**再用现盘输入
    ``build()`` 与磁盘比对——那会用 T47 后的冻结面重算 T46 判定，等于圆场史料。
    """
    errors: list[str] = []
    try:
        rules = read_json(RULES_PATH)
        cur = read_json(OUT_PATH)
        base = read_json(BASELINE_PATH)
    except (FileNotFoundError, KeyError, ValueError) as e:
        print(f"[t46] FAIL · 前置缺失：{e}")
        return 1

    # 1 法源 sha 锁定
    if cur.get("rules_sha") != _sha256(RULES_PATH.read_bytes()):
        errors.append("法源 sha 漂移")
    # 2 生成物签名自洽
    if cur.get("signature") != _stable_signature(cur):
        errors.append("parity/t46_belonging.json 签名不自洽")
    # 3 sources 史料快照与归档基线一致
    if cur.get("sources") != base.get("sources"):
        errors.append("sources 史料快照与归档基线漂移")
    if base.get("signature") != cur.get("signature"):
        errors.append("归档基线签名与生成物不一致")
    # 4 守恒 / 零悬空（史料内部自洽）
    s = cur.get("summary", {})
    if len(cur.get("rows", [])) != s.get("total") or not s.get("zero_orphan"):
        errors.append("全量守恒/零悬空破坏")
    if sum(s.get("by_verdict_state", {}).values()) != s.get("total") or \
       sum(s.get("by_reason_code", {}).values()) != s.get("total") or \
       sum(s.get("by_proposal_kind", {}).values()) != s.get("total"):
        errors.append("分布求和守恒破坏")
    if s.get("unexpanded_sum") != cur.get("sources", {}).get("breadth_summary_unexpanded_member_items"):
        errors.append("unexpanded 合计漂移")
    if s.get("additive_pipeline_total") != sum(1 for r in cur.get("rows", []) if r.get("requires_additive")):
        errors.append("additive 计数漂移")
    # 5 视图由史料自身渲染，全文幂等
    try:
        want_view = render_view(cur, rules)
        if not VIEW_PATH.exists() or VIEW_PATH.read_text(encoding="utf-8") != want_view:
            errors.append("reports/T46_BELONGING.md 全文漂移")
    except (KeyError, ValueError) as e:
        errors.append(f"史料视图渲染失败：{e}")
    # 6 归档基线字节幂等
    want = json.dumps(baseline_doc(cur), ensure_ascii=False, sort_keys=True, indent=2) + "\n"
    if BASELINE_PATH.read_text(encoding="utf-8") != want:
        errors.append("归档基线字节漂移")
    # 7 法源链纪律
    if "rows" in rules:
        errors.append("法源内出现逐项结论（禁手写）")

    if errors:
        for e in errors:
            print(f"[t46] FAIL · {e}")
        return 1
    print("[t46] PASS · 史料自洽校验（法源 sha / 生成物签名 / sources 快照锚 / 守恒零悬空 / 视图幂等 / 基线字节不变）")
    print(f"[t46] 史料冻结面 {cur['sources']['freeze_file']} · verdict={s['by_verdict_state']} · proposal_kind={s['by_proposal_kind']}")
    print(f"[t46] unexpanded={s['unexpanded_sum']} · additive={s['additive_pipeline_total']} · resign_gate={s['resign_gate']}")
    return 0


def build() -> tuple[dict, str]:
    rules = read_json(RULES_PATH)
    breadth = read_json(BREADTH_PATH)
    allqml = load_qml()
    doc = adjudicate(rules, breadth, allqml)
    doc["generated_at"] = datetime.now().isoformat(timespec="seconds")
    return doc, render_view(doc, rules)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="T46 组件级归属判定 + 二级提案细分")
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--dry-run", action="store_true")
    g.add_argument("--apply", action="store_true")
    g.add_argument("--check", action="store_true", help="史料自洽校验")
    ap.add_argument("--force-resign", action="store_true",
                    help="显式授权现盘输入相对史料快照前移时仍 --apply（须 CSA 明示 + 登记 calibration）")
    args = ap.parse_args(argv)

    if args.check:
        return check()
    try:
        doc, view = build()
    except (FileNotFoundError, KeyError, ValueError) as e:
        print(f"[t46] FAIL · {e}")
        return 1
    # 史料防误覆盖：现盘输入已前移时拒绝覆写时点快照（史料不圆场）
    if args.apply and OUT_PATH.exists() and not args.force_resign:
        old_sources = read_json(OUT_PATH).get("sources", {})
        if old_sources != doc["sources"]:
            print("[t46] FAIL · 现盘输入已相对史料快照前移；拒绝 --apply 覆盖史料。")
            print("[t46] 立新时点基线须 CSA 明示 + 登记 calibration + --force-resign。")
            return 1
    s = doc["summary"]
    if args.dry_run:
        print(f"[t46] dry-run · total={s['total']} · verdict={s['by_verdict_state']}")
        print(f"[t46] proposal_kind={s['by_proposal_kind']} · unexpanded={s['unexpanded_sum']}")
        print(f"[t46] spinner hit/miss={doc['scope_calibration']['spinner_variant_hit']}/{doc['scope_calibration']['spinner_variant_miss']}")
        return 0
    OUT_PATH.write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    VIEW_PATH.write_text(view, encoding="utf-8")
    if not BASELINE_PATH.exists():
        BASELINE_PATH.write_text(json.dumps(baseline_doc(doc), ensure_ascii=False, sort_keys=True, indent=2) + "\n", encoding="utf-8")
    print(f"[t46] apply · signature={doc['signature']}")
    for p in (OUT_PATH, VIEW_PATH, BASELINE_PATH):
        print(f"[t46] → {p.relative_to(ROOT)}")
    print(f"[t46] total={s['total']} · additive={s['additive_pipeline_total']} · resign_gate={s['resign_gate']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
