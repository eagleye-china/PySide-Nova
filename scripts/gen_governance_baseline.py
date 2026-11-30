#!/usr/bin/env python3
# scripts/gen_governance_baseline.py
# T44 / S4 治理链产品化：唯一手写法源 → 统一基线 / 人读视图 / 站点单页（生成物，禁手改）
"""从 ``parity/governance_rules.json`` 现读全指标，产出治理链产品化四件套。

**输入**：``parity/governance_rules.json``（唯一手写法源）+ 6 份现盘矩阵 +
``api/nova-api-1.12.0.json``（冻结面）+ ``parity/archive/`` 历史基线。
**输出**（全部生成物，禁手改）：

* ``parity/baseline.json`` —— 现行治理快照（每个指标的 baseline / current / 棘轮状态）
* ``parity/archive/governance-baseline-t44.json`` —— 棘轮基线本体（**首轮写入后不回改**）
* ``reports/GOVERNANCE_DASHBOARD.md`` —— 人读全景视图
* ``reports/parity_dashboard.html`` —— 零外部依赖站点单页（不进 mkdocs nav）

用法::

    python scripts/gen_governance_baseline.py --dry-run   # 只打印，不写盘
    python scripts/gen_governance_baseline.py --apply     # 生成四件套（archive 已存在则不回改）
    python scripts/gen_governance_baseline.py --check    # 五重幂等校验（不写盘）

退出码：0 = 成功 / 一致；1 = 幂等漂移 / 法源结构不完整 / 冻结面漂移；2 = 前置缺失。

数值一律从矩阵 JSON path 现读，法源与生成器内禁写指标数值常量。
"""
from __future__ import annotations

import argparse
import hashlib
import html
import json
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RULES = ROOT / "parity" / "governance_rules.json"
BASELINE = ROOT / "parity" / "baseline.json"
def _archive_path() -> Path:
    """从 ratchet_policy.baseline_body 法源提取归档基线路径（T47 起 calibration 可切换，旧基线留史料）。"""
    import re as _re
    rules = json.loads((ROOT / "parity" / "governance_rules.json").read_text(encoding="utf-8"))
    m = _re.search(r"(parity/archive/governance-baseline-[\w.-]+\.json)",
                   rules["ratchet_policy"]["baseline_body"])
    return ROOT / m.group(1) if m else ROOT / "parity" / "archive" / "governance-baseline-t44.json"


ARCHIVE = _archive_path()
VIEW = ROOT / "reports" / "GOVERNANCE_DASHBOARD.md"
SITE = ROOT / "reports" / "parity_dashboard.html"

DIRECTIONS = {"monotone_non_decreasing", "monotone_non_increasing", "exact", "set_monotonic"}
ARROW = {"monotone_non_decreasing": "↑ 只升不降", "monotone_non_increasing": "↓ 只降不升",
         "exact": "= 精确锚定", "set_monotonic": "⊆ 集合单调"}


def _j(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def _sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def stable_signature(obj: dict) -> str:
    """稳定签名：排序键 + 保留非 ASCII；不含任何时间戳 / 生成时刻字段。"""
    return _sha256(json.dumps(obj, sort_keys=True, ensure_ascii=False,
                              separators=(",", ":")).encode("utf-8"))


def dig(doc, path: list[str]):
    """按 JSON path 逐层取值；缺失即抛 KeyError（法源链不留悬空）。"""
    cur = doc
    for key in path:
        if not isinstance(cur, dict) or key not in cur:
            raise KeyError(".".join(path))
        cur = cur[key]
    return cur


def fmt(metric: dict, value) -> str:
    if metric["kind"] == "ratio":
        return f"{value:.6f} ({value * 100:.2f}%)"
    return f"{value}"


def _short(s: str) -> str:
    """签名 / 指纹在表格里截断显示（不改变生成物里的完整值）。"""
    return s if len(s) <= 20 else s[:16] + "…"


def validate(rules: dict) -> dict:
    """法源结构完整性 + 全部 path 可解析 + 冻结面现读一致 + 边界声明不悬空。"""
    if rules.get("schema") != "nova-governance-rules/1":
        raise ValueError("governance_rules.json schema 非法")
    catalog = rules.get("metric_catalog", [])
    sets = rules.get("set_metrics", [])
    if not catalog or not sets:
        raise ValueError("metric_catalog / set_metrics 不得为空")
    ids = [m["id"] for m in catalog] + [m["id"] for m in sets]
    if len(ids) != len(set(ids)):
        raise ValueError("指标 id 必须唯一")
    for m in [*catalog, *sets]:
        if m["direction"] not in DIRECTIONS:
            raise ValueError(f"{m['id']} direction 非法")
        if not (ROOT / m["source"]).exists():
            raise ValueError(f"{m['id']} source 缺失：{m['source']}")
    for a in rules.get("signature_anchors", []):
        if not (ROOT / a["source"]).exists():
            raise ValueError(f"signature anchor 缺失：{a['source']}")
    for h in rules.get("history_refs", []):
        if not (ROOT / h["source"]).exists():
            raise ValueError(f"history_ref 缺失：{h['source']}")
    for p in rules.get("zero_writeback", []):
        rel = p.split("::")[0]
        if not (ROOT / rel).exists():
            raise ValueError(f"zero_writeback 引用缺失：{rel}")

    cad = rules.get("cadence_plan", {})
    if cad.get("automation") is not False:
        raise ValueError("cadence_plan.automation 必须为 false（不创建定时自动化任务）")
    if not cad.get("steps"):
        raise ValueError("cadence steps 不得为空")
    for step in cad["steps"]:
        for cmd in step["commands"]:
            if not (ROOT / cmd[0]).exists():
                raise ValueError(f"周巡命令缺失：{cmd[0]}")

    dash = rules.get("dashboard", {})
    for key in ("require_all_metrics", "forbid_single_pretty_number",
                "not_in_mkdocs_nav", "no_external_assets"):
        if dash.get(key) is not True:
            raise ValueError(f"dashboard.{key} 必须为 true")
    if not rules.get("honesty_boundary"):
        raise ValueError("honesty_boundary 不得为空")

    # 全部 path 现读一次（禁悬空），顺带缓存文档
    cache: dict[str, dict] = {}
    for m in [*catalog, *sets]:
        if m["source"] not in cache:
            cache[m["source"]] = _j(ROOT / m["source"])
        dig(cache[m["source"]], m["path"])
    for h in rules["history_refs"]:
        if h["source"] not in cache:
            cache[h["source"]] = _j(ROOT / h["source"])
        for path in h["paths"].values():
            dig(cache[h["source"]], path)

    freeze = _j(ROOT / rules["frozen_anchors"]["freeze_file"])
    want = rules["frozen_anchors"]
    if (freeze.get(want["version_field"]) != want["version"]
            or len(freeze["types"]) != want["types"]
            or freeze.get("fingerprint") != want["fingerprint"]):
        raise ValueError("冻结面 1.12.0 / 147 / bcfe4b9e5ea3e2c8 漂移")
    return cache


def read_current(rules: dict, cache: dict) -> dict:
    """现读全指标 / 集合 / 冻结面 / 生成物签名；不写任何数值常量。"""
    metrics = {}
    for m in rules["metric_catalog"]:
        metrics[m["id"]] = dig(cache.setdefault(m["source"], _j(ROOT / m["source"])), m["path"])
    sets = {}
    for m in rules["set_metrics"]:
        sets[m["id"]] = sorted(dig(cache.setdefault(m["source"], _j(ROOT / m["source"])), m["path"]))
    freeze_doc = _j(ROOT / rules["frozen_anchors"]["freeze_file"])
    freeze = {"version": freeze_doc[rules["frozen_anchors"]["version_field"]],
              "types": len(freeze_doc["types"]),
              "fingerprint": freeze_doc["fingerprint"]}
    signatures = {a["id"]: _j(ROOT / a["source"])["signature"]
                  for a in rules["signature_anchors"]}
    history = []
    for h in rules["history_refs"]:
        doc = cache.setdefault(h["source"], _j(ROOT / h["source"]))
        history.append({"id": h["id"], "label": h["label"], "source": h["source"],
                        "values": {k: dig(doc, p) for k, p in h["paths"].items()}})
    return {"metrics": metrics, "sets": sets, "freeze": freeze,
            "signatures": signatures, "history": history}


def compare(direction: str, base, cur, tol: float) -> bool:
    """棘轮单向判据（唯一的比较实现，门禁与生成器共用语义）。"""
    if direction == "monotone_non_decreasing":
        return cur >= base - tol
    if direction == "monotone_non_increasing":
        return cur <= base + tol
    if direction == "exact":
        return cur == base
    if direction == "set_monotonic":
        return set(base) <= set(cur)
    raise ValueError(f"未知 direction：{direction}")


def archive_core(metrics: dict, sets: dict, freeze: dict, signatures: dict) -> dict:
    return {"metrics": metrics, "sets": sets, "freeze": freeze, "signatures": signatures}


def archive_payload(rules: dict, current: dict) -> dict:
    core = archive_core(current["metrics"], current["sets"],
                        current["freeze"], current["signatures"])
    # calibration 注记（可选，唯一手写法源）：仅在 CSA 明示重锚时填写，
    # 逐项写明「哪一项、从多少到多少、由什么授权动作引起、如何核验」，禁写结论式空话。
    cal = rules.get("ratchet_policy", {}).get("calibration_note") or {}
    payload = {
        "schema": "nova-governance-baseline/1",
        "task": "T44 / S4 治理链产品化",
        "recorded_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        **core,
        "signature": stable_signature(core),
        "note": "棘轮基线本体：首轮 --apply 由现盘首轮现读值固化，此后不回改。口径变更须 CSA 明示 + calibration 注记，以独立议题更新；禁止为凑绿而改方向 / 删指标 / 改基线。",
        "predecessor_baselines": "parity/archive/ 下 T37 / T41 / T42 / T43 / T44 / T47 / T49 共 8 份历史基线，史料不回改。",
    }
    if cal:
        payload["calibration"] = cal
    return payload


def ratchet_rows(rules: dict, current: dict, archive: dict) -> list[dict]:
    tol = rules["ratchet_policy"]["numeric_tolerance"]
    rows = []
    for m in rules["metric_catalog"]:
        base, cur = archive["metrics"][m["id"]], current["metrics"][m["id"]]
        rows.append({"id": m["id"], "label": m["label"], "dimension": m["dimension"],
                     "kind": m["kind"], "direction": m["direction"],
                     "baseline": base, "current": cur,
                     "status": "PASS" if compare(m["direction"], base, cur, tol) else "FAIL"})
    for m in rules["set_metrics"]:
        base, cur = archive["sets"][m["id"]], current["sets"][m["id"]]
        rows.append({"id": m["id"], "label": m["label"], "dimension": m["dimension"],
                     "kind": "set", "direction": "set_monotonic",
                     "baseline": base, "current": cur,
                     "status": "PASS" if compare("set_monotonic", base, cur, tol) else "FAIL"})
    return rows


def anchor_rows(rules: dict, current: dict, archive: dict) -> list[dict]:
    rows = []
    for key, label in (("version", "冻结面版本"), ("types", "冻结面类型数"),
                       ("fingerprint", "冻结面指纹")):
        rows.append({"id": f"freeze.{key}", "label": label, "baseline": archive["freeze"][key],
                     "current": current["freeze"][key], "direction": "exact",
                     "status": "PASS" if current["freeze"][key] == archive["freeze"][key] else "FAIL"})
    for a in rules["signature_anchors"]:
        base, cur = archive["signatures"][a["id"]], current["signatures"][a["id"]]
        rows.append({"id": f"signature.{a['id']}", "label": f"{a['id']} 生成物签名",
                     "baseline": base, "current": cur, "direction": "exact",
                     "status": "PASS" if base == cur else "FAIL"})
    return rows


def baseline_payload(rules: dict, current: dict, archive: dict) -> dict:
    rows = ratchet_rows(rules, current, archive)
    anchors = anchor_rows(rules, current, archive)
    passed = sum(r["status"] == "PASS" for r in [*rows, *anchors])
    core = {
        "metrics": [{"id": r["id"], "baseline": r["baseline"], "current": r["current"],
                     "status": r["status"], "direction": r["direction"]} for r in rows],
        "anchors": [{"id": r["id"], "baseline": r["baseline"], "current": r["current"],
                     "status": r["status"]} for r in anchors],
        "ratchet": {"total": len(rows) + len(anchors), "passed": passed,
                    "all_pass": passed == len(rows) + len(anchors),
                    "failed": [r["id"] for r in [*rows, *anchors] if r["status"] != "PASS"]},
        "archive_signature": archive["signature"],
    }
    return {
        "schema": "nova-governance-snapshot/1",
        "note": "治理链现行快照（生成物，禁手改）。baseline 取自 archive 首轮不回改基线，current 每次从现盘 JSON path 现读；倒退由 check_coverage_ratchet.py 独立现读判定，门禁不信任本文件 current 字段。",
        "sources": {"rules": "parity/governance_rules.json",
                    "archive": ARCHIVE.relative_to(ROOT).as_posix(),
                    "freeze": rules["frozen_anchors"]["freeze_file"]},
        "freeze": current["freeze"],
        "metrics": [{"id": r["id"], "label": r["label"], "dimension": r["dimension"],
                     "kind": r["kind"], "direction": r["direction"],
                     "baseline": r["baseline"], "current": r["current"], "status": r["status"]}
                    for r in rows],
        "anchors": anchors,
        "history": current["history"],
        "ratchet": core["ratchet"],
        "archive_signature": archive["signature"],
        "signature": stable_signature(core),
    }


def render_view(rules: dict, current: dict, archive: dict, snap: dict) -> str:
    rows = snap["metrics"]
    anchors = snap["anchors"]
    cad = rules["cadence_plan"]
    dash = rules["dashboard"]
    total = snap["ratchet"]["total"]
    passed = snap["ratchet"]["passed"]
    t37 = next((h for h in current["history"] if h["id"] == "T37"), {"values": {}})
    t37_cov = t37["values"].get("name_coverage")
    t37_covered = t37["values"].get("usage_covered")
    lines = [
        f"# {dash['title']}",
        "",
        f"<!-- governance-signature: {snap['signature']} -->",
        "",
        ("> **生成物 · 禁手改**：由 `scripts/gen_governance_baseline.py` 从唯一手写法源 "
         "`parity/governance_rules.json` + 现盘矩阵现读渲染；`check_coverage_ratchet.py` 独立现读校验。"),
        ("> **性质**：S4 治理链**产品化**，不是覆盖率提升。本轮零 QML / 零 `api/` / 零重签 / 零发布；"
         "全部指标相对 T43 零增量，棘轮基线如实取首轮现读值。"),
        (f"> **冻结面**：`{current['freeze']['version']}` / {current['freeze']['types']} 类型 / "
         f"`{current['freeze']['fingerprint']}`（exact 锚定，漂移须 CSA 明示重签）。"),
        "",
        "## 1. 全指标并列（口径不同，禁止混算 / 禁止单列漂亮数字）",
        "",
        (f"棘轮状态：**{passed}/{total} PASS**（基线 `{ARCHIVE.relative_to(ROOT).as_posix()}` "
        f"签名 `{archive['signature'][:16]}…`，首轮写入后不回改）。"),
        "",
        "| 指标 | 口径维度 | 方向 | 基线 | 现值 | 棘轮 |",
        "|---|---|---|---|---|---|",
    ]
    for r in rows:
        base = fmt(r, r["baseline"]) if r["kind"] != "set" else f"{len(r['baseline'])} 位"
        cur = fmt(r, r["current"]) if r["kind"] != "set" else f"{len(r['current'])} 位"
        lines.append(f"| **{r['label']}** | {r['dimension']} | {ARROW[r['direction']]} | "
                     f"{base} | {cur} | {'✓' if r['status'] == 'PASS' else '✗ FAIL'} |")
    lines += ["", "### 1.1 冻结面与生成物签名锚定（exact）", "",
              "| 锚 | 基线 | 现值 | 棘轮 |", "|---|---|---|---|"]
    for a in anchors:
        b = str(a["baseline"])
        c = str(a["current"])
        show = _short
        lines.append(f"| `{a['id']}` | `{show(b)}` | `{show(c)}` | "
                     f"{'✓' if a['status'] == 'PASS' else '✗ FAIL'} |")
    lines += [
        "",
        ("> **红线①**：`名称机检` 只是名称可机检命中（非像素级复刻）；`行为固化` 是 T38 能力位维度；"
        "`机检固化` 是 API 成员 1932 展开项维度；`D1 收口可解释` 是 265 项逐条判定维度。"
        "四者分母不同，禁止混算、禁止用任一漂亮数字代替全景。"),
        "",
        "## 2. 历史水位演进（archive 现读，史料不回改）",
        "",
        "| 阶段 | 归档基线 | 现读事实 |",
        "|---|---|---|",
    ]
    for h in current["history"]:
        facts = " · ".join(f"{k}={v}" for k, v in h["values"].items())
        lines.append(f"| **{h['id']}** | `{h['source']}` | {facts} |")
    lines.append(f"| **T44 现行** | `parity/baseline.json` | "
                 f"名称机检 {current['metrics']['name_coverage']:.6f} · "
                 f"FROZEN {current['metrics']['behavior_frozen_count']} 位 · "
                 f"D1 可解释 {current['metrics']['d1_explainability']:.6f} |")
    lines += [
        "",
        (f"> T37 → T44 名称机检由 {t37_cov:.6f} / COVERED {t37_covered} "
         f"升至 {current['metrics']['name_coverage']:.6f} / COVERED {current['metrics']['usage_covered']}；"
         "T41 五位 → T42 六位 FROZEN 集合单调；T43 D1 265/265 可解释。S4 只把这条演进做成可机检棘轮，不虚报新增提升。"),
        "",
        "## 3. 法源链与归档基线",
        "",
        "| 层 | 文件 |",
        "|---|---|",
        "| 方向法源 | `docs/TRANSCEND_QUASAR.md` §4 / §5 P2 / §6 |",
        "| 改法方案 | `proposals/SPEC_TRANSCEND_QUASAR_PLAN.md` §4 S4 / §5 红线② |",
        "| 节奏法源 | `upstream/cadence.json`（D3，本层引用不修改） |",
        "| 唯一手写法源 | `parity/governance_rules.json`（`nova-governance-rules/1`） |",
        "| 生成器 | `scripts/gen_governance_baseline.py`（`--dry-run / --apply / --check`） |",
        "| 生成物 | `parity/baseline.json` · `reports/GOVERNANCE_DASHBOARD.md` · `reports/parity_dashboard.html` |",
        f"| 基线本体 | `{ARCHIVE.relative_to(ROOT).as_posix()}`（首轮不回改） |",
        "| 门禁 | `scripts/check_coverage_ratchet.py`（挂 `check_all.py --tier dynamic`） |",
        "| 周巡编排 | `scripts/run_governance_cadence.py`（一键离线，非调度器） |",
        "| 机检 | `tests/test_governance_baseline.py`（pytest 子集） |",
        "",
        ("**归档基线清单**：`parity/archive/` 下 T37 / T41 / T42 / T43 / T44 各轮历史基线，"
         "全部史料不回改，现行值一律现读。"),
        "",
        "## 4. 一键离线周巡清单",
        "",
        (f"**{cad['name']}**（`{cad['id']}`）· 节奏：{cad['cadence']} · "
         "**automation = false**（不创建定时自动化任务，非调度器）。"),
        "",
        "| 档 | 项 | 命令数 | 硬门 |",
        "|---|---|---|---|",
    ]
    for step in cad["steps"]:
        lines.append(f"| **{step['id']}** | {step['name']} | {len(step['commands'])} | "
                     f"{'是' if step['blocking'] else '否'} |")
    lines += ["", "**明确不进周巡**："]
    for x in cad["excluded_from_weekly"]:
        lines.append(f"- {x}")
    lines += ["", "**已知欠账（DEFERRED，不计 FAIL、不自动清偿）**：", ""]
    for d in cad["known_deferred"]:
        lines.append(f"- `{d['id']}` · `{d['status']}` · {d['detail']}")
    lines += ["", "## 5. 诚实边界与红线", ""]
    for b in rules["honesty_boundary"]:
        lines.append(f"- {b}")
    lines += [
        "",
        ("> **站点产物**：`reports/parity_dashboard.html` 为零外部依赖单页，可直接被站点托管；"
         "但按提案 §6 放 `reports/`、不进 `docs/` 与 mkdocs nav，nav 外 INFO 页数保持 4 页；"
         "部署 / 发布归 CSA，本轮零发布。"),
        "",
        "---",
        "",
        f"*签名 `{snap['signature']}` · 由 `gen_governance_baseline.py` 生成，`check_coverage_ratchet.py` 校验。*",
        "",
    ]
    return "\n".join(lines)


def render_html(rules: dict, current: dict, archive: dict, snap: dict) -> str:
    """零外部依赖站点单页：内联 CSS、无 <script src> / <link href>、无外链资源。"""
    esc = html.escape
    rows = snap["metrics"]
    anchors = snap["anchors"]
    cad = rules["cadence_plan"]
    dash = rules["dashboard"]
    r = snap["ratchet"]
    cards = []
    for m in rows:
        if m["kind"] == "set":
            base, cur = f"{len(m['baseline'])} 位", f"{len(m['current'])} 位"
        else:
            base, cur = fmt(m, m["baseline"]), fmt(m, m["current"])
        ok = m["status"] == "PASS"
        cards.append(
            f'<article class="card {"ok" if ok else "bad"}">'
            f'<div class="card-top"><h3>{esc(m["label"])}</h3>'
            f'<span class="pill {"ok" if ok else "bad"}">{esc(m["status"])}</span></div>'
            f'<div class="value">{esc(cur)}</div>'
            f'<div class="sub">基线 {esc(base)} · {esc(ARROW[m["direction"]])}</div>'
            f'<p class="dim">{esc(m["dimension"])}</p>'
            f'<code>{esc(m["id"])}</code></article>'
        )
    anchor_rows_html = "".join(
        f'<tr><td><code>{esc(a["id"])}</code></td><td>{esc(str(a["baseline"])[:24])}</td>'
        f'<td>{esc(str(a["current"])[:24])}</td>'
        f'<td class="{"ok" if a["status"] == "PASS" else "bad"}">{esc(a["status"])}</td></tr>'
        for a in anchors
    )
    history_rows = "".join(
        f'<tr><td><strong>{esc(h["id"])}</strong></td><td><code>{esc(h["source"])}</code></td>'
        f'<td>{esc(" · ".join(f"{k}={v}" for k, v in h["values"].items()))}</td></tr>'
        for h in current["history"]
    )
    step_rows = "".join(
        f'<tr><td><strong>{esc(s["id"])}</strong></td><td>{esc(s["name"])}</td>'
        f'<td>{len(s["commands"])}</td><td>{"是" if s["blocking"] else "否"}</td></tr>'
        for s in cad["steps"]
    )
    deferred = "".join(f'<li><code>{esc(d["id"])}</code> · {esc(d["status"])} · {esc(d["detail"])}</li>'
                       for d in cad["known_deferred"])
    honesty = "".join(f"<li>{esc(b)}</li>" for b in rules["honesty_boundary"])
    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(dash["title"])}</title>
<style>
:root {{ --bg:#f6f8fa; --fg:#1f2328; --muted:#57606a; --line:#d0d7de;
         --ok:#1a7f4b; --okbg:#e8f5ee; --bad:#c0392b; --badbg:#fdecea; --card:#fff; }}
* {{ box-sizing:border-box; }}
body {{ margin:0; padding:32px; background:var(--bg); color:var(--fg);
        font:15px/1.6 -apple-system,BlinkMacSystemFont,"Segoe UI","Microsoft YaHei",sans-serif; }}
.wrap {{ max-width:1180px; margin:0 auto; }}
header {{ border-bottom:2px solid var(--line); padding-bottom:18px; margin-bottom:26px; }}
h1 {{ margin:0 0 6px; font-size:26px; }}
h2 {{ font-size:19px; margin:34px 0 14px; border-left:4px solid #0969da; padding-left:10px; }}
.meta {{ color:var(--muted); font-size:13px; }}
.banner {{ background:#fff8e6; border:1px solid #e3c157; border-radius:8px;
           padding:12px 16px; margin:16px 0; font-size:14px; }}
.grid {{ display:grid; grid-template-columns:repeat(auto-fill,minmax(270px,1fr)); gap:14px; }}
.card {{ background:var(--card); border:1px solid var(--line); border-left:4px solid var(--ok);
         border-radius:8px; padding:14px 16px; }}
.card.bad {{ border-left-color:var(--bad); }}
.card-top {{ display:flex; justify-content:space-between; align-items:center; gap:8px; }}
.card h3 {{ margin:0; font-size:14px; }}
.value {{ font-size:22px; font-weight:700; margin:10px 0 2px; }}
.sub {{ color:var(--muted); font-size:12px; }}
.dim {{ color:var(--muted); font-size:12px; margin:8px 0; }}
code {{ background:#eff2f5; border-radius:4px; padding:1px 5px; font-size:12px; }}
.pill {{ font-size:11px; font-weight:700; border-radius:10px; padding:2px 8px; }}
.pill.ok {{ color:var(--ok); background:var(--okbg); }}
.pill.bad {{ color:var(--bad); background:var(--badbg); }}
td.ok {{ color:var(--ok); font-weight:700; }} td.bad {{ color:var(--bad); font-weight:700; }}
table {{ width:100%; border-collapse:collapse; background:var(--card); font-size:13px; }}
th,td {{ border:1px solid var(--line); padding:8px 10px; text-align:left; vertical-align:top; }}
th {{ background:#eef2f6; }}
ul {{ padding-left:20px; }} li {{ margin:6px 0; }}
footer {{ margin-top:36px; border-top:1px solid var(--line); padding-top:14px;
          color:var(--muted); font-size:12px; }}
</style>
</head>
<body>
<div class="wrap">
<header>
  <h1>{esc(dash["title"])}</h1>
  <div class="meta">T44 / S4 治理链产品化 · 生成物快照 · schema <code>nova-governance-snapshot/1</code> ·
  冻结面 <code>{esc(current["freeze"]["version"])} / {current["freeze"]["types"]} / {esc(current["freeze"]["fingerprint"])}</code></div>
</header>

<div class="banner"><strong>红线① · 名称覆盖 ≠ 行为覆盖。</strong>
下列指标分母各不相同（Usage 用法单元 / T38 能力位 / API 成员 2041 展开项 / D1 265 项），
禁止混算、禁止单列漂亮数字。S4 是治理链<strong>产品化</strong>，不是覆盖率提升；T49 重签后指标按新类型面重算（缺口随 8 个新类型下降，非凑数）。</div>

<h2>1. 全指标并列 · 棘轮 {r["passed"]}/{r["total"]} PASS</h2>
<div class="meta">基线本体 <code>{ARCHIVE.relative_to(ROOT).as_posix()}</code> ·
签名 <code>{esc(archive["signature"][:16])}…</code> · 首轮写入后不回改</div>
<div class="grid" style="margin-top:14px">{''.join(cards)}</div>

<h2>2. 冻结面与生成物签名锚定（exact）</h2>
<table><thead><tr><th>锚</th><th>基线</th><th>现值</th><th>棘轮</th></tr></thead>
<tbody>{anchor_rows_html}</tbody></table>

<h2>3. 历史水位演进（archive 现读，史料不回改）</h2>
<table><thead><tr><th>阶段</th><th>归档基线</th><th>现读事实</th></tr></thead>
<tbody>{history_rows}
<tr><td><strong>T44 现行</strong></td><td><code>parity/baseline.json</code></td>
<td>名称机检 {current["metrics"]["name_coverage"]:.6f} · FROZEN {current["metrics"]["behavior_frozen_count"]} 位 ·
D1 可解释 {current["metrics"]["d1_explainability"]:.6f}</td></tr></tbody></table>

<h2>4. 一键离线周巡清单（automation = false）</h2>
<div class="meta">{esc(cad["name"])} · {esc(cad["cadence"])} · 不创建定时自动化任务 · 不挂 static 3/3 · 不升 pin</div>
<table style="margin-top:12px"><thead><tr><th>档</th><th>项</th><th>命令数</th><th>硬门</th></tr></thead>
<tbody>{step_rows}</tbody></table>
<h2 style="font-size:16px">已知欠账（DEFERRED，不计 FAIL）</h2>
<ul>{deferred}</ul>

<h2>5. 诚实边界与红线</h2>
<ul>{honesty}</ul>

<footer>签名 <code>{esc(snap["signature"])}</code> ·
由 <code>scripts/gen_governance_baseline.py</code> 生成，<code>check_coverage_ratchet.py</code> 独立现读校验。
HTML 零外部依赖、不进 mkdocs nav；部署 / 发布归 CSA，本轮零发布。</footer>
</div>
</body>
</html>
"""


def check(rules: dict, cache: dict) -> tuple[bool, str]:
    """五重幂等校验：法源 / 现读一致 / MD 字节 / HTML 字节 / archive 不回改 + 冻结面。"""
    if not all(p.exists() for p in (BASELINE, ARCHIVE, VIEW, SITE)):
        return False, "四件套缺失"
    current = read_current(rules, cache)
    archive = _j(ARCHIVE)
    snap = _j(BASELINE)

    # 1 法源（validate 已跑）+ 2 现读一致
    for m in snap["metrics"]:
        if m["current"] != current["metrics" if m["kind"] != "set" else "sets"][m["id"]]:
            return False, f"baseline.json current 漂移：{m['id']}"
    if snap["freeze"] != current["freeze"]:
        return False, "baseline.json freeze 漂移"
    if snap["archive_signature"] != archive["signature"]:
        return False, "archive 签名引用漂移"

    # 3/4 视图与站点字节一致
    expected = baseline_payload(rules, current, archive)
    if VIEW.read_text(encoding="utf-8") != render_view(rules, current, archive, expected):
        return False, "GOVERNANCE_DASHBOARD.md 视图漂移"
    if SITE.read_text(encoding="utf-8") != render_html(rules, current, archive, expected):
        return False, "parity_dashboard.html 站点单页漂移"
    if snap["signature"] != expected["signature"]:
        return False, "baseline.json 稳定签名漂移"

    # 5 archive 不回改 + 冻结面零漂移
    core = archive_core(archive["metrics"], archive["sets"],
                        archive["freeze"], archive["signatures"])
    if archive["signature"] != stable_signature(core):
        return False, "archive 基线本体签名漂移（疑似回改）"
    snap_by_id = {x["id"]: x for x in snap["metrics"]}
    for m in rules["metric_catalog"]:
        if archive["metrics"][m["id"]] != snap_by_id[m["id"]]["baseline"]:
            return False, f"archive 基线值漂移：{m['id']}"
    want = rules["frozen_anchors"]
    if (current["freeze"]["version"] != want["version"]
            or current["freeze"]["types"] != want["types"]
            or current["freeze"]["fingerprint"] != want["fingerprint"]):
        return False, "冻结面 1.12.0 / 147 / bcfe4b9e5ea3e2c8 漂移"
    return True, "五重 PASS"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="T44 / S4 治理链基线 / dashboard 生成与幂等校验")
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--dry-run", action="store_true", help="只打印现读摘要，不写盘")
    g.add_argument("--apply", action="store_true", help="生成四件套（archive 已存在则不回改）")
    g.add_argument("--check", action="store_true", help="五重幂等校验（不写盘）")
    args = ap.parse_args(argv)

    if not RULES.exists():
        print(f"[gov] 唯一手写法源缺失：{RULES.relative_to(ROOT)} → rc 2")
        return 2
    try:
        rules = _j(RULES)
        cache = validate(rules)
        current = read_current(rules, cache)
    except (OSError, ValueError, KeyError, json.JSONDecodeError) as exc:
        print(f"[gov] 法源 / 现读失败：{exc} → rc 1")
        return 1

    if args.check:
        ok, why = check(rules, cache)
        print(f"[gov] --check {'PASS' if ok else 'FAIL'} · {why} · "
              f"metrics={len(rules['metric_catalog'])} · sets={len(rules['set_metrics'])} · "
              f"anchors={3 + len(rules['signature_anchors'])}")
        return 0 if ok else 1

    if args.dry_run or not args.apply:
        print(f"[gov] dry-run · metrics={len(current['metrics'])} · sets={len(current['sets'])} · "
              f"history={len(current['history'])} · freeze={current['freeze']}")
        for k, v in current["metrics"].items():
            print(f"  {k:<28} = {v}")
        return 0

    # --apply：archive 首轮写入后不回改
    if ARCHIVE.exists():
        archive = _j(ARCHIVE)
        first = False
    else:
        archive = archive_payload(rules, current)
        ARCHIVE.parent.mkdir(parents=True, exist_ok=True)
        ARCHIVE.write_text(json.dumps(archive, indent=2, ensure_ascii=False) + "\n",
                           encoding="utf-8")
        first = True

    snap = baseline_payload(rules, current, archive)
    BASELINE.write_text(json.dumps(snap, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    VIEW.parent.mkdir(parents=True, exist_ok=True)
    VIEW.write_text(render_view(rules, current, archive, snap), encoding="utf-8")
    SITE.write_text(render_html(rules, current, archive, snap), encoding="utf-8")
    rt = snap["ratchet"]
    print(f"[gov] --apply 完成 · metrics={len(snap['metrics'])} · anchors={len(snap['anchors'])} · "
          f"棘轮 {rt['passed']}/{rt['total']} PASS · archive={'首次写入' if first else '已存在不回改'} · "
          f"signature={snap['signature'][:16]} · view={VIEW.name} · site={SITE.name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
