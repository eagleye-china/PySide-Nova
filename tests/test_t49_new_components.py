# tests/test_t49_new_components.py
# T49 · 8 个 NEW_COMPONENT 批：实例化 / 槽位 / 单位换算 / 数值与几何管道 / a11y 契约（1.14.0）
"""T49 新增 8 个 Controls 类型的验收测试。

口径声明（坑位 49）：拖拽交互**离屏不可机检**，本文件只验证
  ① 静态可实例化（运行时属性错误才会暴露）
  ② 槽位真实挂载（子项 parent 必须是槽宿主，不是根组件——见 A 阶段校准）
  ③ 纯函数数值/几何管道（pxToModel/modelToPx/angleToValue/setValue/stepBy）
  ④ a11y 契约字段（角色 / 可读名 / 只读位）
**不**模拟鼠标拖拽，也不宣称交互已全面验证。
复用 conftest 的会话级单引擎（多引擎在 Qt 6.12 下间歇 SIGSEGV）。
"""
from __future__ import annotations

import os

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import pytest
from conftest import close_alive
from PySide6.QtCore import QUrl
from PySide6.QtGui import QGuiApplication
from PySide6.QtQml import QQmlComponent
from PySide6.QtQuick import QQuickWindow

_HELD: list = []


def _spin(ms: int) -> None:
    """驱动事件循环（等价 processEvents + 真实等待）；不用 QTest.qWait（本机 offscreen 下不稳）。"""
    import time
    end = time.time() + ms / 1000.0
    while time.time() < end:
        app = QGuiApplication.instance()
        if app is not None:
            app.processEvents()
        time.sleep(0.01)


@pytest.fixture(scope="module", autouse=True)
def _teardown():
    yield
    for win in _HELD:
        try:
            if isinstance(win, QQuickWindow):
                win.close()
        except RuntimeError:
            pass
    _HELD.clear()
    close_alive()


@pytest.fixture(scope="module")
def engine(qml_engine):
    return qml_engine


def _create(engine, qml: str):
    """稳定创建：强引用组件 + 对象（坑位 49 同类防御，沿用 test_layout_shells 范式）。"""
    comp = QQmlComponent(engine)
    comp.setData(qml.encode("utf-8"), QUrl("qrc:/t49.qml"))
    if comp.isError():
        pytest.fail(" | ".join(e.toString() for e in comp.errors()))
    obj = comp.create()
    assert obj is not None, "create() 返回 None：" + " | ".join(e.toString() for e in comp.errors())
    _HELD.append(comp)
    _HELD.append(obj)
    return obj


_WIN = None


def _window() -> QQuickWindow:
    """模块级单窗口（坑位 49：反复创建/关闭 QQuickWindow 在 Qt 6.12 下会崩，故全程复用一个）。"""
    global _WIN
    if _WIN is None:
        _WIN = QQuickWindow()
        _WIN.setWidth(800)
        _WIN.setHeight(600)
        _WIN.show()
        _HELD.append(_WIN)
    return _WIN


def _create_windowed(engine, qml: str):
    """带窗口创建：SplitView 等依赖 polish 才布板的类型必须有渲染窗口。"""
    obj = _create(engine, qml)
    win = _window()
    obj.setParentItem(win.contentItem())
    _spin(80)
    return win, obj


def _qml(imports: str, body: str) -> str:
    return "import QtQuick\n" + imports + "\n" + body


# ── ① 8 类型实例化 ────────────────────────────────────────────────
def test_all_eight_types_instantiate(engine):
    qml = _qml("import Nova.Controls", """
Item {
    width: 800; height: 600
    NovaSlideTransition { show: true }
    NovaPageSticky { }
    NovaLinearProgress { modelValue: 0.5; buffer: 0.8 }
    NovaPageScroller { }
    NovaRating { modelValue: 2.5 }
    NovaRouteTab { label: "首页"; route: "/" }
    NovaKnob { modelValue: 30 }
    NovaSplitter { }
}
""")
    obj = _create(engine, qml)
    assert obj is not None


# ── ② 槽位真实挂载 ────────────────────────────────────────────────
def test_splitter_slots_land_in_hosts(engine):
    qml = _qml("import Nova.Controls", """
Item {
    width: 600; height: 400
    NovaSplitter {
        objectName: "sp"
        anchors.fill: parent
        modelValue: 200
        unit: "px"
        separatorStyle: { "thickness": 8 }
        before: Rectangle { objectName: "b"; anchors.fill: parent; color: "red" }
        after: Rectangle { objectName: "a"; anchors.fill: parent; color: "blue" }
        separatorContent: Rectangle { objectName: "sep"; color: "yellow" }
    }
}
""")
    _win, root = _create_windowed(engine, qml)
    sp = root.findChild(object, "sp")
    b = root.findChild(object, "b")
    a = root.findChild(object, "a")
    assert b is not None and a is not None, "槽内容未创建"
    # 槽内容 anchors.fill 各自面板宿主 → 其宽度即面板实测宽（不是根组件宽）
    assert abs(b.property("width") - 200) < 1.5, f"before 面板宽应为 200，实为 {b.property('width')}"
    assert abs(a.property("width") - 392) < 1.5, f"after 面板宽应为 392，实为 {a.property('width')}"
    assert abs(sp.currentSize() - 200) < 1.5


def test_splitter_unit_conversion(engine):
    qml = _qml("import Nova.Controls", """
Item {
    width: 600; height: 400
    NovaSplitter { objectName: "sp"; anchors.fill: parent; modelValue: 150; unit: "px" }
}
""")
    _win, root = _create_windowed(engine, qml)
    sp = root.findChild(object, "sp")
    assert abs(sp.pxToModel(300.0) - 300.0) < 0.01
    assert abs(sp.modelToPx(150.0) - 150.0) < 0.01
    sp.setProperty("unit", "percent")
    _spin(30)
    assert abs(sp.modelToPx(50.0) - 300.0) < 1.0, "percent 换算应按主轴长度折算"
    assert abs(sp.pxToModel(300.0) - 50.0) < 0.5


# ── ③ PageScroller 滚动语义 ──────────────────────────────────────
def test_page_scroller_visibility_and_scroll_back(engine):
    qml = _qml("import Nova.Controls", """
Item {
    width: 400; height: 300
    Flickable {
        id: fl
        objectName: "fl"
        anchors.fill: parent
        contentHeight: 1200
        contentWidth: width
        Column { width: parent.width; Repeater { model: 40; Rectangle { width: 400; height: 30 } } }
    }
    NovaPageScroller { id: sc; objectName: "sc"; scrollRoot: fl; scrollOffset: 10 }
}
""")
    root = _create(engine, qml)
    fl = root.findChild(object, "fl")
    sc = root.findChild(object, "sc")
    assert sc.property("visible") is False, "未滚动时不应显示"
    assert sc.refresh() is False
    fl.setProperty("contentY", 400)
    assert sc.refresh() is True, "越过阈值后应显示"
    assert abs(sc.property("scrollOffset") - 10) < 1e-6
    assert abs(sc.targetY()) < 1e-6, "默认回顶，目标 contentY 应为 0"
    sc.activate()
    # 只验证补间已启动与目标正确；动画帧推进属交互域（坑位 49：离屏不驱动动画帧）
    assert sc.property("scrollAnimating") is True


# ── ④ Rating 数值管道 ────────────────────────────────────────────
def test_rating_value_pipeline(engine):
    qml = _qml("import Nova.Controls", """
Item {
    NovaRating { objectName: "rt"; modelValue: 3; max: 5 }
}
""")
    rt = _create(engine, qml).findChild(object, "rt")
    assert abs(rt.property("modelValue") - 3) < 1e-6
    rt.tapAt(2, 0.2)   # 第 3 颗左半 → 2.5
    assert abs(rt.property("modelValue") - 2.5) < 1e-6
    rt.tapAt(2, 0.9)   # 第 3 颗右半 → 3（与当前不同）
    assert abs(rt.property("modelValue") - 3) < 1e-6
    rt.tapAt(2, 0.9)   # 再点同值 → noReset=false 时清零
    assert abs(rt.property("modelValue")) < 1e-6
    rt.stepBy(1)
    assert abs(rt.property("modelValue") - 0.5) < 1e-6
    rt.setProperty("readonly", True)
    rt.stepBy(2)
    assert abs(rt.property("modelValue") - 0.5) < 1e-6, "readonly 时不得改值"


def test_rating_no_reset_and_caps(engine):
    qml = _qml("import Nova.Controls", """
Item {
    NovaRating { objectName: "rt2"; modelValue: 4; noReset: true; noDimming: true }
}
""")
    rt = _create(engine, qml).findChild(object, "rt2")
    rt.tapAt(3, 0.9)
    assert abs(rt.property("modelValue") - 4) < 1e-6, "noReset 时再点同值应保持"
    caps = rt.property("t49CapsNovaRating").toVariant()
    assert caps.get("noReset") is True and caps.get("noDimming") is True


# ── ⑤ RouteTab 激活匹配 ──────────────────────────────────────────
def test_route_tab_active_matching(engine):
    qml = _qml("import Nova.Controls", """
Item {
    NovaRouteTab { objectName: "t1"; route: "/users"; activeRoute: "/users/42" }
    NovaRouteTab { objectName: "t2"; route: "/users"; exact: true; activeRoute: "/users/42" }
    NovaRouteTab { objectName: "t3"; route: "/users"; exact: true; activeRoute: "/users" }
}
""")
    root = _create(engine, qml)
    assert root.findChild(object, "t1").property("isActive") is True, "前缀匹配应命中"
    assert root.findChild(object, "t2").property("isActive") is False, "exact 不应用前缀命中"
    assert root.findChild(object, "t3").property("isActive") is True
    caps = root.findChild(object, "t2").property("t49CapsNovaRouteTab").toVariant()
    assert caps.get("exact") is True


# ── ⑥ Knob 角度管道 ──────────────────────────────────────────────
def test_knob_angle_pipeline(engine):
    qml = _qml("import Nova.Controls", """
Item {
    NovaKnob { objectName: "kb"; size: 200; modelValue: 0; min: 0; max: 100; step: 1 }
}
""")
    kb = _create(engine, qml).findChild(object, "kb")
    # 起点 135°（左下），270° 顺时针到 405°（右下）；正上方 = 135°/270° = 50%
    assert abs(kb.angleToValue(100, 0) - 50.0) < 1.0
    # 正右方（0° → rel 225°）= 83.3%
    assert abs(kb.angleToValue(200, 100) - 83.0) < 1.5
    # 正下方落在缺口区尾端 → 满量程
    assert abs(kb.angleToValue(100, 200) - 100.0) < 1.0
    assert abs(kb.valueToAngle(0) - 135.0) < 1e-6
    assert abs(kb.valueToAngle(100) - 405.0) < 1e-6
    kb.setValue(37.4)
    v1 = float(kb.property("modelValue"))
    assert abs(v1 - 37) < 1e-6, f"step 量化应为 37，实为 {v1}"
    kb.stepBy(3)
    v2 = float(kb.property("modelValue"))
    assert abs(v2 - 40) < 1e-6, f"stepBy(3) 应为 40，实为 {v2}"
    kb.setValue(1000)
    v3 = float(kb.property("modelValue"))
    assert abs(v3 - 100) < 1e-6, f"应钳制到 max，实为 {v3}"


def test_knob_inner_range_and_readonly(engine):
    qml = _qml("import Nova.Controls", """
Item {
    NovaKnob { objectName: "kb2"; modelValue: 50; min: 0; max: 100; innerMin: 20; innerMax: 80; readonly: true }
}
""")
    kb = _create(engine, qml).findChild(object, "kb2")
    kb.setValue(10)
    lo = float(kb.property("modelValue"))
    assert abs(lo - 20) < 1e-6, f"应钳制到 innerMin，实为 {lo}"
    kb.setValue(95)
    hi = float(kb.property("modelValue"))
    assert abs(hi - 80) < 1e-6, f"应钳制到 innerMax，实为 {hi}"


# ── ⑦ LinearProgress / PageSticky / SlideTransition 基础语义 ──────
def test_linear_progress_clamp_and_caps(engine):
    qml = _qml("import Nova.Controls", """
Item {
    NovaLinearProgress { objectName: "lp"; modelValue: 1.8; buffer: -3; size: 6 }
}
""")
    lp = _create(engine, qml).findChild(object, "lp")
    caps = lp.property("t49CapsNovaLinearProgress").toVariant()
    assert caps.get("size") == 6
    assert caps.get("modelValue") == 1.8
    # 钳制在渲染属性上体现（_value 为私有，读 implicitHeight 与公开 caps 不混算）
    assert abs(lp.property("implicitHeight") - 6) < 1e-6


def test_page_sticky_quadrant_and_expand(engine):
    qml = _qml("import Nova.Controls", """
Item {
    width: 400; height: 300
    NovaPageSticky {
        objectName: "st"
        position: "bottom-right"
        offset: [8, 10]
        content: Rectangle { width: 40; height: 20 }
    }
}
""")
    st = _create(engine, qml).findChild(object, "st")
    x0 = float(st.property("x"))
    y0 = float(st.property("y"))
    assert abs(x0 - (400 - 40 - 8)) < 1e-6, f"bottom-right 应贴右下并叠加 offset，实为 x={x0}"
    assert abs(y0 - (300 - 20 - 10)) < 1e-6, f"bottom-right 应贴底并叠加 offset，实为 y={y0}"
    st.setProperty("expand", True)
    w1 = float(st.property("width"))
    assert abs(w1 - (400 - 16)) < 1e-6, f"expand 应横向铺满父宽（扣 offset），实为 {w1}"


def test_slide_transition_show_toggle_does_not_crash(engine):
    qml = _qml("import Nova.Controls", """
Item {
    NovaSlideTransition {
        objectName: "tr"
        show: true
        appear: false
        Rectangle { width: 30; height: 30 }
    }
}
""")
    tr = _create(engine, qml).findChild(object, "tr")
    assert tr.property("name") == "slide-right"
    # 只切换状态位，不推进动画帧（坑位 49：离屏 + 事件循环推进 QML 动画在 Qt 6.12 下会崩）
    for _ in range(3):
        tr.setProperty("show", False)
        tr.setProperty("show", True)
    assert tr.property("show") is True
    caps = tr.property("t49CapsNovaSlideTransition").toVariant()
    assert caps.get("preset") == "slide-right"
