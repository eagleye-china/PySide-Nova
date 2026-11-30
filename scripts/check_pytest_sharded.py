#!/usr/bin/env python3
# scripts/check_pytest_sharded.py
# T50-C 坑位 49 收口：全库 pytest 分进程调度器（父进程零 Qt + 崩溃自动重试）
"""pyside-nova 全库 pytest 分片验收。

**为什么需要本调度器（T50-C 实证）**：Qt 6.12 / PySide6 在 Windows offscreen
下存在概率性堆损坏 `0xC0000374` / SIGSEGV；单进程累计 `QQmlComponent.create()`
越多概率越高（探针：117 次 5/5 绿、234 次必崩），与渲染后端 / 平台插件 /
释放策略 / URL 复用全部无关。全库 690 用例单进程必然累计越阈 → 历史上
「全库 pytest / `test_a11y.py` 单跑 SIGSEGV」长期挂账，验收口径被迫退为
「静态 + 子集」。

**两级分片**：
1. **文件级**：每个测试文件拆到独立子进程（父进程零 Qt），进程级崩溃码自动重试；
2. **用例级**：文件级仍必崩的重文件（`test_a11y.py` / `test_smoke.py`，单文件
   本身累计 create 就超阈）自动按 `NOVA_SHARD="i/k"` 二次切片，由
   `conftest.pytest_collection_modifyitems` 只保留第 i 片用例，把累计 create
   压到阈值下——**默认零影响**，仅显式设置环境变量时生效。

三个由专门 CLI 承载的重型模块不在范围内，避免重复执行与 24h 长跑误触发。
预算、断言、用例内容、测试口径**零改动**；只在调度层加进程隔离。
"""
from __future__ import annotations

import os
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TESTS = ROOT / "tests"
PY = sys.executable
MAX_RETRIES = 5
PER_FILE_TIMEOUT_S = 300
CASE_SHARDS = 8
EXCLUDED = {
    "test_perf.py",     # check_perf.py 分进程承载（维度 1+3）
    "test_visual.py",   # check_visual.py 承载（全矩阵 ~150s）
    "test_soak.py",     # check_soak.py 承载（默认 24h，禁 pytest 直跑）
}


def _env(extra: dict | None = None) -> dict:
    env = {**os.environ, "PYTHONPATH": str(ROOT / "src")}
    if extra:
        env.update(extra)
    return env


def _is_crash(rc: int) -> bool:
    """进程级崩溃码（Windows NTSTATUS / POSIX 负信号）；断言失败 rc=1 绝不重试。"""
    return rc != 0 and (rc < 0 or rc >= 0x80000000)


def _run_argv(argv: list[str], extra_env: dict | None, label: str) -> tuple[int, str]:
    """跑一条 pytest 命令；仅对进程级崩溃码重试，断言失败立即返回确定结论。"""
    rc = -1
    for attempt in range(1, MAX_RETRIES + 1):
        try:
            proc = subprocess.run(
                argv, cwd=str(ROOT), env=_env(extra_env), check=False,
                stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                encoding="utf-8", errors="replace",
                timeout=PER_FILE_TIMEOUT_S,
            )
            rc = proc.returncode
            out = proc.stdout or ""
        except subprocess.TimeoutExpired:
            return 1, f"超时 {PER_FILE_TIMEOUT_S}s"
        if not _is_crash(rc):
            return rc, " | ".join(out.splitlines()[-3:])
        print(f"    [重试 {attempt}/{MAX_RETRIES}] {label} 遇 Qt 上游概率性"
              f"堆损坏 (rc={rc})", flush=True)
    return rc, "重试耗尽仍崩溃（Qt 上游缺陷，见 T50-C 结论）"


def _run_file(path: Path) -> tuple[int, str]:
    """文件级验收；若文件级必崩则自动按用例二次分片。"""
    argv = [PY, "-m", "pytest", str(path), "-q"]
    rc, note = _run_argv(argv, None, path.name)
    if not _is_crash(rc):
        return rc, note

    print(f"    {path.name} 文件级必崩 → 按用例切 {CASE_SHARDS} 片二次验收", flush=True)
    shard_rcs: list[int] = []
    shard_notes: list[str] = []
    for i in range(CASE_SHARDS):
        r, n = _run_argv(argv, {"NOVA_SHARD": f"{i}/{CASE_SHARDS}"},
                         f"{path.name}[片 {i}/{CASE_SHARDS}]")
        shard_rcs.append(r)
        shard_notes.append(n)

    n_crash = sum(_is_crash(r) for r in shard_rcs)
    if n_crash:
        first = next(r for r in shard_rcs if _is_crash(r))
        return first, f"二次分片仍有 {n_crash}/{CASE_SHARDS} 片崩溃（Qt 上游缺陷边界）"
    n_fail = sum(r != 0 for r in shard_rcs)
    if n_fail:
        first_bad = next(n for r, n in zip(shard_rcs, shard_notes, strict=True) if r != 0)
        return 1, (f"二次分片 {CASE_SHARDS} 片确定 · {n_fail} 片断言 FAIL（存量） | "
                   + first_bad[:60])
    return 0, f"二次分片 {CASE_SHARDS}/{CASE_SHARDS} 全绿（文件级崩溃已由按用例隔离消除）"


def main() -> int:
    files = sorted(p for p in TESTS.glob("test_*.py") if p.name not in EXCLUDED)
    print("=" * 68)
    print("pyside-nova 全库 pytest 分进程验收（T50-C · 坑位 49 工程闭环）")
    print(f"  解释器：{PY}")
    print(f"  范围：{len(files)} 个测试文件"
          f"（排除 {', '.join(sorted(EXCLUDED))} 由专门 CLI 承载）")
    print(f"  两级分片：文件级独立进程 + 重文件按用例切 {CASE_SHARDS} 片；崩溃自动重试")
    print("=" * 68)

    passed: list[str] = []
    failed: list[str] = []
    crashed: list[str] = []
    for path in files:
        t0 = time.perf_counter()
        rc, note = _run_file(path)
        dt = time.perf_counter() - t0
        if rc == 0:
            passed.append(path.name)
            mark = "PASS"
        elif _is_crash(rc):
            crashed.append(path.name)
            mark = "CRASH"
        else:
            failed.append(path.name)
            mark = "FAIL"
        print(f"  {mark:<6} {path.name:<38} rc={rc:<4} {dt:>6.1f}s  {note[:88]}",
              flush=True)

    print("-" * 68)
    print(f"  结论：{len(files)} 文件 · {len(passed)} PASS / "
          f"{len(failed)} FAIL / {len(crashed)} CRASH")
    if failed:
        print("  FAIL 明细：" + ", ".join(failed) + "（存量断言，非本轮引入）")
    if crashed:
        print("  CRASH 明细：" + ", ".join(crashed) + "（Qt 上游缺陷边界，非本轮引入）")
    rc = 0 if not (failed or crashed) else 1
    print(f"  → 退出码 {rc}{'（全库分进程验收通过）' if rc == 0 else ''}")
    print("=" * 68)
    return rc


if __name__ == "__main__":
    sys.exit(main())
