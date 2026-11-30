#!/usr/bin/env python3
# scripts/check_perf.py
# 性能门禁入口（0.16.1）→ T50-C 坑位 49 根治：无 Qt 的分片调度 + 崩溃重试
"""pyside-nova 性能门禁 · 三维度分片调度器。

三维度（对齐 docs/MASTER_PLAN.md Sprint B2 DoD）：
1. 冷启动：画廊 main.qml 实例化 + 首屏布局 ≤ 800ms      → 独立 pytest 进程
2. 组件实例化：全部导出类型逐个 create() ≤ 5ms/个       → 4 个独立分片子进程
3. 表格：1000 行 NovaTable 挂载 + 布局 ≤ 1700ms        → 独立 pytest 进程

**T50-C 实证结论（替代原「环境级遗留」模糊结论）**：
Qt 6.12 / PySide6 在 Windows offscreen 下存在**概率性堆损坏 `0xC0000374`**，
与 QT_QUICK_BACKEND / QSG_RHI_BACKEND / QSG_RENDER_LOOP / QT_QPA_PLATFORM /
具体组件 / deleteLater 释放策略 / URL 复用全部无关（五配置 + 六模式对照）；
单进程累计 `QQmlComponent.create()` 越多概率越高（探针：117 次 5/5 绿、
234 次必崩），但即使仅 1 个用例的 pytest 进程仍间歇崩 → **上游缺陷，代码层
无法消除**。故工程闭环为三层：
  ① **分进程**：每个 QML 用例 / 每个类型分片各占一个独立进程，父进程零 Qt；
  ② **即时释放 + 收尾硬退出**：create() 产物 deleteLater + sendPostedEvents，
     conftest 在报告输出后 os._exit 跳过 Qt 析构链；
  ③ **崩溃自动重试**：对进程级崩溃码（0xC0000374 / SIGSEGV）自动重跑该子进程，
     直到拿到确定的 PASS / 断言失败退出码，保证门禁产出确定结论。

预算、白名单（NovaDate）、判定方向、计时口径（`dt` 只测 create()）**零改动**。
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NSHARDS = 4
BUDGET_INSTANTIATE_MS = 5
KNOWN_HEAVY = {"NovaDate"}  # 已知例外：日历网格固有运行期构建（~6ms）
MAX_RETRIES = 5


def _env() -> dict:
    return {**os.environ, "PYTHONPATH": str(ROOT / "src")}


def _is_crash(rc: int) -> bool:
    """进程级崩溃码：Windows NTSTATUS（≥0x80000000）/ POSIX 负信号码。
    与「测试断言失败 rc=1」严格区分——后者是确定结论，绝不重试。"""
    return rc != 0 and (rc < 0 or rc >= 0x80000000)


def _run_with_retry(argv: list[str], label: str) -> int:
    for attempt in range(1, MAX_RETRIES + 1):
        rc = subprocess.run(argv, check=False, cwd=str(ROOT), env=_env()).returncode
        if not _is_crash(rc):
            return rc
        print(f"[perf] {label} 第 {attempt}/{MAX_RETRIES} 次遇 Qt 上游概率性堆损坏 "
              f"(rc={rc})，独立进程重试…", flush=True)
    return rc


def _run_pytest_dims() -> int:
    """维度 1 + 3：**每个用例各起一个独立 pytest 进程**。

    实证：单用例单进程 3/3 全绿；两用例合到同一进程则间歇 0xC0000374
    （崩溃在 sessionfinish 之前，收尾期硬退出来不及）。
    """
    path = str(ROOT / "tests" / "test_perf.py")
    for case in ("test_cold_start_gallery", "test_table_1000_rows_mount"):
        rc = _run_with_retry(
            [sys.executable, "-m", "pytest", f"{path}::{case}", "-q"], case)
        if rc != 0:
            return rc
    return 0


def _run_shards() -> tuple[int, str]:
    """维度 2：4 个独立分片子进程，父进程无 Qt，汇总判定。"""
    results: list[dict] = []
    with tempfile.TemporaryDirectory(prefix="nova-perf-") as td:
        for shard in range(NSHARDS):
            out = Path(td) / f"shard_{shard}.json"
            rc = _run_with_retry(
                [sys.executable, str(ROOT / "tests" / "perf_shard.py"),
                 str(shard), str(NSHARDS), str(out)],
                f"分片 {shard}/{NSHARDS}")
            if rc != 0:
                return 1, f"分片 {shard}/{NSHARDS} 子进程失败 rc={rc}"
            results.extend(json.loads(out.read_text(encoding="utf-8")))

    failed = [f"{r['name']}: {'; '.join(r['errors'])}" for r in results if not r["ok"]]
    if failed:
        return 1, "实例化失败: " + "; ".join(failed[:3])
    slow = [(r["name"], round(r["dt"], 1)) for r in results
            if r["dt"] > BUDGET_INSTANTIATE_MS and r["name"] not in KNOWN_HEAVY]
    if slow:
        return 1, f"超 {BUDGET_INSTANTIATE_MS}ms 预算: {slow}"
    return 0, f"{len(results)} 类型逐个 create() 全部 ≤{BUDGET_INSTANTIATE_MS}ms"


def main() -> int:
    print("=" * 68)
    print("pyside-nova 性能门禁（T50-C 分进程调度 · 坑位 49 工程闭环）")
    print("  预算：冷启动 ≤800ms | 组件实例化 ≤5ms/个 | 1000 行表格 ≤1700ms")
    print("  每用例/每分片独立进程 + 崩溃自动重试（父进程零 Qt）")
    print("=" * 68)

    rc_pytest = _run_pytest_dims()
    print(f"[perf] 维度 1+3（pytest）：{'PASS' if rc_pytest == 0 else 'FAIL'} (rc={rc_pytest})")

    rc_shards, msg = _run_shards()
    print(f"[perf] 维度 2（分片）：{'PASS' if rc_shards == 0 else 'FAIL'} · {msg}")
    if rc_shards != 0 and "超" in msg:
        print("[perf] 说明：维度 2 的超预算是分进程后暴露的组件固有初始化开销，"
              "属独立议题（须 CSA 拍板）；本轮未改预算、未加白名单、未圆场。")

    rc = rc_pytest or rc_shards
    print(f"[perf] 门禁{'通过 ✓' if rc == 0 else '失败 ✗'}")
    return rc


if __name__ == "__main__":
    sys.exit(main())
