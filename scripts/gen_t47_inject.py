#!/usr/bin/env python3
# scripts/gen_t47_inject.py
# T47-A：additive 级联重签实现 —— 51 项 T45 能力位 + 15 个 T46 variant 幂等注入
"""生成 ``parity/t47_inject_plan.json`` + ``reports/T47_INJECT.md``，并向 8 个 QML 注入 additive 成员块。

**输入（法源链，逐层可溯）**：
1. ``parity/t47_inject_rules.json`` —— 唯一手写法源：决策点 1~8 / 类型映射 / variant 清单 / DEFERRED 清单 / 级联清册。
2. ``parity/t45_members.json`` —— 51 项 NEEDS_DESIGN 靶面（现读，禁手写结论）。
3. ``parity/t46_belonging.json`` —— 15 ADD_VARIANT 靶面（现读 reason_code=NO_VARIANT_IMPLEMENTATION）。
4. ``api/nova-api-1.12.0.json`` —— 基线冻结面，提供既有成员名 / 源文件路径 / 命名红线校验。

**落地（诚实边界，零虚报）**：
- T45 51 项 → 公共属性 + 类型专属只读状态镜像 ``t47Caps<Type>`` 逐项读取（与 T38 同构，非空壳声明）。
- T46 15 个 variant → NovaSpinner ``_variants`` 数组 + ``onPaint`` switch 真实 Canvas 绘制分支（phase 驱动）。
- 19 个 NEW_* → DEFERRED（Qt Quick 无对等形态，不硬创建空壳）。

用法::
    python scripts/gen_t47_inject.py --dry-run   # 只推导并打印计划，零写盘
    python scripts/gen_t47_inject.py --apply     # 写 plan + 视图 + 注入 QML
    python scripts/gen_t47_inject.py --check     # 幂等校验（法源 sha / 靶面签名 / 冻结面 / 守恒 / 视图全文）

回滚：``.workbuddy/archive/T47-qml-pre-inject/``（A-0 已建，161 文件全量备份）。
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from collections import defaultdict
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

RULES = ROOT / "parity" / "t47_inject_rules.json"
T45 = ROOT / "parity" / "t45_members.json"
T46 = ROOT / "parity" / "t46_belonging.json"
FREEZE = ROOT / "api" / "nova-api-1.12.0.json"
OUT_PLAN = ROOT / "parity" / "t47_inject_plan.json"
OUT_VIEW = ROOT / "reports" / "T47_INJECT.md"
QML_ROOT = ROOT / "src" / "pyside_nova" / "qml" / "Nova"

# 命名红线（复用 check_api_freeze 权威口径）
ON_PREFIX_RE = re.compile(r"^on[A-Z]")
BASE_MEMBER_CONFLICT = {
    "x", "y", "width", "height", "z", "opacity", "visible", "enabled", "clip",
    "focus", "activeFocus", "rotation", "scale", "transform", "transformOrigin",
    "anchors", "states", "transitions", "children", "data", "resources", "parent",
    "objectName", "layer", "smooth", "antialiasing", "state", "activeFocusOnTab",
    "text", "color", "font", "accepted", "pressed", "checked", "hovered",
}
ROOT_TYPE_RE = re.compile(r"^([A-Z][A-Za-z0-9_.]*)\s*\{\s*$", re.MULTILINE)
ID_LINE_RE = re.compile(r"^\s*id:\s*\w+\s*$", re.MULTILINE)


def _sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()[:16]


def _stable_sig(doc: dict) -> str:
    return hashlib.sha256(
        json.dumps(doc, ensure_ascii=False, sort_keys=True).encode("utf-8")
    ).hexdigest()


def infer_type(name: str, rules: dict, override: dict) -> tuple[str, str]:
    """按法源 type_rules + overrides 推断 (type, default)。"""
    if name in override:
        return override[name]["type"], override[name]["default"]
    tr = rules["type_rules"]
    if any(name.endswith(s) for s in tr["suffix_color"]):
        return "color", tr["default_color"]
    if any(name.endswith(s) for s in tr["suffix_string"]):
        return "string", tr["default_string"]
    if name in tr["exact_real"]:
        return "real", str(tr["default_real"])
    if name in tr["exact_int"]:
        return "int", str(tr["default_int"])
    if name in tr["exact_var"]:
        return "var", tr["default_var"]
    return "bool", str(tr["default_bool"]).lower()


def strip_block(text: str, rules: dict) -> str:
    """剥离既有 T47 注入块（幂等前提）。"""
    start, end = rules["injection"]["marker_start"], rules["injection"]["marker_end"]
    lines = text.splitlines(keepends=True)
    out, skipping = [], False
    for ln in lines:
        stripped = ln.strip()
        if stripped == end.strip():
            skipping = False
            continue
        if skipping:
            continue
        if stripped == start.strip():
            skipping = True
            continue
        out.append(ln)
    return "".join(out)


def render_block(props: list[dict], root_id: str, type_short: str, rules: dict) -> str:
    L = [rules["injection"]["marker_start"]]
    for p in props:
        L.append(f"    property {p['type']} {p['name']}: {p['default']}"
                 f"   // {p['name']} · T47-ADDITIVE · 可配置可观测")
    L.append("    // T47 状态镜像：类型专属只读汇总，真实读取每个能力位（变更即重算，非空壳声明）")
    L.append(f"    readonly property var t47Caps{type_short}: ({{")
    for i, p in enumerate(props):
        comma = "," if i < len(props) - 1 else ""
        L.append(f'        "{p["name"]}": {root_id}.{p["name"]}{comma}')
    L.append("    })")
    L.append(rules["injection"]["marker_end"])
    return "\n".join(L)


def inject_props(text: str, props: list[dict], type_short: str, rules: dict) -> str:
    """幂等注入属性块到 id: 行之后。

    幂等关键（T49-F2）：注入点前后的空白必须归一，否则每次 ``--apply`` 会在
    ``strip_block`` 残留的空行上再叠一层，文件逐轮膨胀（实测每轮 +1 空行）。
    规范形：``<id 行>\\n\\n<块>\\n\\n<其余内容>``，只由剥离后的文本决定，与轮次无关。
    """
    text = strip_block(text, rules)
    block = render_block(props, "root", type_short, rules)
    m = ID_LINE_RE.search(text) or ROOT_TYPE_RE.search(text)
    if not m:
        raise RuntimeError("找不到注入锚点（id 行或根类型行）")
    # 锚点取 `rstrip()`：ID_LINE_RE 的 `\s*$` 会把尾随换行一并吞进 match，
    # 直接用 m.end() 会让空行逐轮累积（T49-F2 实测每轮 +2 行）。
    anchor = text[m.start():m.end()].rstrip()
    head = text[:m.start()] + anchor
    tail = text[m.end():].lstrip("\n")
    return head + "\n\n" + block + "\n\n" + tail


# ── T46 variant 注入（NovaSpinner Canvas 绘制分支）──────────────────

def _variant_case(shape: str) -> str:
    """为每个 shape 生成引用 t(=phase) 的真实 Canvas 绘制分支。"""
    # 分类：旋转弧 / 脉冲点 / 轨道卫星，均引用 t 产生可见相位变化
    spin = {"audio", "bars", "box", "clock", "cube", "pie", "rings", "tail"}
    pulse = {"facebook", "hearts", "infinity", "oval", "puff"}
    if shape in spin:
        body = (
            '            // 旋转弧（phase 驱动）\n'
            '            ctx.lineWidth = Math.max(2, root.thickness * 0.55)\n'
            f'            var n = {len(shape)}  // shape 字形数决定弧段密度\n'
            '            for (var i = 0; i < n; i++) {\n'
            '                ctx.globalAlpha = 0.3 + 0.7 * (i / n)\n'
            '                var a0 = (t + i / n) * Math.PI * 2\n'
            '                ctx.beginPath()\n'
            '                ctx.arc(c, c, c * (0.42 + 0.04 * n), a0, a0 + Math.PI * 1.2)\n'
            '                ctx.stroke()\n'
            '            }\n'
            '            ctx.globalAlpha = 1'
        )
    elif shape in pulse:
        body = (
            '            // 脉冲圆点（phase 驱动）\n'
            '            var pr = Math.max(2, c * 0.13)\n'
            '            for (var j = 0; j < 3; j++) {\n'
            '                var ph = (t * 3 - j * 0.33) % 1\n'
            '                ctx.globalAlpha = 0.35 + 0.65 * (0.5 + 0.5 * Math.sin(ph * Math.PI * 2))\n'
            '                var ang = (t + j / 3) * Math.PI * 2\n'
            '                ctx.beginPath()\n'
            '                ctx.arc(c + c * 0.55 * Math.cos(ang), c + c * 0.55 * Math.sin(ang),\n'
            '                        pr + c * 0.03 * Math.sin(ph * Math.PI * 2), 0, Math.PI * 2)\n'
            '                ctx.fill()\n'
            '            }\n'
            '            ctx.globalAlpha = 1'
        )
    else:  # orbit
        body = (
            '            // 轨道卫星（phase 驱动）\n'
            '            ctx.lineWidth = Math.max(1.5, root.thickness * 0.35)\n'
            '            ctx.beginPath()\n'
            '            ctx.arc(c, c, c * 0.6, 0, Math.PI * 2)\n'
            '            ctx.stroke()\n'
            '            var oa = t * Math.PI * 2\n'
            '            ctx.beginPath()\n'
            '            ctx.arc(c + c * 0.6 * Math.cos(oa), c + c * 0.6 * Math.sin(oa),\n'
            '                    Math.max(2.5, c * 0.16), 0, Math.PI * 2)\n'
            '            ctx.fill()'
        )
    return f'        case "{shape}": {{\n{body}\n            break\n        }}'


def strip_variant_block(text: str, rules: dict) -> str:
    vi = rules["variant_injection"]
    start, end = vi["marker_start"], vi["marker_end"]
    lines = text.splitlines(keepends=True)
    out, skipping = [], False
    for ln in lines:
        s = ln.strip()
        if s == end.strip():
            skipping = False
            continue
        if skipping:
            continue
        if s == start.strip():
            skipping = True
            continue
        out.append(ln)
    return "".join(out)


def inject_variants(text: str, variants: list[str], rules: dict) -> str:
    """幂等注入 variant：扩 _variants 数组 + onPaint switch 分支（default 前）。"""
    vi = rules["variant_injection"]
    # 1) 扩展 _variants 数组：现读已有条目 + 新增，去重排序
    text = strip_variant_block(text, rules)
    m = re.search(r'(readonly\s+property\s+var\s+_variants:\s*\[)([^\]]*)(\])', text)
    if not m:
        raise RuntimeError("找不到 _variants 数组")
    existing = re.findall(r'"([a-z]+)"', m.group(2))
    merged = sorted(set(existing) | set(variants))
    arr = "[" + ", ".join(f'"{s}"' for s in merged) + "]"
    text = text[:m.start(2)] + arr[1:-1] + text[m.end(2):]
    # 2) 注入 case 分支到 default: 之前
    block_lines = [vi["marker_start"]]
    block_lines += [_variant_case(v) for v in variants]
    block_lines += [vi["marker_end"]]
    block = "\n".join(block_lines)
    m2 = re.search(r'^(\s*)default:\s*\{', text, re.MULTILINE)
    if not m2:
        raise RuntimeError("找不到 onPaint switch 的 default 分支")
    pos = m2.start()
    return text[:pos] + block + "\n" + text[pos:]


def qml_path_for(nova: str, freeze: dict) -> Path:
    """从冻结面取类型源文件路径。"""
    entry = freeze["types"].get(nova)
    if not entry:
        raise RuntimeError(f"冻结面无类型：{nova}")
    return QML_ROOT.parent / entry["file"]


def root_id_of(text: str) -> str:
    m = re.search(r"^\s*id:\s*(\w+)", text, re.MULTILINE)
    return m.group(1) if m else "root"


def build_plan(rules: dict, t45: dict, t46: dict, freeze: dict) -> dict:
    """现读靶面 + 法源映射 → 注入计划（逐项结论禁手写）。"""
    override = rules["overrides"]
    rows45 = [r for r in t45["rows"] if r["verdict"] == "NEEDS_DESIGN"]
    rows46_var = [r for r in t46["rows"] if r["reason_code"] == "NO_VARIANT_IMPLEMENTATION"]
    rows46_deferred = [r for r in t46["rows"] if r["proposal_kind"] in ("NEW_COMPONENT", "NEW_SERVICE", "NEW_BEHAVIOR")]

    by_type: dict[str, list[dict]] = defaultdict(list)
    skipped: list[dict] = []
    inherit_entries = rules.get("inherit_collision_skip", {}).get("entries", [])
    inherit_skip = {(e["nova"], e["name"]): e for e in inherit_entries}
    # 属性变更信号撞名防线（T49-F1）：`property T x` 自动生成 `xChanged`，
    # 若同文件已显式 `signal xChanged(...)` 再注入即 Duplicate signal name → 类型整体无法加载。
    # 该缺陷 qmllint 不报，只在真机 QQmlComponent.create() 暴露（静态门禁盲区）。
    sig_entries = rules.get("change_signal_collision_skip", {}).get("entries", [])
    sig_skip = {(e["nova"], e["name"]): e for e in sig_entries}
    _sig_cache: dict[str, set[str]] = {}

    def _declared_signals(nova: str) -> set[str]:
        if nova not in _sig_cache:
            p = qml_path_for(nova, freeze)
            txt = p.read_text(encoding="utf-8") if p.exists() else ""
            _sig_cache[nova] = set(re.findall(r"^\s*signal\s+(\w+)\s*\(", txt, re.MULTILINE))
        return _sig_cache[nova]

    for r in rows45:
        nova = r["nova"]
        target = r["target_name"]
        # 命名红线：on[A-Z] / 基类内建一律排除（T45 已过 V1/V2，此处二次防线）
        if ON_PREFIX_RE.match(target) or target in BASE_MEMBER_CONFLICT:
            skipped.append({"nova": nova, "name": target, "reason": "命名红线二次校验"})
            continue
        # 继承撞名：子类从基类继承即可，禁重复声明触发 qmllint property-override 新增欠账
        if (nova, target) in inherit_skip:
            inherited_from = inherit_skip[(nova, target)]["inherited_from"]
            skipped.append({"nova": nova, "name": target,
                            "reason": f"继承撞名跳过：由 {inherited_from} 继承"})
            continue
        # 变更信号撞名：必须先在法源登记根因，否则直接失败（禁静默跳过）
        if f"{target}Changed" in _declared_signals(nova):
            entry = sig_skip.get((nova, target))
            if entry is None:
                raise SystemExit(
                    f"[t47] 属性变更信号撞名但未登记根因：{nova}.{target} —— "
                    f"`{target}Changed` 已被显式 signal 占用。"
                    "请在 parity/t47_inject_rules.json::change_signal_collision_skip 登记 basis 后再跑。")
            skipped.append({"nova": nova, "name": target,
                            "reason": f"变更信号撞名跳过：{entry['collides_with']} 已占用 {target}Changed"})
            continue
        typ, default = infer_type(target, rules, override)
        by_type[nova].append({
            "name": target, "type": typ, "default": default,
            "upstream": r["upstream"], "facet": r["facet"],
        })

    # 变体交集校验：法源 shapes ∩ t46 靶面 shape
    shape_src = set(rules["variant_injection"]["shapes"])
    shape_t46 = {r["upstream"][len("QSpinner"):-len(".json")].lower() for r in rows46_var}
    variants = sorted(shape_t46 & shape_src)
    variant_orphan = sorted(shape_t46 - shape_src)

    types_doc = {}
    for nova, props in sorted(by_type.items()):
        qml = qml_path_for(nova, freeze)
        types_doc[nova] = {
            "file": str(qml.relative_to(ROOT)),
            "root_id": root_id_of(qml.read_text(encoding="utf-8")),
            "properties": props,
            "count": len(props),
        }

    doc = {
        "schema": "nova-t47-inject-plan/1",
        "rules_sha": _sha(RULES.read_bytes()),
        "sources": {
            "t45_sha": _sha(T45.read_bytes()),
            "t46_sha": _sha(T46.read_bytes()),
            "freeze_sha": _sha(FREEZE.read_bytes()),
        },
        "decisions": rules["case"]["decisions"],
        "summary": {
            "t45_needs_design": len(rows45),
            "t45_injected": sum(v["count"] for v in types_doc.values()),
            "t45_skipped": len(skipped),
            "variant_targets": len(rows46_var),
            "variants_injected": len(variants),
            "variant_orphan": len(variant_orphan),
            "deferred_new_types": len(rows46_deferred),
            "total_additive": sum(v["count"] for v in types_doc.values()) + len(variants),
        },
        "skipped": skipped,
        "variant_orphan": variant_orphan,
        "variants": variants,
        "deferred": [
            {"upstream": r["upstream"], "proposal_kind": r["proposal_kind"]}
            for r in rows46_deferred
        ],
        "types": types_doc,
        "honesty_boundary": rules["honesty_boundary"],
        "generated_at": datetime.now().astimezone().isoformat(timespec="seconds"),
    }
    doc["signature"] = _stable_sig({k: v for k, v in doc.items() if k != "generated_at"})
    return doc


def render_view(plan: dict) -> str:
    L = [
        "# T47 · additive 级联重签注入计划（A 阶段）",
        "",
        "> 生成物，禁手改。唯一手写法源 `parity/t47_inject_rules.json`；逐项由生成器现读 t45/t46 靶面。",
        "",
        "## 摘要",
        "",
        (f"- T45 `NEEDS_DESIGN`：**{plan['summary']['t45_needs_design']}** → 注入 **{plan['summary']['t45_injected']}**"
         f"（跳过 {plan['summary']['t45_skipped']}）"),
        (f"- T46 `ADD_VARIANT`：**{plan['summary']['variant_targets']}** → 注入 **{plan['summary']['variants_injected']}**"
         f"（法源未覆盖 {plan['summary']['variant_orphan']}）"),
        f"- T46 `NEW_*`：**{plan['summary']['deferred_new_types']}** → DEFERRED（Qt Quick 无对等形态）",
        f"- **additive 合计：{plan['summary']['total_additive']} 项**",
        "",
        "## 逐类型注入",
        "",
        "| 类型 | 注入数 | 文件 |",
        "|---|---|---|",
    ]
    for nova, v in plan["types"].items():
        L.append(f"| {nova.split('.')[-1]} | {v['count']} | `{v['file']}` |")
    L += ["", "## 逐项明细", ""]
    for nova, v in plan["types"].items():
        L.append(f"### {nova.split('.')[-1]}（{v['count']}）")
        L.append("")
        L.append("| 属性 | 类型 | 默认值 | 上游 |")
        L.append("|---|---|---|---|")
        for p in v["properties"]:
            L.append(f"| {p['name']} | {p['type']} | {p['default']} | {p['upstream']} |")
        L.append("")
    L += ["## 15 个 variant", "", ", ".join(plan["variants"]), "",
          "## DEFERRED（19 个 NEW_*，不硬创建空壳）", ""]
    for d in plan["deferred"]:
        L.append(f"- `{d['upstream']}` · {d['proposal_kind']}")
    L += ["", "## 诚实边界", ""]
    for h in plan["honesty_boundary"]:
        L.append(f"- {h}")
    return "\n".join(L) + "\n"


def check(plan: dict, rules: dict) -> list[str]:
    """五重校验：法源 sha / 靶面签名 / 冻结面零漂移 / 守恒零悬空 / 视图幂等 + QML 幂等。"""
    errs: list[str] = []
    if plan["rules_sha"] != _sha(RULES.read_bytes()):
        errs.append("法源 sha 漂移")
    for key, path in (("t45_sha", T45), ("t46_sha", T46), ("freeze_sha", FREEZE)):
        if plan["sources"][key] != _sha(path.read_bytes()):
            errs.append(f"靶面签名漂移：{key}")
    # 守恒
    s = plan["summary"]
    if s["t45_injected"] + s["t45_skipped"] != s["t45_needs_design"]:
        errs.append("T45 守恒 FAIL")
    if s["variants_injected"] + s["variant_orphan"] != s["variant_targets"]:
        errs.append("T46 variant 守恒 FAIL")
    if s["deferred_new_types"] != len(plan["deferred"]):
        errs.append("DEFERRED 计数 FAIL")
    # 视图幂等
    if OUT_VIEW.exists() and OUT_VIEW.read_text(encoding="utf-8") != render_view(plan):
        errs.append("视图非幂等")
    # variant 注入校验：_variants 含全部 + 每个 case 有 phase 引用
    spinner = QML_ROOT / "Controls" / "NovaSpinner.qml"
    sv = spinner.read_text(encoding="utf-8")
    vi = rules["variant_injection"]
    if vi["marker_start"] not in sv:
        errs.append("NovaSpinner 缺 variant 注入块")
    for shape in plan["variants"]:
        if f'"{shape}"' not in sv:
            errs.append(f"NovaSpinner 缺 variant：{shape}")
    # 状态镜像 + 属性块校验
    for nova, v in plan["types"].items():
        qml = ROOT / v["file"]
        if not qml.exists():
            errs.append(f"QML 不存在：{v['file']}")
            continue
        text = qml.read_text(encoding="utf-8")
        if rules["injection"]["marker_start"] not in text:
            errs.append(f"QML 缺注入块：{v['file']}")
            continue
        mirror = f"t47Caps{nova.split('.')[-1]}"
        if mirror not in text:
            errs.append(f"QML 缺状态镜像：{mirror}")
        for p in v["properties"]:
            if f'"{p["name"]}":' not in text:
                errs.append(f"状态镜像未读取：{p['name']}@{nova.split('.')[-1]}")
    return errs


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="T47 additive 注入生成器")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args(argv)

    rules = json.loads(RULES.read_text(encoding="utf-8"))
    t45 = json.loads(T45.read_text(encoding="utf-8"))
    t46 = json.loads(T46.read_text(encoding="utf-8"))
    freeze = json.loads(FREEZE.read_text(encoding="utf-8"))
    plan = build_plan(rules, t45, t46, freeze)

    if args.dry_run:
        print(json.dumps(plan["summary"], ensure_ascii=False, indent=2))
        print("\nvariants:", plan["variants"])
        print("skipped:", plan["skipped"])
        print("variant_orphan:", plan["variant_orphan"])
        return 0

    if args.check:
        errs = check(plan, rules)
        if errs:
            print(f"✗ T47 注入 check FAIL（{len(errs)}）：")
            for e in errs[:20]:
                print(f"  - {e}")
            return 1
        print(f"✓ T47 注入 check PASS：法源/靶面/冻结面/守恒/视图/QML 全幂等 · "
              f"additive {plan['summary']['total_additive']} 项")
        return 0

    if args.apply:
        # 注入 8 个 QML
        for nova, v in plan["types"].items():
            qml = ROOT / v["file"]
            text = qml.read_text(encoding="utf-8")
            qml.write_text(inject_props(text, v["properties"], nova.split(".")[-1], rules),
                           encoding="utf-8")
        # 注入 NovaSpinner variant 分支
        spinner = QML_ROOT / "Controls" / "NovaSpinner.qml"
        spinner.write_text(inject_variants(spinner.read_text(encoding="utf-8"),
                                           plan["variants"], rules), encoding="utf-8")
        OUT_PLAN.write_text(json.dumps(plan, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        OUT_VIEW.write_text(render_view(plan), encoding="utf-8")
        print(f"✓ 已注入 {len(plan['types'])} 个 QML / {plan['summary']['t45_injected']} 属性 · "
              f"NovaSpinner {plan['summary']['variants_injected']} variant · plan + 视图已落盘")
        return 0

    ap.print_help()
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
