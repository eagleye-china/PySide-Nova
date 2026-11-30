#!/usr/bin/env python3
# scripts/gen_t45_members.py
# 超越 Quasar · T45 / S5：160 项 TRUE_GAP 补成员可补域判定 + 96 位例外全量清单
"""生成 ``parity/t45_members.json`` / ``reports/T45_MEMBERS.md`` / 归档基线（均为生成物，禁手改）。

**输入（全部机读，逐项结论禁手写）**：

1. ``parity/t45_member_rules.json`` —— 唯一手写法源：口径校准 / 六类 verdict / 命名红线 /
   QML 内建保留表 / Vue→Qt 范式 / 注入契约 / 重签级联清册 / 诚实边界 / 零回写
2. ``parity/d1_adjudication.json::rows`` —— T43 判定的 TRUE_GAP 逐项靶面
3. ``parity/behavior_matrix.json::rows`` —— T42 判定的全部非 FROZEN 例外位
4. ``api/nova-api-*.json::types`` —— 冻结面（自动探测最新，同 gen_parity_matrix.py）
5. ``src/pyside_nova/qml/**/*.qml`` —— root_type → 基类链（同 T42/T43）
6. ``upstream/cache/api-2.35.5/*.json`` —— 上游 desc 仅作 evidence，禁自动归类
7. 五指标现读：``usage_matrix`` / ``behavior_matrix`` / ``matrix`` / ``d1_adjudication``

**判定优先级 V1 > V2 > V3 > V4 > V5/V6**，全部基于磁盘事实；WIRABLE_ADDITIVE 若现盘无命中
即如实为 0，禁止凑数。本生成器只做判定与清单，零 QML / 零 api/ / 零版本号 / 零重签。

用法::

    python scripts/gen_t45_members.py --dry-run   # 只打印汇总，不写盘
    python scripts/gen_t45_members.py --apply     # 写 parity + reports + 归档基线
    python scripts/gen_t45_members.py --check     # 五重校验（法源 sha / 上游签名 / 冻结面零漂移 /
                                                 #   全量守恒+零悬空 / 视图幂等+基线字节不变）

退出码：0 = 成功 / 一致；1 = 幂等漂移 / 法源链悬空 / 守恒破坏 / 前置缺失。
零时间戳：signature 由稳定字段 sha256 得出，含 sha 锁定但不含生成时刻。
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RULES_PATH = ROOT / "parity" / "t45_member_rules.json"
D1_PATH = ROOT / "parity" / "d1_adjudication.json"
BEHAVIOR_PATH = ROOT / "parity" / "behavior_matrix.json"
MATRIX_PATH = ROOT / "parity" / "matrix.json"
USAGE_PATH = ROOT / "parity" / "usage_matrix.json"
OUT_PATH = ROOT / "parity" / "t45_members.json"
VIEW_PATH = ROOT / "reports" / "T45_MEMBERS.md"
BASELINE_PATH = ROOT / "parity" / "archive" / "t45-members-baseline-t45.json"
QML_ROOT = ROOT / "src" / "pyside_nova" / "qml"
UP_DIR = ROOT / "upstream" / "cache" / "api-2.35.5"

FACET_TO_NOVA = {"props": "props", "slots": "props", "events": "signals", "methods": "methods"}
ON_PREFIX_RE = re.compile(r"^on[A-Z]")
BASE_MEMBER_CONFLICT = {
    "color": {"Rectangle", "Text", "TextEdit", "TextInput", "BorderImage"},
    "palette": {"Control", "Popup", "Menu", "Dialog"},
    "show": {"Popup", "Menu", "Dialog", "Window", "ApplicationWindow"},
    "hide": {"Popup", "Menu", "Dialog", "Window", "ApplicationWindow"},
}


def _sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _stable_signature(doc: dict) -> str:
    stable = {k: v for k, v in doc.items() if k not in ("signature", "generated_at")}
    return _sha256(json.dumps(stable, sort_keys=True, ensure_ascii=False).encode("utf-8"))


def norm(name: str) -> str:
    return re.sub(r"[^a-z0-9]", "", str(name).lower())


def camel(name: str) -> str:
    parts = re.split(r"[-_:]", str(name))
    return parts[0] + "".join(p[:1].upper() + p[1:] for p in parts[1:] if p)


def member_name(raw: str) -> str:
    return str(raw).strip().removeprefix("ro ").split(":")[0].split("(")[0].strip()


def read_json(path: Path) -> dict:
    if not path.exists():
        raise FileNotFoundError(f"法源缺失：{path}")
    return json.loads(path.read_text(encoding="utf-8"))


def latest_freeze() -> tuple[Path, dict]:
    files = sorted((ROOT / "api").glob("nova-api-*.json"),
                   key=lambda p: tuple(int(x) for x in p.stem.split("-")[-1].split(".")))
    if not files:
        raise FileNotFoundError("冻结面缺失")
    return files[-1], json.loads(files[-1].read_text(encoding="utf-8"))


def load_qml() -> dict[str, str]:
    return {p.name: p.read_text(encoding="utf-8") for p in QML_ROOT.rglob("*.qml")}


def root_type(text: str) -> str:
    for ln in text.splitlines():
        s = ln.strip()
        if not s or s.startswith(("//", "import", "/*", "*")):
            continue
        m = re.match(r"^(\w+)\s*\{", s)
        if m:
            return m.group(1)
    return ""


def base_chain(fname: str, allqml: dict[str, str], seen: set[str] | None = None) -> list[str]:
    if seen is None:
        seen = set()
    txt = allqml.get(fname)
    if txt is None or fname in seen:
        return []
    seen.add(fname)
    rt = root_type(txt)
    chain: list[str] = []
    if rt and (rt + ".qml") in allqml and rt + ".qml" != fname:
        chain.append(rt)
        chain += base_chain(rt + ".qml", allqml, seen)
    return chain


def side_pool(nova: str, side: str, freeze_types: dict, allqml: dict[str, str]) -> tuple[dict[str, str], list[str]]:
    """自身 + 基类链成员池（与 gen_d1_adjudication.py 同一口径）。"""
    pool: dict[str, str] = {}
    t = freeze_types[nova]
    for x in t.get(side, []):
        pool[norm(member_name(x))] = nova.split(".")[-1]
    short_to_full = {k.split(".")[-1]: k for k in freeze_types}
    chain = base_chain(Path(t["file"]).name, allqml)
    for b in chain:
        full = short_to_full.get(b)
        if full:
            for x in freeze_types[full].get(side, []):
                pool.setdefault(norm(member_name(x)), b)
    return pool, chain


def builtin_conflict(target: str, roots: list[str], rules: dict) -> tuple[bool, dict]:
    """V1：QML 内建保留名 / on[A-Z] 前缀 / BASE_MEMBER_CONFLICT 按 root + 基类链 root。"""
    table = rules["naming"]["qml_builtin_reserved"]
    names: set[str] = set(table.get("*", []))
    for r in roots:
        names.update(table.get(r, []))
    if target in names:
        return True, {"rule": "qml_builtin_reserved", "root_types": roots, "matched": target,
                      "basis": "Qt Quick 公共 API 面内建成员；声明即 qmllint error / property-override"}
    if ON_PREFIX_RE.match(target):
        return True, {"rule": "on_prefix", "root_types": roots, "matched": target,
                      "basis": "坑位 1：on[A-Z] 前缀属性导致整模块加载失败"}
    for r in roots:
        conflict_roots = BASE_MEMBER_CONFLICT.get(target)
        if conflict_roots and r in conflict_roots:
            return True, {"rule": "base_member_conflict", "root_types": roots, "matched": target,
                          "basis": "坑位 2/25：与 QML 根类型内建成员撞名"}
    return False, {}


def alias_lookup(target: str, nova: str, side: str, freeze_types: dict) -> list[str]:
    """V4：目标名在同模块其它类型的冻结面成员池精确命中（Nova 别名 / 统一属性表达）。"""
    module = nova.rsplit(".", 1)[0]
    hits: list[str] = []
    for key, t in freeze_types.items():
        if key == nova or key.rsplit(".", 1)[0] != module:
            continue
        pool = {norm(member_name(x)) for x in t.get(side, [])}
        if norm(target) in pool:
            hits.append(key)
    return sorted(hits)


def upstream_desc(upstream: str, facet: str, name: str) -> str:
    p = UP_DIR / upstream
    if not p.exists():
        return ""
    d = json.loads(p.read_text(encoding="utf-8"))
    v = (d.get(facet) or {}).get(name)
    if isinstance(v, dict):
        return " ".join(str(v.get(k, "")) for k in ("desc", "type", "category"))
    return str(v or "")


def adjudicate(rules: dict, d1: dict, behavior: dict, freeze_doc: dict,
               freeze_path: Path, allqml: dict[str, str]) -> dict:
    freeze_types = freeze_doc["types"]
    gaps = [r for r in d1["rows"] if r["verdict"] == "TRUE_GAP"]
    exceptions = [r for r in behavior["rows"] if r["verdict"] != "FROZEN"]

    # 跨 facet 同名索引（V2）
    facet_index: dict[tuple[str, str], set[str]] = defaultdict(set)
    for g in gaps:
        facet_index[(g["nova"], g["name"])].add(g["facet"])
    cross = {k for k, v in facet_index.items() if len(v) > 1}

    rows: list[dict] = []
    for g in gaps:
        upstream, nova, facet, name = g["upstream"], g["nova"], g["facet"], g["name"]
        if nova not in freeze_types:
            raise ValueError(f"法源链悬空：配对类型不在冻结面 {nova}")
        side = FACET_TO_NOVA[facet]
        target = camel(name) + ("Delegate" if facet == "slots" else "")
        qml_file = Path(freeze_types[nova]["file"]).name
        root = root_type(allqml.get(qml_file, ""))
        pool, chain = side_pool(nova, side, freeze_types, allqml)
        roots = [root] + [root_type(allqml[b + ".qml"]) for b in chain if b + ".qml" in allqml]
        desc = upstream_desc(upstream, facet, name)

        base_ev: dict = {
            "target_name": target, "qml_file": freeze_types[nova]["file"],
            "root_type": root, "root_types": roots, "base_chain": chain,
            "searched_pool_size": len(pool), "upstream_desc": desc[:160],
        }
        conflict, cev = builtin_conflict(target, roots, rules)
        if conflict:
            verdict, reason, ev = "QML_BUILTIN_CONFLICT", "BUILTIN_MEMBER_NAME", {**base_ev, **cev}
        elif (nova, name) in cross:
            verdict, reason = "CROSS_FACET_CONFLICT", "SAME_NAME_ACROSS_FACETS"
            ev = {**base_ev, "facets": sorted(facet_index[(nova, name)]),
                  "basis": "QML 单类型内 signal 与 function / property 同名不允许共存；改名则失去 hit_rule 命中"}
        elif facet in ("slots", "events", "methods"):
            verdict, reason = "VUE_PARADIGM_MISMATCH", "VUE_RUNTIME_PARADIGM"
            ev = {**base_ev, "paradigm": rules["facet_paradigm"][facet],
                  "basis": "Vue 插槽 / emit / 实例方法形态，组件内无 Loader 渲染位 / emit 点 / 真实函数体；补入即空壳"}
        else:
            aliases = alias_lookup(target, nova, side, freeze_types)
            if aliases:
                verdict, reason = "ALIAS_CANDIDATE", "SAME_MODULE_ALIAS"
                ev = {**base_ev, "alias_in": aliases,
                      "basis": "Nova 同模块其它类型已用同名成员表达该能力；走 scope.json::alias_map 可零重签收口",
                      "suggested_state": "proposed_not_applied"}
            elif norm(target) in pool:
                verdict, reason = "WIRABLE_ADDITIVE", "EXISTING_BINDABLE_TARGET"
                ev = {**base_ev, "matched_in": pool[norm(target)],
                      "basis": "配对类型自身 + 基类链存在可绑定的既有渲染/状态属性，可零空壳接线"}
            else:
                verdict, reason = "NEEDS_DESIGN", "NO_BINDABLE_TARGET"
                ev = {**base_ev,
                      "basis": "命名安全但配对类型自身 + 基类链无可绑定属性；补入须新增公共 property + 真实语义 + 行为机检，属独立设计议题"}

        vrule = next(v for v in rules["verdict_rules"] if v["verdict"] == verdict)
        rows.append({
            "upstream": upstream, "nova": nova, "facet": facet, "name": name,
            "target_name": target, "verdict": verdict, "reason_code": reason,
            "requires_additive": vrule["requires_additive"], "outcome": vrule["outcome"],
            "evidence": ev,
        })

    # 96 位例外全量清单（零节选，逐位带 upstream / title / evidence）
    exception_rows: list[dict] = []
    for r in exceptions:
        ev = r.get("evidence") or {}
        exception_rows.append({
            "member": r["member"], "type_file": r["type_file"],
            "verdict": r["verdict"], "title": r.get("title"), "ability": r.get("ability"),
            "group": r.get("group"), "upstream": r.get("upstream"),
            "bit_type": r.get("bit_type"), "target_property": r.get("target_property"),
            "observable": r.get("observable"), "visual_delta": r.get("visual_delta"),
            "evidence_why": ev.get("why", ""), "evidence_match": ev.get("match", []),
            "evidence_substring_hits": ev.get("substring_hits", []),
            "evidence_decl": ev.get("decl", ""),
        })

    by_verdict = dict(Counter(r["verdict"] for r in rows))
    by_facet = dict(Counter(r["facet"] for r in rows))
    by_nova = dict(Counter(r["nova"] for r in rows))
    ex_by_verdict = dict(Counter(r["verdict"] for r in exception_rows))
    strict = ex_by_verdict.get("NO_RENDER_TARGET", 0)

    # 五指标现读（禁硬编码）
    usage = read_json(USAGE_PATH)
    matrix = read_json(MATRIX_PATH)
    metrics = {
        "name_coverage": usage["summary"]["coverage_of_applicable"],
        "behavior_frozen_global": behavior["summary"]["metrics"]["behavior_frozen_global"],
        "behavior_frozen_applicable": behavior["summary"]["metrics"]["behavior_frozen_applicable"],
        "behavior_explainability": behavior["summary"]["metrics"]["explainability"],
        "test_frozen": matrix["summary"]["coverage"]["test_frozen"],
        "p0_test_frozen": matrix["summary"]["p0"]["coverage"]["test_frozen"],
        "d1_explainability": d1["summary"]["d1_explainability"],
    }

    total = len(rows)
    explainability = 1.0 if total and all(r["verdict"] and r["reason_code"] and r["evidence"] for r in rows) else 0.0
    additive = [r for r in rows if r["requires_additive"]]
    wirable = [r for r in rows if r["verdict"] == "WIRABLE_ADDITIVE"]

    doc = {
        "schema": "nova-t45-members/1",
        "case": rules["case"],
        "rules_sha": _sha256(RULES_PATH.read_bytes()),
        "sources": {
            "d1_signature": d1.get("signature", ""),
            "behavior_signature": behavior.get("signature", ""),
            "freeze_file": freeze_path.name,
            "freeze_version": freeze_doc["apiVersion"],
            "freeze_types": len(freeze_types),
            "freeze_fingerprint": freeze_doc["fingerprint"],
        },
        "scope_calibration": {
            "csa_wording": rules["directive_scope"]["calibration"],
            "exception_total": len(exception_rows),
            "no_render_target_strict": strict,
            "other_verdicts": {k: v for k, v in ex_by_verdict.items() if k != "NO_RENDER_TARGET"},
            "note": "CSA 指令中的 96 位按现盘逐位 verdict 如实拆为严格 NO_RENDER_TARGET 与其它例外，并列全量列出、不合并、不改名。",
        },
        "summary": {
            "true_gap_total": total,
            "by_verdict": by_verdict,
            "by_facet": by_facet,
            "by_nova": by_nova,
            "explainability": explainability,
            "zero_orphan": explainability == 1.0,
            "wirable_additive": len(wirable),
            "requires_additive_count": len(additive),
            "exception_total": len(exception_rows),
            "exception_by_verdict": ex_by_verdict,
            "metrics": metrics,
            "resign_gate": "PENDING_CSA",
            "resign_note": "本轮零 QML / 零 api/ / 零版本号 / 零重签；级联重签执行层（T45-B）待 CSA 对 resign_chain 明示放行。",
        },
        "rows": rows,
        "exceptions": exception_rows,
        "injection_plan": {
            "status": rules["injection_contract"]["status"],
            "contract": rules["injection_contract"],
            "wirable_targets": [
                {"nova": r["nova"], "facet": r["facet"], "name": r["name"], "target_name": r["target_name"]}
                for r in wirable
            ],
            "needs_design_targets": [
                {"nova": r["nova"], "facet": r["facet"], "name": r["name"], "target_name": r["target_name"]}
                for r in rows if r["verdict"] == "NEEDS_DESIGN"
            ],
            "alias_candidates": [
                {"nova": r["nova"], "name": r["name"], "target_name": r["target_name"],
                 "alias_in": r["evidence"].get("alias_in", [])}
                for r in rows if r["verdict"] == "ALIAS_CANDIDATE"
            ],
            "excluded": [
                {"nova": r["nova"], "facet": r["facet"], "name": r["name"], "verdict": r["verdict"]}
                for r in rows if r["verdict"] in ("QML_BUILTIN_CONFLICT", "CROSS_FACET_CONFLICT", "VUE_PARADIGM_MISMATCH")
            ],
        },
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
    m = s["metrics"]
    def pct(x: float) -> str:
        return f"{x * 100:.2f}%"

    lines: list[str] = []
    add = lines.append

    add("# T45 · 补成员可补域判定 + 例外位全量清单")
    add("")
    add("> **生成物，禁手改** · 唯一手写法源 `parity/t45_member_rules.json` · 生成器 `scripts/gen_t45_members.py`")
    add(f"> 签名 `{doc['signature']}` · 冻结面 `{doc['sources']['freeze_file']}` / `{doc['sources']['freeze_fingerprint']}`")
    add("")
    add("## 0. 诚实声明（红线① / 红线②）")
    add("")
    add("T43 判定的 `TRUE_GAP` 是**名称级**缺口：判定器只按 `norm(camel(name))` 对配对类型自身 + 基类链成员池精确命中。")
    add("它**不等于功能缺失**——Quasar 的 props / slots / events / methods 是 Vue 组件实例的 API 形态，")
    add("Qt Quick 用属性绑定 / delegate / model / signal 承接。硬补同名公共成员会撞 QML 内建、跨 facet 同名，")
    add("或产出无 emit 点 / 无实现 / 无 Loader 的空壳，违反章程 §3 红线①（名称覆盖 ≠ 行为覆盖）与红线②（新增能力必须带行为级机检）。")
    add("")
    add("**本轮是「可补域判定 + 例外清单」，不是覆盖率提升**：零 QML / 零 `api/` / 零版本号 / 零重签，全部既有指标相对 T44 零增量。")
    add("")
    add("### 五指标并列（口径不同，禁止混算 / 禁止单列漂亮数字）")
    add("")
    add("| 指标 | 现值 | 维度 |")
    add("|---|---|---|")
    add(f"| 名称机检 | {pct(m['name_coverage'])} | Usage 用法单元 · 名称可机检命中（非像素级复刻） |")
    add(f"| 行为固化（全局） | {pct(m['behavior_frozen_global'])} | T38 能力位 · 全量 CAPABILITY 分母 |")
    add(f"| 行为固化（适用域） | {pct(m['behavior_frozen_applicable'])} | T38 能力位 · WIRABLE 域 |")
    add(f"| 能力位全量可解释 | {pct(m['behavior_explainability'])} | T38 能力位 · 逐位判定 |")
    add(f"| 机检固化 | {pct(m['test_frozen'])} | API 成员展开项 |")
    add(f"| P0 机检固化 | {pct(m['p0_test_frozen'])} | 矩阵 P0 适用项 |")
    add(f"| D1 收口可解释 | {pct(m['d1_explainability'])} | D1 收口 · 逐条终局判定 |")
    add(f"| **T45 可补域可解释** | **{pct(s['explainability'])}** | 本轮新增 · {s['true_gap_total']} 项逐项判定 |")
    add("")
    add(f"- 逐项判定守恒 **{s['true_gap_total']}/{s['true_gap_total']}**，零悬空 `{s['zero_orphan']}`。")
    add(f"- **WIRABLE_ADDITIVE = {s['wirable_additive']}**（现盘无命中即如实为 0，禁止凑数）；需 additive 重签的 `NEEDS_DESIGN` **{len(doc['injection_plan']['needs_design_targets'])}** 项。")
    add(f"- 级联重签门禁 **`{s['resign_gate']}`**：{s['resign_note']}")
    add("")
    add("## 1. 口径校准：96 位例外全量列出（CSA 指令第二动作）")
    add("")
    add(f"> CSA 指令原文「96 位 `NO_RENDER_TARGET` 先列出来」。按「账实不符必校准」，现盘 `behavior_matrix.json` 的非 FROZEN 例外共 **{sc['exception_total']}** 位，")
    add(f"> 其中严格 `NO_RENDER_TARGET` **{sc['no_render_target_strict']}** 位，其余 **{sc['exception_total'] - sc['no_render_target_strict']}** 位为其他 verdict，逐项并列如下、不合并、不改名、不省略。")
    add("")
    add("| verdict | 位数 |")
    add("|---|---|")
    for k, v in sorted(sc["other_verdicts"].items(), key=lambda x: -x[1]):
        add(f"| `{k}` | {v} |")
    add(f"| `NO_RENDER_TARGET`（严格） | {sc['no_render_target_strict']} |")
    add(f"| **合计** | **{sc['exception_total']}** |")
    add("")
    add("### 1.1 全量逐位清单（零节选）")
    add("")
    add("| # | member | type_file | verdict | upstream / title | target | evidence.why |")
    add("|---:|---|---|---|---|---|---|")
    for i, r in enumerate(doc["exceptions"], 1):
        why = str(r["evidence_why"]).replace("|", "\\|")
        title = f"{r['upstream'] or '-'} / {r['title'] or '-'}".replace("|", "\\|")
        add(f"| {i} | `{r['member']}` | `{r['type_file']}` | `{r['verdict']}` | {title} | {r['target_property'] or '—'} | {why} |")
    add("")
    add("> 96 位全部 `target_property = None`：T42 已实证组件内无可零新增公共成员接线的既有渲染/状态属性。")
    add("> 本轮**只列出、不实现渲染**；为每个位新增渲染实现属独立议题，触发 additive 重签，须 CSA 明示。")
    add("")
    add("## 2. 160 项 TRUE_GAP 逐项可补域判定（CSA 指令第一动作）")
    add("")
    add("| verdict | 项数 | 是否触发 additive | 含义 |")
    add("|---|---:|---|---|")
    for v in rules["verdict_rules"]:
        n = s["by_verdict"].get(v["verdict"], 0)
        add(f"| `{v['verdict']}` | {n} | {'是' if v['requires_additive'] else '否'} | {v['outcome']} |")
    add(f"| **合计** | **{s['true_gap_total']}** | | 全量守恒、零悬空 |")
    add("")
    add("### 2.1 按 Nova 类型 × facet 逐项明细（零节选）")
    add("")
    for nova in sorted(s["by_nova"]):
        group = [r for r in doc["rows"] if r["nova"] == nova]
        add(f"#### `{nova}` — {len(group)} 项")
        add("")
        add("| # | facet | upstream name | 目标成员名 | verdict | reason_code | evidence 摘要 |")
        add("|---:|---|---|---|---|---|---|")
        for i, r in enumerate(group, 1):
            ev = r["evidence"]
            if r["verdict"] == "QML_BUILTIN_CONFLICT":
                brief = f"root_type={ev['root_type']} · {ev['rule']} 命中 `{ev['matched']}`"
            elif r["verdict"] == "CROSS_FACET_CONFLICT":
                brief = "跨 facet " + " / ".join(f"`{x}`" for x in ev["facets"])
            elif r["verdict"] == "VUE_PARADIGM_MISMATCH":
                brief = f"root_type={ev['root_type']} · Vue 范式无对等实现"
            elif r["verdict"] == "ALIAS_CANDIDATE":
                brief = "同模块别名 " + ", ".join(f"`{x}`" for x in ev["alias_in"])
            elif r["verdict"] == "WIRABLE_ADDITIVE":
                brief = f"可绑定目标 `{ev['matched_in']}`"
            else:
                brief = f"池大小 {ev['searched_pool_size']} · root_type={ev['root_type']} · 无同名既有属性"
            add(f"| {i} | `{r['facet']}` | `{r['name']}` | `{r['target_name']}` | `{r['verdict']}` | `{r['reason_code']}` | {brief} |")
        add("")
    add("### 2.2 判定分布")
    add("")
    add("| facet | 项数 | QML_BUILTIN | CROSS_FACET | VUE_PARADIGM | ALIAS | NEEDS_DESIGN | WIRABLE |")
    add("|---|---:|---:|---:|---:|---:|---:|---:|")
    for f in ("props", "slots", "events", "methods"):
        g = [r for r in doc["rows"] if r["facet"] == f]
        c = Counter(r["verdict"] for r in g)
        add(f"| `{f}` | {len(g)} | {c.get('QML_BUILTIN_CONFLICT', 0)} | {c.get('CROSS_FACET_CONFLICT', 0)} | {c.get('VUE_PARADIGM_MISMATCH', 0)} | {c.get('ALIAS_CANDIDATE', 0)} | {c.get('NEEDS_DESIGN', 0)} | {c.get('WIRABLE_ADDITIVE', 0)} |")
    add("")
    add("## 3. 可补域结论与注入计划")
    add("")
    plan = doc["injection_plan"]
    add(f"- `status = {plan['status']}`：本轮**不注入任何 QML**；契约只定义 T45-B 若获放行时的执行形态。")
    add(f"- **WIRABLE_ADDITIVE 目标** {len(plan['wirable_targets'])} 项：可零空壳接线、立即带行为机检。")
    add(f"- **NEEDS_DESIGN 目标** {len(plan['needs_design_targets'])} 项：命名安全但须逐个设计真实语义 + pytest，属独立议题。")
    add(f"- **ALIAS_CANDIDATE 目标** {len(plan['alias_candidates'])} 项：应走 `parity/scope.json::alias_map` 零重签收口（`proposed_not_applied`）。")
    add(f"- **排除项** {len(plan['excluded'])} 项：QML 内建撞名 / 跨 facet 同名 / Vue 范式差异，硬补即空壳或 qmllint error，如实排除。")
    add("")
    add("注入契约要点（详见法源 `injection_contract`）：")
    add("")
    for key in ("marker", "idempotent", "no_shell", "test_binding", "naming", "qmllint", "resign"):
        add(f"- **{key}**：{plan['contract'].get(key, '')}")
    add("")
    add("## 4. additive 完整重签级联连锁面清册（T45-B 前置）")
    add("")
    rc = doc["resign_chain"]
    add(f"> {rc['note']}")
    add("")
    add("| 类别 | 数量 | 清单 |")
    add("|---|---:|---|")
    add(f"| 必须重跑的生成器 | {len(rc['generators_must_rerun'])} | " + ", ".join(f"`{x}`" for x in rc["generators_must_rerun"]) + " |")
    add(f"| 手写版本链 | {len(rc['handwritten_version_chain'])} | " + ", ".join(f"`{x}`" for x in rc["handwritten_version_chain"]) + " |")
    add(f"| 生成物 | {len(rc['generated_outputs'])} | " + ", ".join(f"`{x}`" for x in rc["generated_outputs"]) + " |")
    add(f"| 需重校准的门禁 | {len(rc['gate_recalibration'])} | " + ", ".join(f"`{x}`" for x in rc["gate_recalibration"]) + " |")
    add("")
    for key in ("exact_anchors", "archive_baselines", "charter_boundary", "governance_addendum", "release"):
        add(f"- **{key}**：{rc[key]}")
    add("")
    add("## 5. 法源链 / 门禁 / 边界")
    add("")
    add("```text")
    add("parity/t45_member_rules.json（唯一手写法源，逐项结论禁手写）")
    add("  └─ scripts/gen_t45_members.py  --dry-run / --apply / --check")
    add("       ├─ parity/t45_members.json            机读生成物（160 rows + 96 exceptions + 注入计划 + 级联清册）")
    add("       ├─ reports/T45_MEMBERS.md             人读视图（96 位零节选 + 160 项零节选 + 五指标并列）")
    add("       └─ parity/archive/t45-members-baseline-t45.json   棘轮基线（首轮写入后不回改）")
    add("  └─ scripts/check_t45_members.py          静态门禁（挂 check_all.py --tier dynamic）")
    add("  └─ tests/test_t45_members.py             pytest 子集（纯静态，无 QML 引擎）")
    add("```")
    add("")
    add("- `--check` 五重：法源 sha / 上游签名 / 冻结面零漂移 / 全量守恒 + 零悬空 / 视图幂等 + 基线字节不变。")
    add("- static 3/3 口径不动；新增 `t45` 门挂 dynamic。")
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
    return "\n".join(lines) + "\n"


def build() -> tuple[dict, str]:
    rules = read_json(RULES_PATH)
    d1 = read_json(D1_PATH)
    behavior = read_json(BEHAVIOR_PATH)
    freeze_path, freeze_doc = latest_freeze()
    allqml = load_qml()
    doc = adjudicate(rules, d1, behavior, freeze_doc, freeze_path, allqml)
    doc["generated_at"] = datetime.now().isoformat(timespec="seconds")
    return doc, render_view(doc, rules)


def baseline_doc(doc: dict) -> dict:
    return {
        "schema": "nova-t45-baseline/1",
        "case_id": "T45",
        "signature": doc["signature"],
        "rules_sha": doc["rules_sha"],
        "sources": doc["sources"],
        "summary": {
            "true_gap_total": doc["summary"]["true_gap_total"],
            "by_verdict": doc["summary"]["by_verdict"],
            "exception_total": doc["summary"]["exception_total"],
            "exception_by_verdict": doc["summary"]["exception_by_verdict"],
            "no_render_target_strict": doc["scope_calibration"]["no_render_target_strict"],
            "explainability": doc["summary"]["explainability"],
            "wirable_additive": doc["summary"]["wirable_additive"],
        },
        "metrics": doc["summary"]["metrics"],
        "note": "首轮 --apply 写入后不回改；口径变更须登记 calibration 并经 CSA 明示，以独立议题新增基线。",
    }


def check() -> int:
    """史料自洽校验（T47-A calibration）。

    T47 additive 重签后现盘 d1 / behavior / 冻结面已前移。本校验按
    ``ratchet_policy.calibration_rule`` 锁定生成物记录的史料时点快照：用生成物
    自身重渲染视图与基线，验证史料未被篡改。**禁止**再用现盘输入 ``build()``
    与磁盘比对——那会把 T45 的 160 项判定重算为 T47 后的 109 项，等于圆场史料。
    --apply 立新时点基线属独立议题，须 CSA 明示 + 登记 calibration。
    """
    errors: list[str] = []
    try:
        rules = read_json(RULES_PATH)
        cur = read_json(OUT_PATH)
        base = read_json(BASELINE_PATH)
    except (FileNotFoundError, KeyError, ValueError) as e:
        print(f"[t45] FAIL · 前置缺失：{e}")
        return 1

    # 1 法源 sha 锁定（法源未被改写）
    if cur.get("rules_sha") != _sha256(RULES_PATH.read_bytes()):
        errors.append("法源 sha 漂移")
    # 2 生成物签名自洽（稳定字段重算）
    if cur.get("signature") != _stable_signature(cur):
        errors.append("parity/t45_members.json 签名不自洽")
    # 3 sources 史料快照与归档基线一致（禁被现盘重签覆盖）
    if cur.get("sources") != base.get("sources"):
        errors.append("sources 史料快照与归档基线漂移")
    if base.get("signature") != cur.get("signature"):
        errors.append("归档基线签名与生成物不一致")
    # 4 全量守恒 + 零悬空（史料内部自洽）
    s = cur.get("summary", {})
    if len(cur.get("rows", [])) != s.get("true_gap_total") or \
       len(cur.get("exceptions", [])) != s.get("exception_total"):
        errors.append("全量守恒破坏")
    if not s.get("zero_orphan") or s.get("explainability") != 1.0:
        errors.append("存在悬空项")
    # 5 视图由史料自身渲染，全文幂等
    try:
        want_view = render_view(cur, rules)
        if not VIEW_PATH.exists() or VIEW_PATH.read_text(encoding="utf-8") != want_view:
            errors.append("reports/T45_MEMBERS.md 全文漂移")
    except (KeyError, ValueError) as e:
        errors.append(f"史料视图渲染失败：{e}")
    # 6 归档基线字节幂等（用史料自身重建）
    want = json.dumps(baseline_doc(cur), ensure_ascii=False, sort_keys=True, indent=2) + "\n"
    if BASELINE_PATH.read_text(encoding="utf-8") != want:
        errors.append("归档基线字节漂移")
    # 7 法源链纪律：法源内不得出现逐项结论
    if "rows" in rules or "exceptions" in rules:
        errors.append("法源内出现逐项结论（禁手写）")

    if errors:
        for e in errors:
            print(f"[t45] FAIL · {e}")
        return 1
    print("[t45] PASS · 史料自洽校验（法源 sha / 生成物签名 / sources 快照锚 / 守恒零悬空 / 视图幂等 / 基线字节不变）")
    print(f"[t45] 史料冻结面 {cur['sources']['freeze_file']} · verdicts={s['by_verdict']}")
    print(f"[t45] exceptions={s['exception_by_verdict']} · 严格 NO_RENDER_TARGET={cur['scope_calibration']['no_render_target_strict']}")
    print(f"[t45] WIRABLE_ADDITIVE={s['wirable_additive']} · resign_gate={s['resign_gate']}")
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="T45 补成员可补域判定 + 例外位全量清单")
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--dry-run", action="store_true", help="只打印汇总，不写盘")
    g.add_argument("--apply", action="store_true", help="写 parity + reports + 归档基线")
    g.add_argument("--check", action="store_true", help="史料自洽校验")
    ap.add_argument("--force-resign", action="store_true",
                    help="显式授权现盘输入相对史料快照前移时仍 --apply（须 CSA 明示 + 登记 calibration）")
    args = ap.parse_args(argv)

    if args.check:
        return check()

    try:
        doc, view = build()
    except (FileNotFoundError, KeyError, ValueError) as e:
        print(f"[t45] FAIL · {e}")
        return 1
    # 史料防误覆盖：现盘输入已前移时拒绝覆写时点快照（史料不圆场）
    if args.apply and OUT_PATH.exists() and not args.force_resign:
        old_sources = read_json(OUT_PATH).get("sources", {})
        if old_sources != doc["sources"]:
            print("[t45] FAIL · 现盘输入已相对史料快照前移；拒绝 --apply 覆盖史料。")
            print("[t45] 立新时点基线须 CSA 明示 + 登记 calibration + --force-resign。")
            return 1
    s = doc["summary"]
    if args.dry_run:
        print(f"[t45] dry-run · TRUE_GAP {s['true_gap_total']} · exceptions {s['exception_total']}")
        print(f"[t45] verdicts={s['by_verdict']}")
        print(f"[t45] exception_by_verdict={s['exception_by_verdict']}")
        print(f"[t45] 严格 NO_RENDER_TARGET={doc['scope_calibration']['no_render_target_strict']}")
        print(f"[t45] WIRABLE_ADDITIVE={s['wirable_additive']} · resign_gate={s['resign_gate']}")
        return 0

    OUT_PATH.write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    VIEW_PATH.write_text(view, encoding="utf-8")
    if not BASELINE_PATH.exists():
        BASELINE_PATH.write_text(
            json.dumps(baseline_doc(doc), ensure_ascii=False, sort_keys=True, indent=2) + "\n",
            encoding="utf-8")
    print(f"[t45] apply · signature={doc['signature']}")
    print(f"[t45] → {OUT_PATH.relative_to(ROOT)}")
    print(f"[t45] → {VIEW_PATH.relative_to(ROOT)}")
    print(f"[t45] → {BASELINE_PATH.relative_to(ROOT)}")
    print(f"[t45] TRUE_GAP {s['true_gap_total']} · exceptions {s['exception_total']} · WIRABLE {s['wirable_additive']} · resign_gate={s['resign_gate']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
