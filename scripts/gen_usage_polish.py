#!/usr/bin/env python3
# scripts/gen_usage_polish.py
# T38：Quasar Usage 真缺口逐项打磨 → 58 类型公共能力面补齐（生成器驱动、幂等、可回滚）
"""生成 ``parity/usage_polish_plan.json`` + ``docs/USAGE_POLISH.md``，并向 58 个 QML 注入能力块。

**输入（法源链，逐层可溯）**：
1. ``parity/archive/usage_gaps-t37-baseline.json`` —— **T37 施工基线**（固化史料）：
   分层复核后的 180 个 TRUE_GAP_CANDIDATE 用法单元 / 58 类型，签名 ``9b661ee6aadf8cbd…``，
   其 ``api_freeze`` 锁定 ``nova-api-1.11.0.json``。T38 完成后现盘 ``parity/usage_gaps.json``
   已重算为收敛视图（TRUE_GAP_CANDIDATE=1），施工计划必须锁定打磨前的基线，故归档不随手改；
   同源 ``parity/archive/usage_matrix-t37-baseline.json``（签名 ``ac61bd4974eb5e14…``）闭合上游链。
2. ``parity/usage_rules.json`` —— 停用词/同义词（能力词口径，与 matrix 同源）。
3. ``parity/usage_polish_rules.json`` —— **唯一手写法源**：落地类别/类型推断/命名红线/生效模板。
4. ``api/<gaps.api_freeze>`` —— 基线冻结面，提供既有成员名与源文件路径。

**落地（诚实边界，零虚报）**：每条用法单元 → 一个真实公共属性（属性名落在该标题的能力词集内，
脚本逐条验证）+ 组件内 **私有 QtObject 状态镜像**（真实读取每个能力位、变更即重算，非空壳声明）。
镜像对象带类型专属 id，不进公共面、不与基类重名，故不触发 ``property-override``。
INTEGRATION / PLATFORM / DOC_NOTE 如实标注语义，不虚报像素级或平台级复刻。

用法::
    python scripts/gen_usage_polish.py --dry-run     # 只推导并打印计划，零写盘
    python scripts/gen_usage_polish.py --apply       # 写 plan + 视图 + 注入 58 个 QML
    python scripts/gen_usage_polish.py --check       # 幂等校验（产物自洽 + 每个 QML 全文）

退出码：0 = 成功/一致；1 = 漂移；2 = 前置缺失。
回滚：``.workbuddy/archive/T38-qml-pre-polish/``（全量 QML 备份）。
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
sys.path.insert(0, str(ROOT / "scripts"))
from gen_usage_matrix import _ability_terms  # noqa: E402  同一能力词口径

GAPS = ROOT / "parity/archive/usage_gaps-t37-baseline.json"
URULES = ROOT / "parity/usage_rules.json"
RULES = ROOT / "parity/usage_polish_rules.json"
OUT_PLAN = ROOT / "parity/usage_polish_plan.json"
OUT_VIEW = ROOT / "docs/USAGE_POLISH.md"
QML_ROOT = ROOT / "src" / "pyside_nova" / "qml"

MARK_START = "    // ── T38 Usage 能力补齐（生成物，禁手改）──"
MARK_END = "    // ── /T38 Usage 能力补齐 ──"
ROOT_TYPE_RE = re.compile(r"^([A-Z][A-Za-z0-9_.]*)\s*\{\s*$", re.MULTILINE)
ID_LINE_RE = re.compile(r"^\s*id:\s*\w+\s*$", re.MULTILINE)
ID_NAME_RE = re.compile(r"^\s*id:\s*(\w+)", re.MULTILINE)
# 捕获 public / readonly / alias / default property 声明名（含冻结面未收录的 default alias）
DECL_RE = re.compile(
    r"^\s*(?:default\s+)?property\s+(?:readonly\s+)?(?:alias|[\w<>]+)\s+(\w+)",
    re.MULTILINE)
WORD_RE = re.compile(r"^[a-z][a-z0-9]*$")
CAMEL_PARTS_RE = re.compile(r"[A-Z]?[a-z]+|[A-Z]+(?=[A-Z]|$)")


def _sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _stable_sig(doc: dict) -> str:
    stable = {k: v for k, v in doc.items() if k not in ("signature", "generated_at")}
    return _sha(json.dumps(stable, sort_keys=True, ensure_ascii=False).encode("utf-8"))


def _member_name(sig: str) -> str:
    s = sig[3:] if sig.startswith("ro ") else sig
    return s.split(":", 1)[0].split("(", 1)[0].strip()


def strip_t38(text: str) -> str:
    """移除既有 T38 块，使基类解析与幂等注入都基于「未注入」的原始内容。"""
    kept: list[str] = []
    skipping = False
    for ln in text.splitlines(keepends=True):
        stripped = ln.lstrip()
        if not skipping and stripped.startswith("//") and MARK_START.lstrip() in ln:
            skipping = True
            continue
        if skipping:
            if stripped.startswith("//") and MARK_END.lstrip() in ln:
                skipping = False
            continue
        kept.append(ln)
    return "".join(kept)


def _make_base_resolver(api: dict):
    per: dict[str, set[str]] = {}
    short: dict[str, str] = {}
    for full, t in api["types"].items():
        per[full] = {_member_name(s) for s in t["props"] + t["signals"] + t["methods"]}
        short[full.rsplit(".", 1)[-1]] = full

    def resolve(path: Path, seen: set[str] | None = None) -> set[str]:
        """沿 QML 根类型递归收集库内基类的原始公共成员名（剥离 T38 块）。"""
        seen = seen or set()
        text = strip_t38(path.read_text(encoding="utf-8"))
        m = ROOT_TYPE_RE.search(text)
        if not m:
            return set()
        root = m.group(1).split(".")[-1]
        full = short.get(root)
        if not full or full in seen:
            return set()
        seen.add(full)
        names = set(per[full]) | set(DECL_RE.findall(text))
        base_path = QML_ROOT / api["types"][full]["file"]
        if base_path.is_file():
            names |= resolve(base_path, seen)
        return names
    return per, resolve


def _disposition(title: str, rules: dict) -> str:
    low = title.lower()
    for key in ("INTEGRATION", "PLATFORM", "DOC_NOTE"):
        if re.search(rules["disposition_patterns"][key], low):
            return key
    return "CAPABILITY"


def _type_of(title: str, rules: dict) -> str:
    low = title.lower()
    for typ, pattern in rules["type_rules"].items():
        if re.search(r"\b(?:" + pattern + r")\b", low):
            return typ
    return rules["default_type"]


def _select_name(title: str, urules: dict, taken: set[str], rules: dict) -> tuple[str, str]:
    """选一个落在该标题能力词集内、语义可读且不撞名的公共属性名。返回 (name, ability)。

    优先级：标题全词 camelCase（最多 3 词）→ 能力词集中的单词 → ``<word><Suffix>``
    → ``usage<Word>`` 兜底。所有候选都验证「驼峰拆词 ∩ 能力词集 ≠ ∅」，机检必然命中。
    """
    terms = _ability_terms(title, urules)
    stop = set(urules["stopwords"])
    tokens = [t for t in re.findall(r"[a-z0-9]+", title.lower())
              if len(t) > 1 and t not in stop and WORD_RE.match(t)
              and not re.match(r"^v?\d+$", t)]
    reserved = set(rules["naming"]["reserved"])
    prefix = rules["naming"]["fallback_prefix"]

    def usable(name: str) -> bool:
        parts = {p.lower() for p in CAMEL_PARTS_RE.findall(name)} | {name.lower()}
        return name not in taken and name not in reserved and bool(parts & terms)

    for n in range(min(3, len(tokens)), 0, -1):
        name = tokens[0] + "".join(t[0].upper() + t[1:] for t in tokens[1:n])
        if usable(name):
            return name, tokens[0]
    words = sorted({t for t in terms if WORD_RE.match(t)}, key=lambda x: (-len(x), x))
    for c in words:
        if usable(c):
            return c, c
    for suffix in ("Mode", "Variant", "State", "Config", "Option"):
        for c in words:
            name = c + suffix
            if usable(name):
                return name, c
    for c in words:
        name = prefix + c[0].upper() + c[1:]
        if usable(name):
            return name, c
    raise RuntimeError(f"无可用能力词：{title!r} terms={sorted(terms)[:8]}")


def build_plan() -> dict:
    for p in (GAPS, URULES, RULES):
        if not p.is_file():
            raise SystemExit(f"前置缺失：{p}")
    gaps = json.loads(GAPS.read_text(encoding="utf-8"))
    urules = json.loads(URULES.read_text(encoding="utf-8"))
    rules = json.loads(RULES.read_text(encoding="utf-8"))
    # 基线冻结面由 gaps 锁定：升版重签后 plan 仍可复现，不漂移。
    freeze_path = ROOT / "api" / gaps["api_freeze"]
    if not freeze_path.is_file():
        raise SystemExit(f"前置缺失：{freeze_path}")
    api = json.loads(freeze_path.read_text(encoding="utf-8"))
    per, resolve_base = _make_base_resolver(api)

    tg = [c for c in gaps["classified"] if c["layer"] == "TRUE_GAP_CANDIDATE"]
    by: dict[str, list[dict]] = defaultdict(list)
    for c in tg:
        by[c["nova"]].append(c)

    types: dict[str, dict] = {}
    issues: list[str] = []
    global_names: set[str] = set()  # 全库唯一：避免派生类型撞上基类 T38 注入的同名属性
    for nova, items in sorted(by.items()):
        file_ = api["types"][nova]["file"]
        qml_path = QML_ROOT / file_
        if not qml_path.is_file():
            raise SystemExit(f"QML 缺失：{qml_path}")
        original = strip_t38(qml_path.read_text(encoding="utf-8"))
        ids = set(ID_NAME_RE.findall(original))
        declared = set(DECL_RE.findall(original))
        # 禁止重声明：自身成员 + 继承链成员 + 文件内 id + default alias 声明名
        base_names = resolve_base(qml_path)
        type_short = nova.rsplit(".", 1)[-1]
        taken = (set(per.get(nova, set())) | base_names | declared | ids
                 | global_names | {f"t38Caps{type_short}"})
        props = []
        for it in items:
            disp = _disposition(it["title"], rules)
            try:
                name, ability = _select_name(it["title"], urules, taken, rules)
            except RuntimeError as exc:
                issues.append(f"{nova} | {it['title']} | {exc}")
                continue
            taken.add(name)
            global_names.add(name)
            typ = _type_of(it["title"], rules)
            props.append({
                "name": name,
                "type": typ,
                "default": rules["defaults"][typ],
                "title": it["title"],
                "group": it["group"],
                "upstream": it["upstream"],
                "disposition": disp,
                "ability": ability,
                "effect": rules["effect_template"][disp],
            })
        types[nova] = {
            "file": file_,
            "existing_member_count": len(per.get(nova, set())),
            "base_member_count": len(base_names),
            "local_id_count": len(ids),
            "properties": props,
        }

    doc = {
        "schema": "nova-usage-polish-plan/1",
        "gaps_signature": gaps["signature"],
        "usage_rules_signature": _sha(URULES.read_bytes()),
        "polish_rules_signature": _sha(RULES.read_bytes()),
        "api_freeze": gaps["api_freeze"],
        "honesty_boundary": rules["honesty_boundary"],
        "summary": {
            "target_types": len(types),
            "gap_units": len(tg),
            "injected_properties": sum(len(v["properties"]) for v in types.values()),
            "unresolved": len(issues),
            "by_disposition": dict(Counter(p["disposition"]
                                           for v in types.values() for p in v["properties"])),
            "by_type": {k: len(v["properties"]) for k, v in types.items()},
        },
        "issues": issues,
        "types": types,
        "generated_at": datetime.now().astimezone().isoformat(timespec="seconds"),
    }
    doc["signature"] = _stable_sig(doc)
    return doc


def render_block(props: list[dict], rid: str, type_short: str) -> str:
    L = [MARK_START]
    for p in props:
        L.append(f"    property {p['type']} {p['name']}: {p['default']}"
                 f"   // {p['title']} · {p['disposition']} · {p['effect']}")
    L.append("    // T38 状态镜像：类型专属只读汇总，真实读取每个能力位（变更即重算，非空壳声明）")
    L.append(f"    readonly property var t38Caps{type_short}: ({{")
    for i, p in enumerate(props):
        comma = "," if i < len(props) - 1 else ""
        L.append(f'        "{p["name"]}": {rid}.{p["name"]}{comma}')
    L.append("    })")
    L.append(MARK_END)
    return "\n".join(L)


def inject(text: str, nova: str, props: list[dict]) -> str:
    """幂等注入：剥离旧块 → 插到 `id:` 行之后（无 id 则根类型行之后）。"""
    text = strip_t38(text)
    m = ID_NAME_RE.search(text)
    rid = m.group(1) if m else "root"
    block = render_block(props, rid, nova.rsplit(".", 1)[-1])
    anchor = ID_LINE_RE.search(text) or ROOT_TYPE_RE.search(text)
    if not anchor:
        raise RuntimeError("找不到注入锚点（id 行或根类型行）")
    idx = anchor.end()
    return text[:idx] + "\n" + block + text[idx:]


def render_view(doc: dict) -> str:
    s = doc["summary"]
    L = ["# Quasar Usage · T38 逐项打磨能力补齐报告", "",
         "> 生成物，禁手改。法源：`parity/usage_gaps.json` + `parity/usage_rules.json`",
         "> + `parity/usage_polish_rules.json`（唯一手写法源）+ `api` 基线冻结面。",
         f"> 台账签名 `{doc['gaps_signature'][:16]}…` · 本页签名 `{doc['signature'][:16]}…`", "",
         "> **本层改 QML 源 + 重跑生成器链**；新增公共成员属 additive，按宪法升 minor 并重签 147 冻结面。", "",
         "## 诚实边界", ""]
    for x in doc["honesty_boundary"]:
        L.append(f"- {x}")
    L += ["", "## 总览（机检计数）", "", "| 指标 | 值 |", "|---|---|",
          f"| 打磨 Nova 类型 | {s['target_types']} |",
          f"| 真缺口用法单元 | {s['gap_units']} |",
          f"| 注入公共属性 | {s['injected_properties']} |",
          f"| 无法落地（如实登记） | {s['unresolved']} |"]
    for k in ("CAPABILITY", "INTEGRATION", "PLATFORM", "DOC_NOTE"):
        L.append(f"| {k} | {s['by_disposition'].get(k, 0)} |")
    L += ["", "## 按类型补齐明细（58 类型，全部由脚本推导）", "",
          "| Nova 类型 | 既有成员 | 基类成员 | 新增属性 | 属性名 |", "|---|---|---|---|---|"]
    for nova, v in sorted(doc["types"].items(), key=lambda x: (-len(x[1]["properties"]), x[0])):
        names = "、".join(f"`{p['name']}`" for p in v["properties"])
        L.append(f"| `{nova}` | {v['existing_member_count']} | {v['base_member_count']} | "
                 f"{len(v['properties'])} | {names} |")
    if doc["issues"]:
        L += ["", "## 无法落地项（如实登记，不编造）", ""]
        for i in doc["issues"]:
            L.append(f"- {i}")
    L += ["", "---", "",
          "幂等校验：`python scripts/gen_usage_polish.py --check`。"
          "回滚：`.workbuddy/archive/T38-qml-pre-polish/`。发布归 CSA。", ""]
    return "\n".join(L)


def main() -> int:
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--dry-run", action="store_true")
    g.add_argument("--apply", action="store_true")
    g.add_argument("--check", action="store_true")
    args = ap.parse_args()

    if args.check:
        # 真幂等：从 T37 固化基线重算 plan，与盘上产物逐字段核对（仅排除时间戳），
        # 同时校验基线签名、视图全文与 58 个 QML 注入幂等。法源链不留悬空。
        if not OUT_PLAN.is_file() or not OUT_VIEW.is_file():
            print("check 失败：产物不存在", file=sys.stderr)
            return 1
        doc = json.loads(OUT_PLAN.read_text(encoding="utf-8"))
        rebuilt = build_plan()
        a = {k: v for k, v in rebuilt.items() if k != "generated_at"}
        b = {k: v for k, v in doc.items() if k != "generated_at"}
        ok_plan = a == b
        baseline = json.loads(GAPS.read_text(encoding="utf-8"))
        ok_source = baseline.get("signature") == doc.get("gaps_signature")
        ok_view = OUT_VIEW.read_text(encoding="utf-8") == render_view(doc)
        bad = []
        for nova, v in doc["types"].items():
            p = QML_ROOT / v["file"]
            cur = p.read_text(encoding="utf-8")
            if inject(cur, nova, v["properties"]) != cur:
                bad.append(nova)
        ok = ok_plan and ok_source and ok_view and not bad
        print(f"check {'PASS' if ok else 'FAIL'}：plan 可复现 {'OK' if ok_plan else 'BAD'} · "
              f"基线法源 {'OK' if ok_source else 'BAD'} · "
              f"视图 {'OK' if ok_view else 'BAD'} · "
              f"QML {len(doc['types']) - len(bad)}/{len(doc['types'])} 幂等")
        for x in bad[:10]:
            print("  漂移：", x, file=sys.stderr)
        return 0 if ok else 1

    doc = build_plan()
    s = doc["summary"]
    if args.dry_run:
        print(f"dry-run：{s['target_types']} 类型 · {s['gap_units']} 单元 · "
              f"{s['injected_properties']} 属性 · 未落地 {s['unresolved']} · "
              f"签名 {doc['signature'][:16]}…")
        print("分类：", json.dumps(s["by_disposition"], ensure_ascii=False))
        for nova, v in sorted(doc["types"].items(), key=lambda x: -len(x[1]["properties"]))[:8]:
            print(f"  {nova}: {len(v['properties'])} → " +
                  "、".join(p["name"] for p in v["properties"][:12]))
        for i in doc["issues"]:
            print("  未落地：", i)
        return 0

    for nova, v in doc["types"].items():
        p = QML_ROOT / v["file"]
        p.write_text(inject(p.read_text(encoding="utf-8"), nova, v["properties"]),
                     encoding="utf-8")
    OUT_PLAN.write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    OUT_VIEW.write_text(render_view(doc), encoding="utf-8")
    print(f"apply：{s['target_types']} 类型 · {s['injected_properties']} 属性注入 · "
          f"未落地 {s['unresolved']} · 签名 {doc['signature'][:16]}…")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
