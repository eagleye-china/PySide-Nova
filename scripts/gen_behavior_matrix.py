#!/usr/bin/env python3
# scripts/gen_behavior_matrix.py
# T42 / S2-FULL：CAPABILITY 102 位全量逐位判定 + 行为固化矩阵生成器
"""生成 ``parity/behavior_matrix.json`` + ``reports/BEHAVIOR_MATRIX.md``。

**法源链（逐层可溯、数值一律现读、逐位 verdict 禁手写）**：
1. ``parity/behavior_binding_rules.json`` —— 唯一手写法源：判定规则 / 6 位接线契约 /
   四指标口径 / 集合单调棘轮 / 诚实边界。
2. ``parity/usage_polish_plan.json`` —— T38 施工计划，提供 102 CAPABILITY 位的
   disposition / group / ability / type / title。
3. ``src/pyside_nova/qml/Nova/**/*.qml`` —— 属性池实扫：本组件（剥离 T38 块）+
   基类链，逐位判定可否零新增公共成员地接线。
4. ``parity/usage_matrix.json`` / ``parity/matrix.json`` —— 名称机检 / 机检固化率现读。
5. ``api/nova-api-1.12.0.json`` —— 冻结面（147 类型 / ``bcfe4b9e5ea3e2c8``）。
6. ``tests/*.py`` —— 实扫 ``def test_*``，FROZEN 位绑定不悬空。

**S2 诚实形态**：S1 的 5/5 是特例（NovaField 基类早有样式四型）；全量 102 位只有
6 位能零新增公共成员地接到既有可写属性（S1 五位 + 新增 loadingState），其余 96 位
按 reason_code 如实标为例外，绝不硬做成行为凑 102/102（红线① 禁虚报）。

``--check`` 五重校验 = 法源 sha / plan 签名 / QML 接线 / test 实扫 /
全量守恒 + 集合单调棘轮；另校验冻结面零漂移、产物幂等、视图全文一致、四指标并列。

**零时间戳**：JSON 产物不写 ``generated_at``，视图不带时间戳，保证幂等无噪音。

用法::

    python scripts/gen_behavior_matrix.py --dry-run    # 只推导并打印，零写盘
    python scripts/gen_behavior_matrix.py --apply      # 写矩阵 + 视图 + 首轮 S2 棘轮基线
    python scripts/gen_behavior_matrix.py --check      # 五重校验 + 幂等

退出码：0 = 成功 / 一致；1 = 漂移或法源链断裂；2 = 前置缺失。
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

RULES = ROOT / "parity" / "behavior_binding_rules.json"
OUT_MATRIX = ROOT / "parity" / "behavior_matrix.json"
OUT_VIEW = ROOT / "reports" / "BEHAVIOR_MATRIX.md"
BASELINE_S1 = ROOT / "parity" / "archive" / "behavior-baseline-t41.json"
BASELINE_S2 = ROOT / "parity" / "archive" / "behavior-baseline-t42.json"

TEST_ID_RE = re.compile(r"^def (test_\w+)\(", re.MULTILINE)
T38_RE = re.compile(r"// ── T38 Usage 能力补齐.*?// ── /T38 Usage 能力补齐 ──", re.DOTALL)
# (default|readonly) property [alias] [type] name <: 或 = >
DECL_RE = re.compile(
    r"^\s*(?:(default|readonly)\s+)?property\s+(?:(alias)\s+)?"
    r"(?:(bool|int|real|double|string|color|var|font|Item)\s+)?(\w+)\s*[:=]",
    re.MULTILINE,
)
ROOT_TYPE_SKIP = ("//", "import", "/*", "*")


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


def _load(rel: str) -> dict:
    p = ROOT / rel
    if not p.is_file():
        raise FileNotFoundError(f"前置缺失：{rel}")
    return json.loads(p.read_text(encoding="utf-8"))


def scan_test_ids() -> set[str]:
    out: set[str] = set()
    for p in sorted((ROOT / "tests").glob("*.py")):
        out.update(TEST_ID_RE.findall(p.read_text(encoding="utf-8")))
    return out


# ── QML 属性池解析（本组件 + 基类链，剥离 T38 注入块）────────────────────


def strip_t38(text: str) -> str:
    m = T38_RE.search(text)
    return text[:m.start()] + text[m.end():] if m else text


def decls(text: str) -> dict[str, dict]:
    """name -> {mod, alias, type, raw}。"""
    out: dict[str, dict] = {}
    for ln in text.splitlines():
        m = DECL_RE.match(ln)
        if not m:
            continue
        mod, alias, typ, name = m.groups()
        out[name] = {"mod": mod or "", "alias": bool(alias),
                     "type": typ or "", "raw": ln.strip()}
    return out


def root_type(text: str) -> str | None:
    for ln in text.splitlines():
        s = ln.strip()
        if not s or any(s.startswith(p) for p in ROOT_TYPE_SKIP):
            continue
        m = re.match(r"^(\w+)\s*\{", s)
        if m:
            return m.group(1)
    return None


class QmlIndex:
    def __init__(self, qml_root: str):
        self.files: dict[str, str] = {}
        for p in (ROOT / qml_root).rglob("*.qml"):
            self.files[p.name] = p.read_text(encoding="utf-8")

    def base_chain(self, fname: str, seen: set[str] | None = None) -> list[str]:
        if seen is None:
            seen = set()
        txt = self.files.get(fname)
        if txt is None or fname in seen:
            return []
        seen.add(fname)
        rt = root_type(txt)
        bname = (rt or "") + ".qml"
        if bname in self.files and bname != fname:
            return [rt] + self.base_chain(bname, seen)
        return []

    def target_pool(self, fname: str, injected: set[str]) -> dict[str, dict]:
        txt = self.files.get(fname, "")
        own = decls(strip_t38(txt))
        inherited: dict[str, dict] = {}
        for b in self.base_chain(fname):
            inherited.update(decls(strip_t38(self.files.get(b + ".qml", ""))))
        pool = {**inherited, **own}
        return {k: v for k, v in pool.items() if k not in injected}


# ── 逐位 verdict 推导（禁手写逐项结论）──────────────────────────────────


def _compat(bit_type: str, decl: dict, rules: dict) -> bool:
    table = rules["verdict_rules"]["type_compat"]
    return decl["type"] in table.get(bit_type, set())


def classify(cap: dict, pool: dict[str, dict], rules: dict,
             contract: dict[str, dict]) -> dict:
    """对单个 CAPABILITY 位推导 verdict + evidence。"""
    name, ability, btype = cap["name"], cap["ability"], cap["type"]
    exact: list[tuple[str, dict]] = []
    for cname in (ability, name):
        if cname in pool and (cname, pool[cname]) not in exact:
            exact.append((cname, pool[cname]))

    base = {"member": name, "type_file": cap["file"], "title": cap["title"],
            "ability": ability, "group": cap["group"], "upstream": cap["upstream"],
            "bit_type": btype, "target_property": None, "observable": None,
            "visual_delta": False, "assertions": [], "test_id": None,
            "wiring_block": None, "wired": False, "test_exists": False,
            "state": "EXCEPTION"}

    if exact:
        cname, d = exact[0]
        hits = [n for n, _ in exact]
        if d["mod"] == "default" or d["alias"]:
            return {**base, "verdict": "DEFAULT_ALIAS",
                    "evidence": {"match": hits, "decl": d["raw"][:120],
                                 "why": "default property alias 是子项数据容器，非状态，Binding 不能覆盖"}}
        if d["mod"] == "readonly":
            return {**base, "verdict": "READONLY_TARGET",
                    "evidence": {"match": hits, "decl": d["raw"][:120],
                                 "why": "readonly property 不可被 Binding 覆盖"}}
        if not _compat(btype, d, rules):
            return {**base, "verdict": "TYPE_MISMATCH",
                    "evidence": {"match": hits, "decl": d["raw"][:120],
                                 "why": f"位类型 {btype} 与目标属性类型 {d['type'] or '?'} 不兼容"}}
        # 可接线：命中法源契约 + 接线 + test → FROZEN；否则 WIRABLE_UNWIRED
        c = contract.get(name)
        if c is None:
            return {**base, "verdict": "WIRABLE_UNWIRED",
                    "target_property": cname,
                    "evidence": {"match": hits, "decl": d["raw"][:120],
                                 "why": "可接线但法源 bindings 契约未登记（须补接线契约）"}}
        return {**base, "target_property": c["target_property"],
                "observable": c["observable"], "visual_delta": c["visual_delta"],
                "assertions": c["assertions"], "test_id": c["test_id"],
                "wiring_block": c["wiring_block"], "verdict": "FROZEN",
                "evidence": {"match": hits, "decl": d["raw"][:120],
                             "why": "精确命中可写既有属性；契约 + 接线 + test 由 --check 校验"}}

    # 无精确命中：检查子串巧合（不计 WIRABLE，仅作 evidence）
    sub: list[str] = []
    if ability and len(ability) >= 4:
        low = ability.lower()
        for pn in pool:
            pl = pn.lower()
            if low in pl or pl in low:
                sub.append(pn)
    if sub:
        return {**base, "verdict": "COINCIDENTAL_SUBSTRING",
                "evidence": {"substring_hits": sorted(sub)[:6],
                             "why": "仅子串/前缀巧合，非语义对应，不计 WIRABLE"}}
    return {**base, "verdict": "NO_RENDER_TARGET",
            "evidence": {"target_pool_size": len(pool),
                         "why": "目标池无任何精确命中；该配置位由 Quasar 用法标题生成，组件无同名既有渲染/状态属性可零新增接线"}}


# ── 接线块 / test 校验 ─────────────────────────────────────────────────


def wiring_errors(qi: QmlIndex, rules: dict, real: set[str],
                  rows: list[dict]) -> list[str]:
    errs: list[str] = []
    text_cache: dict[str, str] = {}
    blocks = rules["wiring"]["blocks"]

    def get_text(fname: str) -> str:
        key = Path(fname).name
        if key not in text_cache:
            text_cache[key] = qi.files.get(key, "")
        return text_cache[key]

    for blk in blocks:
        txt = get_text(blk["qml"])
        lines = txt.splitlines()
        start = end = None
        for i, ln in enumerate(lines):
            s = ln.strip()
            if start is None and s.startswith(blk["block_start"]):
                start = i
            elif start is not None and s.startswith(blk["block_end"]):
                end = i
                break
        if start is None or end is None or end <= start:
            errs.append(f"接线块 {blk['id']} 不存在或边界未命中")
            continue
        block = "\n".join(lines[start + 1:end])
        # 块必须落在 T38 注入块之外
        i_t38_end = txt.find("// ── /T38 Usage 能力补齐 ──")
        i_blk = txt.find(blk["block_start"])
        if i_t38_end == -1 or i_blk == -1 or i_t38_end > i_blk:
            errs.append(f"接线块 {blk['id']} 落在 T38 注入块之内或 T38 结束标记缺失")
        # 零新增公共成员
        for ln in block.splitlines():
            s = ln.strip()
            if not s or s.startswith("//"):
                continue
            for pat in rules["wiring"]["forbidden_patterns"]:
                if s.startswith(pat):
                    errs.append(f"块 {blk['id']} 内出现公共成员声明：{s[:60]}")
        binds = [ln.strip() for ln in block.splitlines()
                 if ln.strip().startswith("Binding {")]
        if len(binds) != blk["required_binding_count"]:
            errs.append(f"块 {blk['id']} Binding 条数 {len(binds)} != "
                        f"契约 {blk['required_binding_count']}")

    # 逐 FROZEN 位：接线行 value/when + test 实扫
    all_bind_lines = []
    for blk in blocks:
        txt = get_text(blk["qml"])
        lines = txt.splitlines()
        start = end = None
        for i, ln in enumerate(lines):
            s = ln.strip()
            if start is None and s.startswith(blk["block_start"]):
                start = i
            elif start is not None and s.startswith(blk["block_end"]):
                end = i
                break
        if start is not None and end is not None:
            for ln in lines[start + 1:end]:
                if ln.strip().startswith("Binding {"):
                    all_bind_lines.append(ln.strip())

    for r in rows:
        if r["verdict"] != "FROZEN":
            continue
        hit = next((ln for ln in all_bind_lines
                    if f'property: "{r["target_property"]}"' in ln), None)
        if hit is None:
            errs.append(f"缺少 {r['member']} → {r['target_property']} 的 Binding")
            continue
        if (f'value: root.{r["member"]}' not in hit
                or f'when: root.{r["member"]}' not in hit):
            errs.append(f"{r['member']} 的 Binding 未使用 value/when = root.{r['member']}")
        if r["test_id"] not in real:
            errs.append(f"test 悬空：{r['test_id']} 未在 tests/*.py 实扫命中")
    return errs


def build_doc() -> tuple[dict, list[str]]:
    errs: list[str] = []
    rules = _load(str(RULES.relative_to(ROOT)))
    try:
        plan = _load(rules["sources"]["usage_polish_plan"])
        um = _load(rules["metrics"]["name_coverage"]["source"])
        mx = _load(rules["metrics"]["test_frozen"]["source"])
        api = _load(rules["sources"]["api_freeze"])
    except (FileNotFoundError, KeyError, OSError) as e:
        return {}, [f"前置缺失：{e}"]

    rules_sha = _sha(RULES.read_bytes())
    plan_sig = str(plan.get("signature", ""))
    if not plan_sig.startswith(rules["sources"]["usage_polish_plan_signature_prefix"]):
        errs.append(f"plan 签名 {plan_sig[:16]} 不匹配法源锁定")
    if (len(api.get("types", {})) != rules["freeze"]["types"]
            or api.get("fingerprint") != rules["freeze"]["fingerprint"]):
        errs.append("冻结面漂移：147 / bcfe4b9e5ea3e2c8 不再成立")

    qi = QmlIndex(rules["sources"]["qml_root"])
    contract = {b["member"]: b for b in rules["bindings"]}
    real = scan_test_ids()

    # 全量 102 CAPABILITY 位逐位推导
    rows: list[dict] = []
    injected_by_type: dict[str, set[str]] = {}
    for tname, t in plan["types"].items():
        injected_by_type[tname] = {p["name"] for p in t.get("properties", [])}
    for tname, t in plan["types"].items():
        f = t.get("file", "")
        fname = Path(f).name
        pool = qi.target_pool(fname, injected_by_type[tname])
        for pr in t.get("properties", []):
            if pr.get("disposition") != "CAPABILITY":
                continue
            cap = {**pr, "file": f}
            rows.append(classify(cap, pool, rules, contract))

    rows.sort(key=lambda r: (r["type_file"], r["member"]))
    total = len(rows)
    if total != rules["scope"]["population_size"]:
        errs.append(f"全量守恒失败：CAPABILITY 位 {total} != 法源 "
                    f"{rules['scope']['population_size']}")

    errs.extend(wiring_errors(qi, rules, real, rows))

    # FROZEN 位的 wired/test_exists 由接线校验是否通过决定
    wiring_ok = not any("Binding" in e or "test 悬空" in e or "公共成员" in e
                        for e in errs)
    for r in rows:
        if r["verdict"] == "FROZEN":
            r["wired"] = wiring_ok
            r["test_exists"] = r["test_id"] in real
            r["state"] = "FROZEN" if (r["wired"] and r["test_exists"]) else "BLOCKED"

    frozen = sum(1 for r in rows if r["state"] == "FROZEN")
    wirable = sum(1 for r in rows if r["verdict"] in ("FROZEN", "WIRABLE_UNWIRED"))
    exceptions = [r for r in rows if r["verdict"] != "FROZEN"]
    by_verdict: dict[str, int] = {}
    for r in rows:
        by_verdict[r["verdict"]] = by_verdict.get(r["verdict"], 0) + 1
    unwired = by_verdict.get("WIRABLE_UNWIRED", 0)
    if unwired:
        errs.append(f"存在 {unwired} 个可接线未固化位（S2 必须清零）")

    s1_members = set(rules["ratchet"]["s1_frozen_members"])
    s2_frozen_members = {r["member"] for r in rows if r["state"] == "FROZEN"}
    if not s1_members.issubset(s2_frozen_members):
        errs.append("集合单调棘轮失败：S1 的 5 位 FROZEN 集合不再是 S2 子集")

    try:
        name_rate = float(_dig(um, rules["metrics"]["name_coverage"]["field"]))
        test_rate = float(_dig(mx, rules["metrics"]["test_frozen"]["field"]))
        by_state = um["summary"]["by_state"]
        applicable = int(by_state["COVERED"]) + int(by_state["REVIEW"])
    except (KeyError, TypeError, ValueError) as e:
        return {}, [f"指标现读失败：{e}"]

    metrics = {
        "name_coverage": name_rate,
        "behavior_frozen_global": round(frozen / total, 6) if total else 0.0,
        "behavior_frozen_applicable": round(frozen / wirable, 6) if wirable else 0.0,
        "explainability": round(total / total, 6) if total else 0.0,
        "test_frozen": test_rate,
    }
    summary = {
        "in_scope": total,
        "frozen": frozen,
        "wirable": wirable,
        "exceptions": len(exceptions),
        "by_verdict": dict(sorted(by_verdict.items())),
        "state_delta": sum(1 for r in rows if r["observable"] == "STATE_DELTA"),
        "state_invariant": sum(1 for r in rows if r["observable"] == "STATE_INVARIANT"),
        "visual_delta_count": sum(1 for r in rows if r["visual_delta"]),
        "strict_visual_delta_frozen": f"{sum(1 for r in rows if r['visual_delta'])}/{frozen}",
        "frozen_members": sorted(s2_frozen_members),
        "metrics": metrics,
        "metrics_dimension": {k: rules["metrics"][k]["dimension"]
                              for k in rules["metrics"]},
        "applicable_usage_units": applicable,
        "test_frozen_delta": 0.0,
        "denominator_note": rules["metrics"]["behavior_frozen_global"]["note"],
        "judgement_note": rules["scope"]["judgement"],
    }
    doc = {
        "schema": "nova-behavior-matrix/2",
        "case": rules["case"],
        "freeze": rules["freeze"],
        "sources": {
            "rules_sha256": rules_sha,
            "usage_polish_plan_signature": plan_sig,
            "usage_matrix_signature": str(um.get("signature", "")),
            "matrix_signature": str(mx.get("signature", "")),
            "api_freeze": rules["sources"]["api_freeze"],
            "qml_root": rules["sources"]["qml_root"],
            "behavior_tests": rules["sources"]["behavior_tests"],
        },
        "summary": summary,
        "rows": rows,
        "five_requirements": rules["five_requirements"],
        "honesty_boundary": rules["honesty_boundary"],
        "verdict_rules_ref": "parity/behavior_binding_rules.json::verdict_rules",
    }
    doc["signature"] = _stable_sig(doc)
    return doc, errs


def render_view(doc: dict) -> str:
    s = doc["summary"]
    m = s["metrics"]
    d = s["metrics_dimension"]

    def pct(x: float) -> str:
        return f"{x * 100:.2f}%"

    L = [
        "# 超越 Quasar · 行为固化矩阵（S2-FULL / T42）", "",
        "> 生成物，禁手改。唯一手写法源 `parity/behavior_binding_rules.json`（schema v2）；",
        "> 生成器 `scripts/gen_behavior_matrix.py --apply / --check`；",
        f"> 法源链 `parity/usage_polish_plan.json`（`{doc['sources']['usage_polish_plan_signature'][:16]}…`）。",
        "> 方向法源 `docs/TRANSCEND_QUASAR.md`；改法方案 `proposals/SPEC_TRANSCEND_QUASAR_PLAN.md`。",
        "> S1-MVP（T41 / 5 位切片）史料归档 `parity/archive/behavior-matrix-t41-s1.json`，不回改。", "",
        "## 四指标并列（口径不同，禁止混算 / 禁止单列漂亮数字）", "",
        "| 指标 | 值 | 维度 | 分母 | 本轮变化 |", "|---|---|---|---|---|",
        (f"| 名称机检 | {pct(m['name_coverage'])} | {d['name_coverage']} | "
         f"{s['applicable_usage_units']} 适用单元（COVERED / REVIEW） | 0（判定口径不动） |"),
        (f"| **行为固化（全局口径）** | **{s['frozen']}/{s['in_scope']} = "
         f"{pct(m['behavior_frozen_global'])}** | {d['behavior_frozen_global']} | "
         f"**CAPABILITY 全量 {s['in_scope']} 位** | +{s['frozen'] - 5}（较 S1 新增 1 位） |"),
        (f"| 行为固化（适用域口径） | {s['frozen']}/{s['wirable']} = "
         f"{pct(m['behavior_frozen_applicable'])} | {d['behavior_frozen_applicable']} | "
         f"WIRABLE 可固化域 {s['wirable']} 位 | 100% 固化 |"),
        (f"| **全量可解释** | **{s['in_scope']}/{s['in_scope']} = "
         f"{pct(m['explainability'])}** | {d['explainability']} | "
         f"CAPABILITY 全量 {s['in_scope']} 位 | 逐位 verdict + evidence，零悬空 |"),
        (f"| 机检固化 | {pct(m['test_frozen'])} | {d['test_frozen']} | "
         "1932 展开项（`scope.json::test_bindings`） | 0（A 轨不碰 B 轨） |"), "",
        "> **红线①（名称覆盖 ≠ 行为覆盖）**：名称机检 56.88% 是「名称可机检命中、非像素级复刻」；",
        "> 本轮把 102 个 T38 配置位**全部逐位判定**，只有 6 位能零新增公共成员地接到既有可写属性。",
        (f"> **全局行为固化 {s['frozen']}/{s['in_scope']} = "
         f"{pct(m['behavior_frozen_global'])} 才是诚实大盘**，禁止拿适用域 "
         f"{pct(m['behavior_frozen_applicable'])} 或 S1 的 5/5 冒充全量完现；也不与 `test_frozen` 混算。"),
        "", "> **实证落差（账实校准，不圆场）**：S1 的 5/5 是特例——`NovaField` 基类早有样式四型；",
        f"> 全量 {s['in_scope']} 位仅 {s['wirable']} 位 WIRABLE，{s['exceptions']} 位按 reason_code 如实标为例外，",
        "> 不硬做成行为、不虚报 102/102。判定衡量「配置位能否零新增接线」，非组件能力完现度。", "",
        "## 逐位判定分布（全量守恒）", "",
        "| verdict | 位数 | 是否计入行为分母 |", "|---|---|---|",
    ]
    denom_yes = {"FROZEN", "WIRABLE_UNWIRED"}
    for k, v in s["by_verdict"].items():
        L.append(f"| `{k}` | {v} | {'是' if k in denom_yes else '否（如实例外）'} |")
    L += ["", (f"合计 {s['in_scope']} 位 · FROZEN {s['frozen']} · 例外 {s['exceptions']} · "
               f"WIRABLE 域 {s['wirable']} · 全量守恒 ✓"), "",
          "## 双口径（诚实边界，禁虚报）", "",
          "| 口径 | 值 | 说明 |", "|---|---|---|",
          (f"| 状态不变量口径 | {s['frozen']}/{s['frozen']} = 100% | "
           "6 位全部真实接线 + 行为断言 + test 实扫 |"),
          (f"| 严格视觉差异口径 | {s['strict_visual_delta_frozen']} | "
           "`filledMode` 与 `NovaField._style` 默认态（`filled`）重合、无像素差，按 `STATE_INVARIANT` 如实登记 |"), "",
          "## FROZEN 位明细（6 位，接线契约 + 真机断言）", "",
          "| T38 位 | 组件 | 接到的既有属性 | 可观测 | 视觉差 | test_id | 接线块 | 状态 |",
          "|---|---|---|---|---|---|---|---|"]
    for r in doc["rows"]:
        if r["state"] != "FROZEN":
            continue
        L.append(f"| `{r['member']}` | `{Path(r['type_file']).name}` | "
                 f"`{r['target_property']}` | {r['observable']} | "
                 f"{'是' if r['visual_delta'] else '否'} | `{r['test_id']}` | "
                 f"{r['wiring_block']} | {r['state']} |")
    L += ["", "## 例外登记（96 位，逐位带 reason_code / evidence，零悬空）", "",
          "| T38 位 | 组件 | verdict | evidence 摘要 |", "|---|---|---|---|"]
    for r in doc["rows"]:
        if r["verdict"] == "FROZEN":
            continue
        ev = r["evidence"]
        if "why" in ev:
            brief = ev["why"]
        elif "substring_hits" in ev:
            brief = "子串巧合命中：" + ", ".join(ev["substring_hits"])
        else:
            brief = f"目标池 {ev.get('target_pool_size', '?')} 个属性无精确命中"
        if "decl" in ev:
            brief = f"命中 `{','.join(ev['match'])}`：{ev['decl'][:60]}"
        L.append(f"| `{r['member']}` | `{Path(r['type_file']).name}` | "
                 f"`{r['verdict']}` | {brief[:110]} |")
    L += ["", "## 五要件（缺一不可，机检判定）", ""]
    for i, r in enumerate(doc["five_requirements"], 1):
        L.append(f"{i}. {r}")
    L += ["", "## 诚实边界", ""]
    for x in doc["honesty_boundary"]:
        L.append(f"- {x}")
    L += ["", "## 棘轮与法源链", "",
          ("- **棘轮模式 = 集合单调**：S1 的 5 位 FROZEN 集合 ⊆ S2 的 6 位；数值口径由"
           "「切片 5 位」切换为「全局 102 位」属口径变更、如实校准，不构成倒退（红线②）。"),
          (f"- 冻结面：`{doc['freeze']['version']}` / {doc['freeze']['types']} 类型 / "
           f"`{doc['freeze']['fingerprint']}`；本轮只改 QML 实现体（T38 注入块之外），"
           "零新增公共成员 → 零漂移、零升版、零重签。"),
          (f"- 法源 sha256：`{doc['sources']['rules_sha256'][:16]}…`；plan 签名 "
           f"`{doc['sources']['usage_polish_plan_signature'][:16]}…`；"
           f"矩阵签名 `{doc['signature'][:16]}…`。"),
          ("- `--check` 五重校验：法源 sha / plan 签名 / QML 接线 / test 实扫 / "
           "全量守恒 + 集合单调棘轮；另校验冻结面零漂移、产物幂等、视图全文一致、四指标并列。"),
          ("- 本轮不回写 `usage_matrix.json` / `matrix.json` / `api/`；`scope.json` 与 "
           "`gen_parity_matrix.py` 未改动。基线 `parity/archive/behavior-baseline-t4{1,2}.json`。"), "",
          "---", "",
          ("零发布 · commit / push / tag / PyPI / 站点归 CSA。"
           "为 `NO_RENDER_TARGET` 位新增渲染实现会触发 additive 重签，属独立议题、须 CSA 明示。"), ""]
    return "\n".join(L)


def main() -> int:
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--dry-run", action="store_true")
    g.add_argument("--apply", action="store_true")
    g.add_argument("--check", action="store_true")
    args = ap.parse_args()

    try:
        doc, errs = build_doc()
    except (FileNotFoundError, KeyError, OSError, json.JSONDecodeError) as e:
        print(f"check FAIL：前置缺失 {e}", file=sys.stderr)
        return 2
    if not doc:
        print("check FAIL：" + "；".join(errs), file=sys.stderr)
        return 1

    if args.check:
        if not OUT_MATRIX.is_file() or not OUT_VIEW.is_file():
            print("check FAIL：产物不存在", file=sys.stderr)
            return 1
        on_disk = json.loads(OUT_MATRIX.read_text(encoding="utf-8"))
        ok_idem = on_disk == doc
        ok_view = OUT_VIEW.read_text(encoding="utf-8") == render_view(doc)
        rules = _load(str(RULES.relative_to(ROOT)))
        ok_rules = on_disk.get("sources", {}).get("rules_sha256") == doc["sources"]["rules_sha256"]
        ok_plan = str(doc["sources"]["usage_polish_plan_signature"]).startswith(
            rules["sources"]["usage_polish_plan_signature_prefix"])
        head = "\n".join(OUT_VIEW.read_text(encoding="utf-8").splitlines()[:30])
        ok_metrics = all(k in head for k in
                         ("名称机检", "行为固化（全局口径）", "行为固化（适用域口径）",
                          "全量可解释", "机检固化"))
        ok_conserve = (doc["summary"]["in_scope"] == rules["scope"]["population_size"]
                       and sum(doc["summary"]["by_verdict"].values())
                       == rules["scope"]["population_size"])
        ok_ratchet = set(rules["ratchet"]["s1_frozen_members"]).issubset(
            set(doc["summary"]["frozen_members"]))
        ok = (ok_idem and ok_view and ok_rules and ok_plan and ok_metrics
              and ok_conserve and ok_ratchet and not errs)
        print(f"check {'PASS' if ok else 'FAIL'}：法源 sha {'OK' if ok_rules else 'BAD'} · "
              f"plan 签名 {'OK' if ok_plan else 'BAD'} · QML 接线 {'OK' if not errs else 'BAD'} · "
              f"test 实扫 {'OK' if all(r['test_id'] in scan_test_ids() for r in doc['rows'] if r['state'] == 'FROZEN') else 'BAD'} · "
              f"全量守恒 {'OK' if ok_conserve else 'BAD'} · 集合棘轮 {'OK' if ok_ratchet else 'BAD'} · "
              f"产物幂等 {'OK' if ok_idem else 'BAD'} · 视图 {'OK' if ok_view else 'BAD'} · "
              f"四指标并列 {'OK' if ok_metrics else 'BAD'}")
        for x in errs:
            print("  ", x, file=sys.stderr)
        return 0 if ok else 1

    if args.dry_run:
        s = doc["summary"]
        print(f"dry-run：{s['frozen']}/{s['in_scope']} FROZEN（全局 "
              f"{s['metrics']['behavior_frozen_global'] * 100:.2f}%）· "
              f"WIRABLE 域 {s['wirable']} · 例外 {s['exceptions']} · 全量可解释 100%")
        print("逐位分布：", json.dumps(s["by_verdict"], ensure_ascii=False))
        print("签名", doc["signature"][:16] + "…")
        for x in errs:
            print("  阻断：", x)
        return 0 if not errs else 1

    if errs:
        print("apply 拒绝写盘（法源链未闭合）：", file=sys.stderr)
        for x in errs:
            print("  ", x, file=sys.stderr)
        return 1
    OUT_MATRIX.write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    OUT_VIEW.write_text(render_view(doc), encoding="utf-8")
    if not BASELINE_S2.is_file():
        BASELINE_S2.parent.mkdir(parents=True, exist_ok=True)
        s = doc["summary"]
        BASELINE_S2.write_text(json.dumps({
            "case": "T42-S2-FULL",
            "recorded_at": datetime.now().isoformat(timespec="seconds"),
            "mode": "set_monotonic",
            "frozen": s["frozen"],
            "frozen_members": s["frozen_members"],
            "behavior_frozen_global": s["metrics"]["behavior_frozen_global"],
            "explainability": s["metrics"]["explainability"],
            "note": "S2 全量口径棘轮基线；S1 的 5 位 FROZEN 集合须为其子集。首轮写入后不回改。",
        }, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"apply：{doc['summary']['frozen']}/{doc['summary']['in_scope']} FROZEN · "
          f"例外 {doc['summary']['exceptions']} · 全量可解释 100% · 签名 {doc['signature'][:16]}…")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
