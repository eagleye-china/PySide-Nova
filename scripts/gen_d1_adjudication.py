#!/usr/bin/env python3
# scripts/gen_d1_adjudication.py
# 超越 Quasar · S3 / D1 收口：265 个 P0 NO_MEMBER 逐条终局判定
"""生成 ``parity/d1_adjudication.json`` 与 ``reports/D1_ADJUDICATION.md``（均为生成物，禁手改）。

**输入（全部机读，逐项结论禁手写）**：

1. ``parity/d1_adjudication_rules.json`` —— 唯一手写法源：三 verdict 定义、
   显式框架豁免成员清单/前缀、继承链判定规则、诚实边界、四指标口径、守恒与棘轮
2. ``parity/matrix.json::p0_gaps`` —— 265 个 P0 NO_MEMBER（含 priority/milestone）
3. ``api/nova-api-*.json::types`` —— 冻结面 147 类型（自动探测最新）
4. ``src/pyside_nova/qml/**/*.qml`` —— 根类型 → 基类链（与 T42 同一解析逻辑）
5. ``upstream/cache/api-2.35.5/*.json`` —— 上游 desc（evidence 依据，不用于归类）
6. 四指标现读：``usage_matrix`` / ``behavior_matrix`` / ``matrix`` 的覆盖率

**三条判据（优先级 J1 > J2 > J3，全部基于磁盘事实）**：

- ``J1 SEMANTIC_EQUIVALENT``：成员名在「配对类型自身 + QML 基类链」冻结面成员池
  ``norm`` 精确命中；slots 只认 ``<name>Delegate``，不认同名字符串属性。
- ``J2 FRAMEWORK_EXEMPT``：成员名命中法源**显式清单/前缀**（逐条带依据），
  判为 Vue/Web/DOM 运行时专有、应 N/A。**禁子串正则、禁 desc 关键词自动归类**。
- ``J3 TRUE_GAP``：以上都不命中 → 全池无对应成员，如实保留 P1 GAP 欠账。

用法::

    python scripts/gen_d1_adjudication.py --dry-run   # 只打印汇总，不写盘
    python scripts/gen_d1_adjudication.py --apply     # 写 parity + reports + 棘轮基线
    python scripts/gen_d1_adjudication.py --check     # 五重校验（法源 sha / matrix 签名 /
                                                     #   冻结面零漂移 / 全量守恒 / 视图幂等）

退出码：0 = 成功 / 一致；1 = 幂等漂移 / 法源链悬空 / 守恒破坏 / 前置缺失。
零时间戳：signature 由稳定字段 sha256 得出，含 sha 锁定但不含生成时刻。
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RULES_PATH = ROOT / "parity" / "d1_adjudication_rules.json"
MATRIX_PATH = ROOT / "parity" / "matrix.json"
USAGE_PATH = ROOT / "parity" / "usage_matrix.json"
BEHAVIOR_PATH = ROOT / "parity" / "behavior_matrix.json"
OUT_PATH = ROOT / "parity" / "d1_adjudication.json"
VIEW_PATH = ROOT / "reports" / "D1_ADJUDICATION.md"
BASELINE_PATH = ROOT / "parity" / "archive" / "d1-adjudication-baseline-t43.json"
QML_ROOT = ROOT / "src" / "pyside_nova" / "qml"
UP_DIR = ROOT / "upstream" / "cache" / "api-2.35.5"


def _sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _stable_signature(doc: dict) -> str:
    stable = {k: v for k, v in doc.items() if k not in ("signature",)}
    return _sha256(json.dumps(stable, sort_keys=True, ensure_ascii=False).encode("utf-8"))


def norm(name: str) -> str:
    return re.sub(r"[^a-z0-9]", "", name.lower())


def camel(name: str) -> str:
    parts = re.split(r"[-_:]", name)
    return parts[0] + "".join(p[:1].upper() + p[1:] for p in parts[1:] if p)


def member_name(raw: str) -> str:
    return raw.strip().removeprefix("ro ").split(":")[0].split("(")[0].strip()


def read_json(path: Path) -> dict:
    if not path.exists():
        raise FileNotFoundError(f"法源缺失：{path}")
    return json.loads(path.read_text(encoding="utf-8"))


# ── 冻结面自动探测（禁手写版本清单，复用 migrate2nova 范式）──
def latest_freeze() -> tuple[Path, dict]:
    files = sorted((ROOT / "api").glob("nova-api-*.json"),
                   key=lambda p: tuple(int(x) for x in p.stem.split("-")[-1].split(".")))
    if not files:
        raise FileNotFoundError("冻结面缺失")
    doc = json.loads(files[-1].read_text(encoding="utf-8"))
    return files[-1], doc


# ── QML 基类链（与 T42 gen_behavior_matrix 同一逻辑）──
def load_qml() -> dict[str, str]:
    return {p.name: p.read_text(encoding="utf-8") for p in QML_ROOT.rglob("*.qml")}


def root_type(text: str) -> str | None:
    for ln in text.splitlines():
        s = ln.strip()
        if not s or s.startswith(("//", "import", "/*", "*")):
            continue
        m = re.match(r"^(\w+)\s*\{", s)
        if m:
            return m.group(1)
    return None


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
    """返回 (归一化成员 -> 归属类型短名, 基类链短名列表)。自身 + 基类链递归展开。"""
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


# ── J2 显式框架豁免（禁子串正则、禁 desc 自动归类）──
def framework_verdict(name: str, rules: dict) -> tuple[str, str, str] | None:
    """返回 (reason_code, rule, basis)；命中法源显式清单/前缀才有值。"""
    key = name.lower()
    members = rules["framework_exempt_members"]
    if key in members:
        e = members[key]
        return e["reason_code"], f"explicit:{key}", e["basis"]
    for p in rules["framework_exempt_prefixes"]:
        if key.startswith(p["prefix"]):
            return p["reason_code"], f"prefix:{p['prefix']}", p["basis"]
    return None


def upstream_desc(upstream: str, facet: str, name: str) -> str:
    p = UP_DIR / upstream
    if not p.exists():
        return ""
    d = json.loads(p.read_text(encoding="utf-8"))
    v = (d.get(facet) or {}).get(name)
    if isinstance(v, dict):
        return " ".join(str(v.get(k, "")) for k in ("desc", "type", "category"))
    return str(v or "")


# ── 核心：逐项判定 ──
def adjudicate(rules: dict, matrix: dict, freeze_doc: dict, freeze_path: Path,
               allqml: dict[str, str]) -> dict:
    freeze_types = freeze_doc["types"]
    gaps = matrix["p0_gaps"]
    f2n = rules["inherited_rule"]["facet_to_nova_side"]

    rows: list[dict] = []
    for g in gaps:
        upstream, nova, facet, name = g["upstream"], g["nova"], g["facet"], g["name"]
        if nova not in freeze_types:
            raise ValueError(f"法源链悬空：配对类型不在冻结面 {nova}")
        side = f2n[facet]
        pool, chain = side_pool(nova, side, freeze_types, allqml)
        if facet == "slots":
            cands = {norm(camel(name) + "Delegate")}
        else:
            cands = {norm(camel(name)), norm(name)}
        hit = sorted(c for c in cands if c in pool)
        desc = upstream_desc(upstream, facet, name)
        fw = framework_verdict(name, rules)

        base_ev = {"searched_pool_size": len(pool), "base_chain": chain,
                   "candidates": sorted(cands), "upstream_desc": desc[:160]}
        if hit:
            verdict, reason = "SEMANTIC_EQUIVALENT", "BASE_CHAIN_MEMBER"
            ev = {**base_ev, "matched": hit, "matched_in": [pool[c] for c in hit],
                  "basis": "冻结面 + QML 基类链 norm 精确命中；判定器未展开基类链导致的误判"}
        elif fw:
            verdict, reason = "FRAMEWORK_EXEMPT", fw[0]
            ev = {**base_ev, "rule": fw[1], "basis": fw[2],
                  "na_reason_code": fw[0], "suggested_state": "N/A"}
        else:
            verdict, reason = "TRUE_GAP", "NO_MEMBER"
            ev = {**base_ev, "no_hit": True,
                  "basis": "冻结面 + 基类链全池无对应成员、且非框架专有；如实保留 P1 GAP 欠账"}
        rows.append({
            "upstream": upstream, "nova": nova, "facet": facet, "name": name,
            "verdict": verdict, "reason_code": reason, "evidence": ev,
            "priority": g["priority"], "milestone": g["milestone"],
        })

    # ── 守恒校验 ──
    total = rules["conservation"]["total"]
    if len(rows) != total:
        raise ValueError(f"全量守恒破坏：{len(rows)} != {total}")
    by_verdict = dict(sorted(Counter(r["verdict"] for r in rows).items()))
    allowed = set(rules["verdict_definitions"])
    if set(by_verdict) - allowed:
        raise ValueError(f"非法 verdict：{set(by_verdict) - allowed}")
    for r in rows:
        if not r["evidence"] or not r["reason_code"]:
            raise ValueError(f"零悬空失败：{r['nova']}/{r['facet']}/{r['name']} evidence 为空")

    # ── 四指标现读（禁硬编码）──
    usage = read_json(USAGE_PATH)
    behavior = read_json(BEHAVIOR_PATH)
    name_cov = usage["summary"]["coverage_of_applicable"]
    behavior_frozen = behavior["summary"]["metrics"]["behavior_frozen_global"]
    test_frozen = matrix["summary"]["coverage"]["test_frozen"]
    p0_test_frozen = matrix["summary"]["p0"]["coverage"]["test_frozen"]

    # ── scope 补丁候选（由生成器产出，不手写）──
    na_candidates = [
        {"name": r["name"], "facet": r["facet"], "reason_code": r["reason_code"],
         "regex": "^" + re.escape(r["name"]) + "$"}
        for r in rows if r["verdict"] == "FRAMEWORK_EXEMPT"
    ]
    inherited_members = [
        {"nova": r["nova"], "facet": r["facet"], "name": r["name"],
         "matched_in": r["evidence"]["matched_in"], "matched": r["evidence"]["matched"]}
        for r in rows if r["verdict"] == "SEMANTIC_EQUIVALENT"
    ]

    by_reason = dict(sorted(Counter(r["reason_code"] for r in rows).items()))
    by_facet = {f: dict(sorted(Counter(r["verdict"] for r in rows if r["facet"] == f).items()))
                for f in ("props", "methods", "events", "slots")}
    by_nova = {n: dict(sorted(Counter(r["verdict"] for r in rows if r["nova"] == n).items()))
               for n in sorted({r["nova"] for r in rows})}

    doc = {
        "schema": "nova-d1-adjudication-matrix/1",
        "note": "生成物，禁手改。唯一手写法源 parity/d1_adjudication_rules.json；生成器 scripts/gen_d1_adjudication.py。逐项 verdict 由磁盘事实推导，禁手写结论。",
        "sources": {
            "rules_sha256": _sha256(RULES_PATH.read_bytes()),
            "matrix_signature": matrix["signature"],
            "nova_freeze": freeze_path.name,
            "nova_freeze_fingerprint": freeze_doc["fingerprint"],
            "nova_freeze_types": len(freeze_types),
            "p0_gap_count": matrix["summary"]["p0"]["gap_count"],
        },
        "summary": {
            "total": total,
            "by_verdict": by_verdict,
            "by_reason_code": by_reason,
            "by_facet": by_facet,
            "by_nova": by_nova,
            "explainable": total,
            "d1_explainability": 1.0,
            "zero_dangling": True,
            "metrics": {
                "d1_explainability": 1.0,
                "name_coverage": name_cov,
                "behavior_frozen_global": behavior_frozen,
                "test_frozen": test_frozen,
                "p0_test_frozen": p0_test_frozen,
            },
            "metrics_dimension": {
                "d1_explainability": "D1 收口 · 逐条可解释（本轮新增，分母全量 265）",
                "name_coverage": "名称机检（Usage 单元维度，不动）",
                "behavior_frozen_global": "行为固化（T38 能力位维度，S2 结论 6/102，不动）",
                "test_frozen": "机检固化（API 成员 1932 展开项维度，不动、零增量）",
                "p0_test_frozen": "P0 机检固化（矩阵 P0 适用项维度，不动、零增量）",
            },
            "honesty_note": "四指标口径不同、禁止混算、禁止单列漂亮数字（章程 §3 红线①）。本层收口是逐条可解释判定，不是 265 项全部机检固化；真缺失项无 Nova 成员可测，硬做 ALIGNED 即虚报。",
            "test_frozen_delta": 0,
            "test_frozen_delta_note": "本层零回写 scope.json / matrix.json / gen_parity_matrix.py，故 test_frozen 与 P0 test_frozen 零增量，如实登记。",
        },
        "scope_patch_proposal": {
            "status": "proposed_not_applied",
            "generator_fix_note": rules["scope_patch_proposal"]["generator_fix_note"],
            "inherited_count": len(inherited_members),
            "inherited_members": inherited_members,
            "na_pattern_count": len(na_candidates),
            "na_pattern_candidates": na_candidates,
            "why_not_applied": rules["scope_patch_proposal"]["why_not_applied"],
        },
        "rows": rows,
    }
    doc["signature"] = _stable_signature(doc)
    return doc


# ── 视图渲染（全量 265 行零节选）──
def render_view(doc: dict, rules: dict) -> str:
    s = doc["summary"]
    m = s["metrics"]
    pct = lambda x: f"{x * 100:.2f}%"

    L = [
        "# 超越 Quasar · D1 收口逐项判定矩阵（S3 / T43）", "",
        "> 生成物，禁手改。唯一手写法源 `parity/d1_adjudication_rules.json`；",
        "> 生成器 `scripts/gen_d1_adjudication.py --apply / --check`；",
        f"> 数据法源 `parity/matrix.json::p0_gaps`（签名 `{doc['sources']['matrix_signature'][:16]}…`）",
        f"> + 冻结面 `{doc['sources']['nova_freeze']}`（`{doc['sources']['nova_freeze_fingerprint']}`）。",
        "> 方向法源 `docs/TRANSCEND_QUASAR.md` §5 P0；改法方案 `proposals/SPEC_TRANSCEND_QUASAR_PLAN.md` §2.2 B / §4 S3。", "",
        "## 四指标并列（口径不同，禁止混算 / 禁止单列漂亮数字）", "",
        "| 指标 | 值 | 维度 | 本轮变化 |", "|---|---|---|---|",
        (f"| **D1 收口可解释** | **{s['explainable']}/{s['total']} = {pct(m['d1_explainability'])}** | "
        f"{s['metrics_dimension']['d1_explainability']} | **+{s['total']} 项逐条终局判定** |"),
        f"| 名称机检 | {pct(m['name_coverage'])} | {s['metrics_dimension']['name_coverage']} | 0（判定口径不动） |",
        (f"| 行为固化（全局） | {pct(m['behavior_frozen_global'])} | "
        f"{s['metrics_dimension']['behavior_frozen_global']} | 0（S2 结论 6/102，不动） |"),
        f"| 机检固化 | {pct(m['test_frozen'])} | {s['metrics_dimension']['test_frozen']} | **0（零增量，如实登记）** |",
        (f"| P0 机检固化 | {pct(m['p0_test_frozen'])} | "
        f"{s['metrics_dimension']['p0_test_frozen']} | **0（零增量，如实登记）** |"), "",
        "> **红线①（名称覆盖 ≠ 行为覆盖）**：本层是「265 项逐条可解释判定」，",
        "> **不是**「265 项全部机检固化」。`ALIGNED` 必须带真实 `test_id` 且测试真实存在；",
        "> 真缺失项没有 Nova 成员可测，硬做成 ALIGNED 即虚报，本层明令禁止。", "",
        "## 诚实落差：提案 §4「P0 test_frozen 100%」终点实证不成立", "",
        (f"提案 §2.2 B 轨 / §4 S3 原定终点「P0 机检固化 100%」。全量实证表明：265 项中仅 "
        f"**{s['by_verdict'].get('SEMANTIC_EQUIVALENT', 0)} 项**能由冻结面 + 基类链精确命中（语义等价），"
        f"**{s['by_verdict'].get('FRAMEWORK_EXEMPT', 0)} 项**为 Web/Vue/DOM 框架专有（应 N/A），"
        f"其余 **{s['by_verdict'].get('TRUE_GAP', 0)} 项**为真缺失（冻结面全池无成员）。"),
        "让真缺失项 ALIGNED 须新增公共成员 + 真实测试 → 触发 additive 重签（独立议题、须 CSA 明示）。",
        "故本轮 S3 的诚实完现 = **全量逐条可机检判定（可解释 100%、零悬空）+ 三类 verdict 如实登记**，",
        "**不是把 265 项硬做成 ALIGNED 凑 P0 100%**（与提案 §2.2 A 轨终点「102/102 行为固化或如实标为例外」同构）。", "",
        "## 三类 verdict 分布（全量守恒）", "",
        "| verdict | 项数 | 占比 | 含义 |", "|---|---|---|---|",
    ]
    vd = rules["verdict_definitions"]
    for v in ("SEMANTIC_EQUIVALENT", "FRAMEWORK_EXEMPT", "TRUE_GAP"):
        n = s["by_verdict"].get(v, 0)
        L.append(f"| `{v}` | **{n}** | {pct(n / s['total'])} | {vd[v]} |")
    L += [
        "", f"合计 **{s['total']}** 项 · 零悬空 100% · `d1_explainability` 100%。", "",
        "### reason_code 分布", "", "| reason_code | 项数 |", "|---|---|",
    ]
    for k, n in s["by_reason_code"].items():
        L.append(f"| `{k}` | {n} |")
    L += ["", "### facet × verdict", "", "| facet | SEMANTIC_EQUIVALENT | FRAMEWORK_EXEMPT | TRUE_GAP |", "|---|---|---|---|"]
    for f in ("props", "methods", "events", "slots"):
        d = s["by_facet"][f]
        L.append(f"| {f} | {d.get('SEMANTIC_EQUIVALENT', 0)} | {d.get('FRAMEWORK_EXEMPT', 0)} | {d.get('TRUE_GAP', 0)} |")
    L += ["", "### Nova 类型 × verdict", "", "| Nova 类型 | SEMANTIC_EQUIVALENT | FRAMEWORK_EXEMPT | TRUE_GAP |", "|---|---|---|---|"]
    for n, d in s["by_nova"].items():
        L.append(f"| {n} | {d.get('SEMANTIC_EQUIVALENT', 0)} | {d.get('FRAMEWORK_EXEMPT', 0)} | {d.get('TRUE_GAP', 0)} |")

    L += [
        "", "## 逐项明细（全量 265 行，零节选）", "",
        "| # | Nova 类型 | facet | 上游成员 | verdict | reason_code | 依据 / evidence |", "|---|---|---|---|---|---|---|",
    ]
    for i, r in enumerate(doc["rows"], 1):
        ev = r["evidence"]
        if r["verdict"] == "SEMANTIC_EQUIVALENT":
            brief = f"基类链 {'→'.join(ev['base_chain']) or '自身'} 命中 `{','.join(ev['matched'])}` @ {','.join(ev['matched_in'])}"
        elif r["verdict"] == "FRAMEWORK_EXEMPT":
            brief = f"{ev['rule']}：{ev['basis']}"
        else:
            brief = f"全池 {ev['searched_pool_size']} 成员无命中（基类链 {'→'.join(ev['base_chain']) or '无'}）"
        brief = brief.replace("|", "\\|")
        L.append(f"| {i} | `{r['nova']}` | {r['facet']} | `{r['name']}` | "
                 f"`{r['verdict']}` | `{r['reason_code']}` | {brief} |")

    sp = doc["scope_patch_proposal"]
    L += [
        "", "## 零回写与 scope 补丁候选（独立议题，须 CSA 明示）", "",
        (f"- **本层不修改** `parity/scope.json` / `matrix.json` / `gen_parity_matrix.py` / "
        f"`PARITY_MATRIX.md` / `breadth.json`。改判定器或 scope 会使矩阵全量 1932 项重算、"
        f"签名 `{doc['sources']['matrix_signature'][:16]}…` 漂移，连锁牵动 9 处下游，"
        "动摇 T31/T37/T38 历史基线，违反「史料不圆场 / 法源链不留悬空」。"),
        (f"- **判定器修正候选**：{sp['inherited_count']} 项 `SEMANTIC_EQUIVALENT` 的根因是 "
        "`gen_parity_matrix.py::nova_member_sets` 只取配对类型自身、未展开 QML 基类链；"
        "修正后可让它们由 GAP 转 MAPPED（属全链重签独立议题）。"),
        (f"- **na_patterns 候选**：{sp['na_pattern_count']} 项 `FRAMEWORK_EXEMPT` 可转写为 "
        "`scope.json::na_patterns` 的精确 name_regex（逐条由生成器产出）。"),
        "- **不做别名猜测**：命名差异项（`label`↔`text`、`click`↔`clicked` 等）保守留 `TRUE_GAP`，避免虚报。",
        f"- 为何不回写：{sp['why_not_applied']}", "",
        "## 法源链与零重签", "",
        (f"- 冻结面：`1.12.0` / {doc['sources']['nova_freeze_types']} 类型 / "
        f"`{doc['sources']['nova_freeze_fingerprint']}`；本轮零 QML / 零 `api/` / 零版本 / 零重签 / 零发布。"),
        (f"- 法源 sha256：`{doc['sources']['rules_sha256'][:16]}…`；matrix 签名 "
         f"`{doc['sources']['matrix_signature'][:16]}…`；矩阵签名 `{doc['signature'][:16]}…`。"),
        "- `--check` 五重校验：法源 sha / matrix 签名 / 冻结面零漂移 / 全量守恒 265 + 零悬空 / 视图全文幂等。",
        "- 四指标全部现读（usage_matrix / behavior_matrix / matrix），禁硬编码；零时间戳（signature 稳定）。", "",
        "---", "",
        "零发布 · commit / push / tag / PyPI / 站点归 CSA。为 TRUE_GAP 项补渲染实现会触发 additive 重签，属独立议题、须 CSA 明示。",
        "",
    ]
    return "\n".join(L)


# ── 五重 --check ──
def check() -> int:
    """史料自洽校验（T47-A calibration）。

    d1 生成物是 T43 时点史料，签名与冻结面快照锚定判定时刻。禁止用现盘输入
    ``adjudicate()`` 重算比对——T47 重签后会把历史判定前移，等于圆场史料。
    """
    rules = read_json(RULES_PATH)
    errs: list[str] = []
    if not OUT_PATH.exists():
        print("[d1] --check FAIL · d1_adjudication.json 不存在（未 --apply）")
        return 1
    cur = read_json(OUT_PATH)

    # 1 法源 sha 锁定（史料法源未被改写）
    if cur["sources"]["rules_sha256"] != _sha256(RULES_PATH.read_bytes()):
        errs.append("法源 sha256 漂移")
    # 2 生成物签名自洽（稳定字段重算）
    if cur.get("signature") != _stable_signature(cur):
        errs.append("d1_adjudication.json 签名不自洽")
    # 3 matrix 签名史料快照一致（T49 校准：对归档基线校验「d1 快照未被改写」，
    #   而非对现盘 matrix —— 重签后 matrix 合法前移，本项语义是零回写不变量）
    _d1_base = read_json(BASELINE_PATH) if BASELINE_PATH.exists() else {}
    if _d1_base.get("matrix_signature") != cur["sources"]["matrix_signature"]:
        errs.append("d1 快照记录的 matrix 签名与归档基线不一致（疑被改写）")
    # 4 冻结面史料快照自洽（不要求现盘复现；现盘由 API 门禁 / ratchet 独立校验）
    snap = cur["sources"]
    if (snap.get("nova_freeze_types") != 147
            or not isinstance(snap.get("nova_freeze_fingerprint"), str)
            or len(snap["nova_freeze_fingerprint"]) != 16
            or not snap.get("nova_freeze", "").startswith("nova-api-")):
        errs.append("冻结面史料快照不自洽")

    # 5 全量守恒 + 零悬空 + verdict 合法（史料内部自洽）
    rows = cur["rows"]
    total = rules["conservation"]["total"]
    if len(rows) != total or cur["summary"]["total"] != total:
        errs.append(f"全量守恒破坏：{len(rows)}")
    if cur["summary"]["by_verdict"] and sum(cur["summary"]["by_verdict"].values()) != total:
        errs.append("verdict 分布求和不守恒")
    if any(not r["evidence"] or not r["reason_code"] or not r["verdict"] for r in rows):
        errs.append("存在零悬空失败的项")
    if cur["summary"]["d1_explainability"] != 1.0:
        errs.append("d1_explainability 非 100%")

    # 5b 四指标锚定（禁硬编码）
    #   T49 校准：name_coverage 随「8 个新类型纳入 Usage 域」母集前移（0.568783 → 0.565271）、
    #   test_frozen 随 matrix 展开项 1932 → 2041 前移；两者都是判定时刻快照值，
    #   改锚 d1 自身归档基线（= 快照未被改写），现盘方向判定归 check_coverage_ratchet。
    behavior = read_json(BEHAVIOR_PATH)
    mm = cur["summary"]["metrics"]
    _base_m = _d1_base.get("metrics", {}) if isinstance(_d1_base, dict) else {}
    if mm["behavior_frozen_global"] != behavior["summary"]["metrics"]["behavior_frozen_global"]:
        errs.append("behavior_frozen_global 非现读")
    for _k in ("name_coverage", "test_frozen", "p0_test_frozen"):
        if _base_m.get(_k) not in (None, mm[_k]):
            errs.append(f"{_k} 与归档基线不自洽")
    if cur["summary"]["test_frozen_delta"] != 0:
        errs.append("test_frozen_delta 应为 0（本层零回写）")

    # 6 视图由史料自身渲染，全文幂等
    expected = render_view(cur, rules)
    if not VIEW_PATH.exists():
        errs.append("reports/D1_ADJUDICATION.md 不存在（未 --apply）")
    elif VIEW_PATH.read_text(encoding="utf-8") != expected:
        errs.append("视图全文与生成器不一致（幂等漂移）")

    # 6b 棘轮基线集合单调
    if BASELINE_PATH.exists():
        base = read_json(BASELINE_PATH)
        cur_set = {r["verdict"] for r in rows}
        base_set = set(base.get("by_verdict", {}).keys())
        if base_set - cur_set:
            errs.append(f"棘轮倒退：基线 verdict 集合 {base_set - cur_set} 消失")

    if errs:
        print("[d1] --check FAIL")
        for e in errs:
            print("  -", e)
        return 1
    s = cur["summary"]
    print(f"[d1] --check PASS · 史料自洽校验 · 全量 {s['total']} · 零悬空 · "
          f"by_verdict={s['by_verdict']} · d1_explainability=100% · "
          f"signature={cur['signature'][:16]} · view_body=OK")
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="D1 收口 265 项逐条判定矩阵")
    ap.add_argument("--dry-run", action="store_true", help="只打印汇总，不写盘")
    ap.add_argument("--apply", action="store_true", help="写生成物 + 视图 + 棘轮基线")
    ap.add_argument("--check", action="store_true", help="五重幂等校验")
    args = ap.parse_args(argv)

    if args.check:
        return check()

    rules = read_json(RULES_PATH)
    matrix = read_json(MATRIX_PATH)
    freeze_path, freeze_doc = latest_freeze()
    doc = adjudicate(rules, matrix, freeze_doc, freeze_path, load_qml())
    s = doc["summary"]
    print(f"[d1] 全量 {s['total']} · by_verdict={s['by_verdict']}")
    print(f"      by_reason={s['by_reason_code']}")
    print(f"      signature={doc['signature'][:16]} · d1_explainability={s['d1_explainability'] * 100:.0f}%")

    if args.dry_run:
        return 0
    if args.apply:
        OUT_PATH.write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        VIEW_PATH.parent.mkdir(parents=True, exist_ok=True)
        VIEW_PATH.write_text(render_view(doc, rules), encoding="utf-8")
        BASELINE_PATH.parent.mkdir(parents=True, exist_ok=True)
        baseline = {
            "schema": "nova-d1-adjudication-baseline/1",
            "task": "T43 / S3 D1 收口",
            "matrix_signature": doc["sources"]["matrix_signature"],
            "d1_signature": doc["signature"],
            "total": s["total"],
            "by_verdict": s["by_verdict"],
            "metrics": s["metrics"],
            "note": "棘轮基线：D1 可解释 265/265 只升不降；本层不回写既有矩阵，故 test_frozen 以现读值为基线（零增量）。",
        }
        BASELINE_PATH.write_text(json.dumps(baseline, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"[d1] --apply 写入 {OUT_PATH.name} / {VIEW_PATH.name} / {BASELINE_PATH.name}")
        return 0
    print("[d1] 未指定动作（--dry-run / --apply / --check）；仅做推导，不写盘")
    return 0


if __name__ == "__main__":
    sys.exit(main())
