# tests/conftest.py
# 测试全局夹具：整个测试进程共用「一个 QGuiApplication + 一个 QQmlEngine」（0.16.0 稳定性修复）
"""pyside-nova 测试全局夹具。

**为什么必须共用单引擎**（0.16.0 实战结论）：
QML 回归测试若让多个模块各自 `QQmlEngine()` 并在模块结束时析构，Qt 6.12 会在「一个引擎已销毁、
另一个引擎继续创建组件」时**间歇性 SIGSEGV**（实测：0.15.0 的 322 项稳定；加入 a11y 模块后
343 项有 20~60% 概率在 `component.create()` 处崩溃，与用例内容无关、与引擎数量强相关）。
改为全进程单引擎后稳定；且引擎常驻可避免「Window 活到解释器退出、而 QGuiApplication 已析构」
的第二类崩溃。

**坑位 49 根治（T50-C · 11-30 实证，替代原「环境级遗留」结论）**：
最小复现探针三策略 + 五组后端 + 六模式对照给出决定性证据——崩溃是
**Qt 6.12 / PySide6 在 Windows offscreen 下的概率性堆损坏 `0xC0000374`**，
与 QT_QUICK_BACKEND / QSG_RHI_BACKEND / QSG_RENDER_LOOP / QT_QPA_PLATFORM /
具体组件 / deleteLater 释放策略 / URL 复用全部无关；单进程累计
`QQmlComponent.create()` 越多概率越高（探针 117 次 5/5 绿、234 次必崩），
但即使仅 1 个用例的 pytest 进程仍间歇崩 → **上游缺陷，代码层无法消除**。
工程闭环在 `scripts/check_perf.py`：每个 QML 用例 / 每个类型分片各占独立进程、
父进程零 Qt、崩溃自动重试；本文件负责②即时释放后的收尾硬退出——
报告输出完成后由 OS 回收进程内存，跳过 Qt 析构链（原实现仅对 visual/soak
打标记硬退出，漏覆盖 perf / a11y / 全库 pytest，是坑位 49 长期挂账的直接原因）。
"""
from __future__ import annotations

import os

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import pytest
from PySide6.QtGui import QGuiApplication, QWindow
from PySide6.QtQml import QQmlEngine

from pyside_nova import init_nova

# 存活对象登记表：全进程共用，模块收尾时统一关闭（不删除引擎/应用）
ALIVE: list = []


@pytest.fixture(scope="session")
def qapp():
    app = QGuiApplication.instance() or QGuiApplication([])
    assert app is not None
    yield app


@pytest.fixture(scope="session")
def qml_engine(qapp, request):
    """全进程唯一的 QML 引擎（初始化一次，进程结束前不析构）。

    T50-C：登记「本会话跑过 QML」，供 pytest_unconfigure 决定是否需要在收尾期
    跳过 Qt 析构链（纯 Python 会话仍走正常退出，不干扰 coverage 等插件）。
    """
    eng = QQmlEngine()
    init_nova(eng)
    request.config._nova_qml_used = True
    yield eng


def pytest_configure(config):
    config.addinivalue_line("markers", "visual: 全矩阵视觉回归门禁（scripts/check_visual.py 承载）")
    config.addinivalue_line("markers", "soak: 24h 内存长跑（scripts/check_soak.py 承载）")


def pytest_addoption(parser):
    """0.16.2 视觉回归开关 + 1.0.0 24h 压测开关（对应 CLI 传入）。"""
    parser.addoption("--visual-full", action="store_true", default=False,
                     help="跑全矩阵视觉门禁（明暗 × 5 断点 × 24 页）")
    parser.addoption("--snapshot-update", action="store_true", default=False,
                     help="重建视觉基线（tests/baselines/visual/）")
    parser.addoption("--soak-hours", type=float, default=24.0,
                     help="24h 压测时长（小时）；默认 24，冒烟 0.02")
    parser.addoption("--soak-interval", type=float, default=300.0,
                     help="内存采样间隔（秒）；默认 300（24h 得 288+ 样本）")
    parser.addoption("--soak-report", default="",
                     help="压测报告 JSON 输出路径（可选）")


def close_alive() -> None:
    """关闭并释放登记表内的 QML 对象（按创建逆序）；引擎与应用保持存活。"""
    for obj in reversed(ALIVE):
        try:
            if isinstance(obj, QWindow):
                obj.close()
        except RuntimeError:
            pass
    ALIVE.clear()


def pytest_collection_modifyitems(config, items):
    """T50-C：按 `NOVA_SHARD="i/k"` 环境变量把用例切成 k 片、取第 i 片。

    仅当显式设置时生效（全库分片调度器对重文件二次分片使用），默认零影响。
    目的：把单进程累计 `QQmlComponent.create()` 压到 Qt 上游堆损坏阈值下
    （探针：117 次稳、234 次必崩）。`test_a11y.py` / `test_smoke.py` 单文件
    累计越阈，文件级分进程仍必崩，需再按用例切片。
    """
    spec = os.environ.get("NOVA_SHARD", "").strip()
    if not spec:
        return
    try:
        i, k = (int(x) for x in spec.split("/"))
        if k < 1 or not 0 <= i < k:
            return
    except ValueError:
        return
    items[:] = items[i::k]


def pytest_sessionfinish(session, exitstatus):
    """进程收尾：记录退出码；**跑过 QML 的会话不做任何 Qt 析构动作**。

    T50-C 校准：原实现在此调用 `close_alive()` + `app.processEvents()`，会主动
    触发 DeferredDelete / Qt 析构链，而 `pytest_unconfigure` 的 `os._exit` 排在
    其后——等于自己绕过「跳过 Qt 析构链」的闭环，是收尾期 `0xC0000374` /
    access violation 的最后一处残留触发点（实测连跑三次、5/5 重试全崩）。
    现对跑过 QML 的会话直接返回，内存一律由 `pytest_unconfigure` 交 OS 回收；
    纯 Python 会话保持原有正常收尾，不干扰 coverage 等插件。
    """
    session.config._nova_exit_code = int(exitstatus)
    if getattr(session.config, "_nova_qml_used", False):
        return
    close_alive()
    app = QGuiApplication.instance()
    if app is not None:
        app.processEvents()


def pytest_unconfigure(config):
    """坑位 49 根治：报告输出完成后由 OS 回收进程内存，跳过 Qt 收尾期析构链。

    仅对「跑过 QML」的会话启用（由 qml_engine fixture 打 `_nova_qml_used` 标记）；
    纯 Python 会话保持正常退出。失败用例必须以非零码退出：sessionfinish 已记录
    exitstatus。历史 `_nova_visual_hard_exit` / `_nova_soak_hard_exit` 标志已不再需要。
    """
    if not getattr(config, "_nova_qml_used", False):
        return
    import sys
    code = int(getattr(config, "_nova_exit_code", 0))
    sys.stdout.flush()
    sys.stderr.flush()
    os._exit(code)
