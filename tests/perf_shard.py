# tests/perf_shard.py
# 坑位 49 根治（T50-C）：组件实例化预算的分片子进程载体
"""在**独立、干净引擎**中只测一个类型分片，跑完正常退出。

实证（.workbuddy 探针 v2，11-30）：Qt 6.12 / PySide6 单进程累计
QQmlComponent.create() ≤117 次稳定绿，≥234 次必现 `0xC0000374` / SIGSEGV；
与 QT_QUICK_BACKEND / QSG_RHI_BACKEND / QSG_RENDER_LOOP / QT_QPA_PLATFORM /
具体组件 / deleteLater 释放策略 / URL 复用均无关（五配置 + 六模式对照）。
故把 117 个类型交错分片到 N 个独立进程，片内两遍（预热 + 计时）累计
约 2×(117/N) 次 create，远低于阈值；结果写 JSON 交父进程汇总判定。

本脚本不作为 pytest 用例收集（文件名不以 test_ 开头）。
用法：python tests/perf_shard.py <shard> <nshards> <out.json>
"""
from __future__ import annotations

import json
import os
import sys
import time
from pathlib import Path

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from PySide6.QtCore import QCoreApplication, QEvent, QUrl
from PySide6.QtGui import QGuiApplication
from PySide6.QtQml import QQmlComponent, QQmlEngine

from pyside_nova import init_nova


def exported_types() -> list[tuple[str, str]]:
    """qmldir 3 列口径；与 test_perf.py::_exported_types() 完全一致。"""
    out = []
    for mod in ("Controls", "Behaviors", "Services", "Design"):
        qmldir = ROOT / "src" / "pyside_nova" / "qml" / "Nova" / mod / "qmldir"
        for raw in qmldir.read_text(encoding="utf-8").splitlines():
            line = raw.strip()
            if not line or line.startswith(("#", "//")):
                continue
            parts = line.split()
            if len(parts) == 3 and parts[0] not in ("singleton", "internal", "module"):
                out.append((mod, parts[0]))
    return out


def _dispose(obj, comp) -> None:
    """用完即在事件循环内完成 C++ 析构（对齐探针稳定态）。"""
    if obj is not None:
        obj.deleteLater()
    comp.deleteLater()
    QCoreApplication.sendPostedEvents(None, QEvent.DeferredDelete)


def main() -> int:
    shard = int(sys.argv[1])
    nshards = int(sys.argv[2])
    out_path = Path(sys.argv[3])

    app = QGuiApplication([])  # noqa: F841 - 必须保持强引用至进程结束
    eng = QQmlEngine()
    init_nova(eng)

    # 服务单例热身（坑位 48 纪律）；不释放，与探针稳定态一致
    warm = QQmlComponent(eng)
    warm.setData(
        b"import QtQuick\nimport Nova.Services\n"
        b"QtObject { property color c: NovaTheme.primary; property bool r: NovaI18n.isRtl }",
        QUrl("qrc:/shard-warm.qml"))
    warm.create()

    types = exported_types()[shard::nshards]
    results = []

    # 第一遍：预热（QML 编译入缓存），片内共享引擎
    for mod, name in types:
        code = f"import QtQuick\nimport Nova.{mod}\n{name} {{ }}"
        pre = QQmlComponent(eng)
        pre.setData(code.encode("utf-8"), QUrl(f"qrc:/shard-warm-{name}.qml"))
        obj = pre.create()
        _dispose(obj, pre)

    # 第二遍：计时（dt 只测 create() 本身，口径与 test_perf.py 原实现一致）
    for mod, name in types:
        code = f"import QtQuick\nimport Nova.{mod}\n{name} {{ }}"
        comp = QQmlComponent(eng)
        comp.setData(code.encode("utf-8"), QUrl(f"qrc:/shard-{name}.qml"))
        t0 = time.perf_counter()
        obj = comp.create()
        dt = (time.perf_counter() - t0) * 1000
        errs = [] if obj is not None else [e.toString() for e in comp.errors()]
        results.append({"name": name, "dt": dt, "ok": obj is not None, "errors": errs})
        _dispose(obj, comp)

    out_path.write_text(json.dumps(results, ensure_ascii=False), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
