# tests/test_perf.py
# 性能门禁测试（0.16.1）：冷启动 / 1000 行表格挂载
"""性能基准门禁 · 冷启动与表格两维。

三维度原本全在此模块（0.16.1）。T50-C 坑位 49 根治后，第 2 维
「组件实例化 ≤5ms/个」改由 **`scripts/check_perf.py` 分片子进程**承载：

* 实证（.workbuddy 探针 v1/v2）：Qt 6.12 / PySide6 单进程累计
  `QQmlComponent.create()` **≤117 次稳定绿、≥234 次必现 `0xC0000374` 堆损坏**，
  与 QT_QUICK_BACKEND / QSG_RHI_BACKEND / QSG_RENDER_LOOP / QT_QPA_PLATFORM /
  具体组件 / deleteLater 释放策略 / URL 复用全部无关（五配置 + 六模式对照）；
* 原第 2 维单进程「预热 117 + 计时 117 = 234 次」正好踩阈值 → 必崩；
* 且**父进程带 QGuiApplication 时 `subprocess.run` 阻塞等待子进程**也会
  触发次生堆损坏（崩溃帧 `subprocess.py:communicate/wait`）→ 分片调度必须放在
  **无 Qt 的 CLI 进程**（check_perf.py），pytest 侧不再起子进程。

本模块保留两个各仅 1 次 create() 的用例，预算 / 断言 / 计时口径零改动；
`pytest tests/` 全库与 `scripts/check_perf.py` 均由 conftest 收尾期硬退出兜底。
"""
import os
import time
from pathlib import Path

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import pytest
from PySide6.QtCore import QCoreApplication, QEvent, QUrl
from PySide6.QtGui import QGuiApplication
from PySide6.QtQml import QQmlComponent

ROOT = Path(__file__).resolve().parent.parent

BUDGET_COLD_START_MS = 800
BUDGET_TABLE_MOUNT_MS = 1700


def _dispose(obj, comp):
    """create() 产物用完即刻在事件循环内完成 C++ 析构（探针稳定态）。"""
    if obj is not None:
        obj.deleteLater()
    comp.deleteLater()
    QCoreApplication.sendPostedEvents(None, QEvent.DeferredDelete)


@pytest.fixture(scope="module", autouse=True)
def _teardown(qml_engine):
    yield
    import gc
    gc.collect()
    from conftest import close_alive
    close_alive()


@pytest.fixture(scope="module")
def engine(qml_engine):
    """复用 conftest 的会话级引擎（单引擎纪律，坑位 42）。"""
    return qml_engine


def _pump(seconds: float) -> None:
    import time as _t
    end = _t.perf_counter() + seconds
    while _t.perf_counter() < end:
        QGuiApplication.processEvents()
        _t.sleep(0.01)


# ══════════════════════════════════════════════════════════════
# 1. 冷启动
# ══════════════════════════════════════════════════════════════
def test_cold_start_gallery(engine):
    """画廊 main.qml 实例化 + 首屏布局稳定，≤ 800ms（0.16.0 基线 ~2.4s 系 QML 全量
    编译冷缓存；热缓存口径下的门禁 ≥ 800ms 视为回归）。"""
    t0 = time.perf_counter()
    comp = QQmlComponent(engine, QUrl.fromLocalFile(str(ROOT / "examples" / "gallery" / "main.qml")))
    win = comp.create()
    errs = [e.toString() for e in comp.errors()] if win is None else []
    _pump(0.2)
    elapsed = (time.perf_counter() - t0) * 1000
    _dispose(win, comp)
    assert win is not None, errs
    assert elapsed <= BUDGET_COLD_START_MS, \
        f"画廊冷启动 {elapsed:.0f}ms 超预算 {BUDGET_COLD_START_MS}ms"


# ══════════════════════════════════════════════════════════════
# 3. 1000 行表格
# ══════════════════════════════════════════════════════════════
def test_table_1000_rows_mount(engine):
    """1000 行 NovaTable 数据挂载 + 布局 ≤ 1700ms（100 帧预算的容许上限，
    挂载完成后交互帧工作 = 常数；虚拟滚动场景见 test_smoke 500 行用例）。"""
    code = """
import QtQuick
import Nova.Controls
Rectangle {
    id: host
    width: 800; height: 600
    property var dataRows: []
    NovaTable {
        id: tbl
        anchors.fill: parent
        columns: ["名称", "数量", "状态"]
        rows: host.dataRows
        rowsPerPage: 20
    }
    readonly property int rowCount: tbl.rows.length
}
"""
    comp = QQmlComponent(engine)
    comp.setData(code.encode("utf-8"), QUrl("qrc:/perf-table.qml"))
    host = comp.create()
    errs = [e.toString() for e in comp.errors()] if host is None else []
    assert host is not None, errs
    t0 = time.perf_counter()
    # 数据从 Python 侧构造（QVariantList；QML 函数调用在 wrapper 语境有
    # MetaFunction 求值歧义，坑位 45 姊妹）
    rows = [{"名称": f"行 {i}", "数量": i * 7 % 1000, "状态": "启用" if i % 2 else "停用"}
            for i in range(1000)]
    host.setProperty("dataRows", rows)
    _pump(0.3)
    elapsed = (time.perf_counter() - t0) * 1000
    n_rows = host.property("rowCount")
    _dispose(host, comp)
    assert n_rows == 1000
    assert elapsed <= BUDGET_TABLE_MOUNT_MS, \
        f"1000 行挂载 {elapsed:.0f}ms 超预算 {BUDGET_TABLE_MOUNT_MS}ms"
