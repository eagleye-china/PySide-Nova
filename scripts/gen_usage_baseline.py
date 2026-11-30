#!/usr/bin/env python3
# scripts/gen_usage_baseline.py
# Usage Parity 阶段一：抓取 Quasar 2.35.5 全 156 项文档的 Usage（用法）章节 → 机读法源缓存。
"""抓取 ``quasar.dev`` 每项（组件/指令/插件）文档的 ``## Usage`` 用法小节，落盘为
``upstream/cache/usage-2.35.5/<Name>.json`` + ``upstream/usage-manifest-2.35.5.json``。

**法源纪律**：
  - URL 唯一来源 = ``upstream/cache/api-2.35.5/*.json`` 的 ``meta.docsUrl``（156/156 覆盖，禁手写）。
  - 抓取对象 = ``<h2 id="usage">`` 之后、下一个同级 ``<h2>`` 之前的 ``<h3 id="...">`` 用法小节。
  - 每小节记录：id / 标题 / example 锚点列表 / 简短正文摘要（真实抓取，禁编造）。
  - 无 Usage 章节者如实记 ``usage_sections: []``（如部分插件无文档用法段），不伪造。
  - manifest 带 SHA256 签名，与 API manifest 的 pinned_version/signature 对齐。

用法::

    python scripts/gen_usage_baseline.py              # 抓取 + 落盘（联网）
    python scripts/gen_usage_baseline.py --check      # 校验 manifest 签名与文件哈希一致（离线）
    python scripts/gen_usage_baseline.py --limit N    # 只抓前 N 项（调试）

退出码：0 = 成功/一致；1 = 漂移/法源悬空；2 = 前置缺失。
"""
from __future__ import annotations

import argparse
import hashlib
import html as html_mod
import json
import re
import sys
import time
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PIN = "2.35.5"
API_CACHE = ROOT / "upstream" / "cache" / f"api-{PIN}"
API_MANIFEST = ROOT / "upstream" / f"manifest-{PIN}.json"
USAGE_CACHE = ROOT / "upstream" / "cache" / f"usage-{PIN}"
USAGE_MANIFEST = ROOT / "upstream" / f"usage-manifest-{PIN}.json"
BASE = "https://quasar.dev"
UA = "Mozilla/5.0 (compatible; NovaUsageParity/1.0; +https://quasar.dev)"


def _sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _doc_name(stem: str) -> str:
    return stem[:-5] if stem.endswith(".json") else stem


def _fetch(url: str, retries: int = 3) -> str:
    last = None
    for i in range(retries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=30) as resp:
                return resp.read().decode("utf-8", "replace")
        except Exception as e:  # noqa: BLE001 - 网络重试需吞异常
            last = e
            if i < retries - 1:
                time.sleep(1.5 * (i + 1))
    raise RuntimeError(f"fetch failed: {url} :: {last}")


# 只认 doc-heading 类的 h2 作为章节边界；example 卡片标题也是 <h2 class="doc-card-title">，须排除。
# 属性顺序不固定（id 可在 class 前或后），用两个lookahead在同一 tag 内匹配。
_H2_RE = re.compile(
    r'<h2(?=[^>]*class="[^"]*doc-heading[^"]*")(?=[^>]*id="([^"]*)")[^>]*>', re.I
)
_H3_RE = re.compile(r'<h3[^>]*id="([^"]*)"[^>]*>(.*?)</h3>', re.I | re.S)
_EX_RE = re.compile(r'id="(example--[^"]+)"')
_TAG_RE = re.compile(r"<[^>]+>")
_WS_RE = re.compile(r"\s+")


def _clean(s: str) -> str:
    s = _TAG_RE.sub(" ", s)
    s = html_mod.unescape(s)
    return _WS_RE.sub(" ", s).strip()


# doc-heading 类的 h2 完整 tag（用于抓分组标题）；example 卡片 h2 是 doc-card-title，天然排除
_H2_FULL_RE = re.compile(
    r'<h2(?=[^>]*class="[^"]*doc-heading[^"]*")[^>]*>(.*?)</h2>', re.I | re.S
)
_H2_ID_RE = re.compile(r'id="([^"]*)"', re.I)


def parse_usage(page: str) -> list[dict]:
    """抽取文档页全部用法小节。

    Quasar 页有两种结构，统一为「doc-heading <h2> 分组 → 其下 <h3> 用法单元」：
      - A 型（如 QBtn）：``<h2 id="usage">Usage</h2>`` 单分组 + 16 个 h3 小节；
      - B 型（如 QInput）：无 ``usage`` 大章，直接以 design/basic-features/... 等
        多个 doc-heading h2 为分组，其下 h3 才是具体用法。
    只认 ``class="doc-heading"`` 的 h2 作边界——``<h2 class="doc-card-title" id="example--...">``
    （示例卡片标题）与 ``QBtn API`` 卡片都不是 doc-heading，天然排除，零误纳。
    用法单元 = 每个 h3；若某分组内无 h3 但有 example，则该 h2 自身记为一个单元。
    """
    h2s = list(_H2_FULL_RE.finditer(page))
    sections: list[dict] = []
    for gi, g in enumerate(h2s):
        gtag = g.group(0)
        mid = _H2_ID_RE.search(gtag)
        gid = mid.group(1) if mid else ""
        gtitle = _clean(g.group(1))
        end = h2s[gi + 1].start() if gi + 1 < len(h2s) else len(page)
        segment = page[g.end():end]
        h3s = list(_H3_RE.finditer(segment))
        if h3s:
            for idx, h3 in enumerate(h3s):
                hend = h3s[idx + 1].start() if idx + 1 < len(h3s) else len(segment)
                body = segment[h3.end():hend]
                examples = sorted(set(_EX_RE.findall(body)))
                pre = body.split('id="example--')[0] if 'id="example--' in body else body
                sections.append({
                    "id": h3.group(1),
                    "title": _clean(h3.group(2)),
                    "group": gtitle,
                    "group_id": gid,
                    "examples": examples,
                    "example_count": len(examples),
                    "summary": _clean(pre)[:240],
                })
        else:
            examples = sorted(set(_EX_RE.findall(segment)))
            if examples:  # 无 h3、但分组自带示例 → h2 自身算一个用法单元
                sections.append({
                    "id": gid, "title": gtitle, "group": gtitle, "group_id": gid,
                    "examples": examples, "example_count": len(examples),
                    "summary": "",
                })
    return sections


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--limit", type=int, default=0)
    args = ap.parse_args()

    if not API_MANIFEST.is_file() or not API_CACHE.is_dir():
        print("前置缺失：API manifest/cache 不存在", file=sys.stderr)
        return 2
    api_man = json.loads(API_MANIFEST.read_text(encoding="utf-8"))

    if args.check:
        if not USAGE_MANIFEST.is_file():
            print("check 失败：usage manifest 不存在", file=sys.stderr)
            return 1
        man = json.loads(USAGE_MANIFEST.read_text(encoding="utf-8"))
        bad = []
        for f in man["files"]:
            p = USAGE_CACHE / f["file"]
            if not p.is_file() or _sha(p.read_bytes()) != f["sha256"]:
                bad.append(f["file"])
        sig_src = {k: v for k, v in man.items() if k not in ("signature", "generated_at")}
        sig_ok = _sha(json.dumps(sig_src, sort_keys=True, ensure_ascii=False).encode()) == man["signature"]
        if bad or not sig_ok:
            print(f"check 失败：hash 漂移 {len(bad)} / 签名 {'OK' if sig_ok else 'BAD'}", file=sys.stderr)
            return 1
        print(f"check PASS：{len(man['files'])} 文件 hash 一致 · 签名 {man['signature'][:16]}…")
        return 0

    USAGE_CACHE.mkdir(parents=True, exist_ok=True)
    stems = sorted(p.stem for p in API_CACHE.glob("*.json"))
    if args.limit:
        stems = stems[: args.limit]
    files_meta = []
    total_sections = total_examples = 0
    no_usage = []
    for i, stem in enumerate(stems, 1):
        name = _doc_name(stem)
        api = json.loads((API_CACHE / f"{stem}.json").read_text(encoding="utf-8"))
        url = (api.get("meta") or {}).get("docsUrl", "")
        if not url:
            print(f"[{i}/{len(stems)}] {name}: 无 docsUrl，跳过", flush=True)
            continue
        full_url = url if url.startswith("http") else BASE + url
        try:
            page = _fetch(full_url)
            sections = parse_usage(page)
        except Exception as e:  # noqa: BLE001
            print(f"[{i}/{len(stems)}] {name}: 抓取失败 {e}", flush=True)
            sections = []
        if not sections:
            no_usage.append(name)
        doc = {
            "name": name,
            "docs_url": full_url,
            "pinned_version": PIN,
            "upstream_type": "component",
            "usage_sections": sections,
            "section_count": len(sections),
            "example_total": sum(s["example_count"] for s in sections),
        }
        # upstream_type 以 API manifest 为准
        for e in api_man["entries"]:
            if e["name"] == f"{stem}.json":
                doc["upstream_type"] = e["upstream_type"]
                break
        raw = (json.dumps(doc, sort_keys=True, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
        (USAGE_CACHE / f"{stem}.json").write_bytes(raw)
        files_meta.append({"file": f"{stem}.json", "sha256": _sha(raw),
                           "sections": doc["section_count"], "examples": doc["example_total"]})
        total_sections += doc["section_count"]
        total_examples += doc["example_total"]
        print(f"[{i}/{len(stems)}] {name:<24} 用法 {doc['section_count']:>2} · 示例 {doc['example_total']:>2}", flush=True)

    man = {
        "schema": "nova-usage-baseline/1",
        "pinned_version": PIN,
        "source": "https://quasar.dev (docs pages, Usage sections)",
        "api_manifest_signature": api_man["signature"],
        "license_note": "Inspired by Quasar (MIT). Usage section titles/anchors + summaries only, no source code copied.",
        "totals": {"items": len(files_meta), "sections": total_sections,
                   "examples": total_examples, "no_usage_items": len(no_usage)},
        "no_usage_items": sorted(no_usage),
        "files": files_meta,
        "generated_at": datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds"),
    }
    # 稳定签名：排除 signature / generated_at（与 --check 同口径，保证可复现）
    stable = {k: v for k, v in man.items() if k not in ("signature", "generated_at")}
    man["signature"] = _sha(json.dumps(stable, sort_keys=True, ensure_ascii=False).encode())
    USAGE_MANIFEST.write_text(json.dumps(man, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"\n完成：{len(files_meta)} 项 · {total_sections} 用法小节 · {total_examples} 示例 · 无 Usage {len(no_usage)}")
    print(f"manifest 签名 {man['signature'][:16]}…")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
