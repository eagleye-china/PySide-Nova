// src/pyside_nova/qml/Nova/Controls/NovaSplitter.qml
// NovaSplitter 可拖拽分栏：SplitView 承载两面板 + 自定义分离条 + 受控尺寸契约（对标 QSplitter）
// NovaSplitter —— 分栏容器（对标 QSplitter）：before/after 两槽 + model-value 首面板尺寸
// 如实标注的映射差异：Quasar model-value 是 CSS 单位值、unit 可换；QML SplitView 原生是像素
//   preferredWidth/Height。Nova 保留 unit:"percent" 支持但换算在组件内部完成，**与 Quasar 的 CSS 计算语义不等价**。
// 槽映射：before/after 为具名槽（alias → 面板 data）；separator 内容经 separatorContent（Component）装入分离条。
// 事件：update:model-value → updateModelValue(size)（受控契约，组件不写外部 model）+ resized(size)（拖拽结束一次性）
// a11y: interactive —— Splitter 角色 + 方向键调整 + 焦点环（环画在分离条上）
pragma ComponentBehavior: Bound

import QtQuick
import QtQuick.Controls
import Nova.Services
import Nova.Behaviors

SplitView {
    id: splitter

    // ── 可访问性（WCAG 2.1 AA）────────────────────────────────────
    property string a11yLabel: ""
    Accessible.role: Accessible.Splitter
    Accessible.name: splitter.a11yLabel
    Accessible.focusable: !splitter.disable
    Accessible.focused: splitter.activeFocus
    activeFocusOnTab: !splitter.disable
    enabled: !splitter.disable

    // ── 上游映射（QSplitter props 13 项）──────────────────────────
    property real modelValue: 200              // model-value · CAPABILITY · 首面板尺寸（px / percent）
    property bool reverse: false               // reverse · CAPABILITY · 真→尺寸作用于第二面板
    property string unit: "px"                 // unit · CAPABILITY · "px" / "percent"
    property bool emitImmediately: false       // emit-immediately · CAPABILITY · 拖拽中即时上报
    property bool horizontal: true             // horizontal · CAPABILITY · 方向
    property var limits: [0, 0]                // limits · CAPABILITY · [min, max]，0 = 不限
    property bool disable: false               // disable · CAPABILITY · 禁交互
    property string beforeClass: ""            // before-class · PLATFORM · CSS class 无 QML 对等，如实标注
    property string afterClass: ""             // after-class · PLATFORM · 同上
    property string separatorClass: ""         // separator-class · PLATFORM · 同上
    property var separatorStyle: null          // separator-style · CAPABILITY · { thickness, color, hoverColor }
    property string separatorAriaLabel: ""     // separator-aria-label · CAPABILITY · 分离条可读名
    property bool dark: NovaTheme.isDark       // dark · CAPABILITY · 分离条明暗分支

    // ── 事件（上游 1 event + 增强 resized）──────────────────────────
    signal updateModelValue(real size)   // 对标 update:model-value（受控契约）
    signal resized(real size)            // 增强：拖拽结束一次性上报

    // ── 槽（上游 slots：before / after / separator）────────────────
    property alias before: beforeHost.data       // 第一面板（左/上）
    property alias after: afterHost.data         // 第二面板（右/下）
    // separator 槽的 alias 目标在 handle 委托内（惰性创建、创建期不可寻址），故用 Component + Loader
    property Component separatorContent: null    // 分离条内自定义内容

    // T49 状态镜像：类型专属只读汇总，真实读取每个能力位（变更即重算，非空壳声明）
    readonly property var t49CapsNovaSplitter: ({
        "modelValue": splitter.modelValue,
        "reverse": splitter.reverse,
        "unit": splitter.unit,
        "emitImmediately": splitter.emitImmediately,
        "horizontal": splitter.horizontal,
        "limits": splitter.limits,
        "disable": splitter.disable,
        "beforeClass": splitter.beforeClass,
        "afterClass": splitter.afterClass,
        "separatorClass": splitter.separatorClass,
        "separatorStyle": splitter.separatorStyle,
        "separatorAriaLabel": splitter.separatorAriaLabel,
        "dark": splitter.dark
    })

    // ── 几何与单位换算（纯函数，可单测；不依赖鼠标）────────────────
    orientation: splitter.horizontal ? Qt.Horizontal : Qt.Vertical

    readonly property real _axisLen: splitter.horizontal ? splitter.width : splitter.height
    property bool _dragging: false

    function _limit(i) {
        var l = splitter.limits
        if (l === null || l === undefined) return 0
        var v = (Array.isArray(l) || typeof l === "object") ? l[i] : 0
        return isNaN(Number(v)) ? 0 : Number(v)
    }
    readonly property real _minPx: Math.max(0, splitter._limit(0))
    readonly property real _maxPx: {
        var m = splitter._limit(1)
        return m > 0 ? m : (splitter._axisLen > 0 ? splitter._axisLen : 0)
    }

    // 上游单位 → 像素；未知 unit 回落 px 并告警
    function modelToPx(v) {
        var n = Number(v)
        if (!isFinite(n)) return 0
        if (splitter.unit === "percent")
            return Math.max(0, Math.min(100, n)) / 100 * splitter._axisLen
        return Math.max(0, n)
    }
    function pxToModel(px) {
        var p = Number(px)
        if (!isFinite(p)) p = 0
        var v = splitter.unit === "percent"
              ? (splitter._axisLen > 0 ? p / splitter._axisLen * 100 : 0) : p
        return Math.round(v * 100) / 100
    }

    // 首面板实际像素：reverse 时取「第二面板尺寸」的另一侧
    readonly property real _beforePx: {
        var px = splitter.reverse
                 ? splitter._axisLen - splitter.modelToPx(splitter.modelValue) - splitter._thickness
                 : splitter.modelToPx(splitter.modelValue)
        px = Math.max(splitter._minPx, Math.min(splitter._maxPx, px))
        return Math.max(0, Math.round(px))
    }

    function currentSize() {
        return splitter.horizontal ? beforeHost.width : beforeHost.height
    }

    function _emitSize(px, withResized) {
        var out = splitter.pxToModel(splitter.reverse
                                     ? splitter._axisLen - px - splitter._thickness : px)
        if (Math.abs(out - Number(splitter.modelValue)) < 0.01 && !withResized)
            return
        splitter.updateModelValue(out)
        if (withResized)
            splitter.resized(out)
    }

    // 拖拽结束提交（一次性 resized）
    function _commit() {
        if (splitter.disable) return
        var px = splitter.currentSize()
        if (px <= 0) return
        splitter._emitSize(px, true)
    }

    // 键盘步进（±8px，Shift ±32px）
    function stepBy(delta) {
        if (splitter.disable) return
        var px = Math.max(splitter._minPx, Math.min(splitter._maxPx,
                                                 splitter.currentSize() + delta))
        splitter.updateModelValue(splitter.pxToModel(
            splitter.reverse ? splitter._axisLen - px - splitter._thickness : px))
    }

    onUnitChanged: if (splitter.unit !== "px" && splitter.unit !== "percent")
        console.warn("NovaSplitter: 未知 unit=" + splitter.unit + "，已回落 px")

    Keys.onLeftPressed: (e) => splitter.stepBy((e.modifiers & Qt.ShiftModifier ? -32 : -8)
                                               * (splitter.horizontal ? (splitter.reverse ? -1 : 1) : 0))
    Keys.onRightPressed: (e) => splitter.stepBy((e.modifiers & Qt.ShiftModifier ? 32 : 8)
                                                * (splitter.horizontal ? (splitter.reverse ? -1 : 1) : 0))
    Keys.onUpPressed: (e) => splitter.stepBy((e.modifiers & Qt.ShiftModifier ? -32 : -8)
                                             * (splitter.horizontal ? 0 : (splitter.reverse ? -1 : 1)))
    Keys.onDownPressed: (e) => splitter.stepBy((e.modifiers & Qt.ShiftModifier ? 32 : 8)
                                               * (splitter.horizontal ? 0 : (splitter.reverse ? -1 : 1)))

    // ── 分离条样式解析 ──────────────────────────────────────────
    function _style(key, fallback) {
        var s = splitter.separatorStyle
        if (s === null || s === undefined) return fallback
        var v = s[key]
        return v === undefined || v === null || v === "" ? fallback : v
    }
    readonly property real _thickness: Math.max(1, Number(splitter._style("thickness", 6)))
    readonly property color _sepColor: splitter._style("color",
        splitter.dark ? NovaTheme.surfaceAlt : NovaTheme.outline)
    readonly property color _sepHover: splitter._style("hoverColor", NovaTheme.primary)

    // ── 两面板（before 具名槽 / after 具名槽）──────────────────────
    Item {
        id: beforeHost
        SplitView.preferredWidth: splitter._beforePx
        SplitView.preferredHeight: splitter._beforePx
        SplitView.minimumWidth: splitter.horizontal ? splitter._minPx : 0
        SplitView.maximumWidth: splitter.horizontal ? splitter._maxPx : Infinity
        SplitView.minimumHeight: splitter.horizontal ? 0 : splitter._minPx
        SplitView.maximumHeight: splitter.horizontal ? Infinity : splitter._maxPx

        // 拖拽中（pressed）按 emitImmediately 决定是否即时上报；松手由 handle 提交
        onWidthChanged: splitter._onPanelResized()
        onHeightChanged: splitter._onPanelResized()
    }

    Item {
        id: afterHost
        SplitView.fillWidth: splitter.horizontal
        SplitView.fillHeight: !splitter.horizontal
    }

    function _onPanelResized() {
        if (splitter.disable || !splitter._dragging || !splitter.emitImmediately)
            return
        var px = splitter.currentSize()
        if (px > 0)
            splitter._emitSize(px, false)
    }

    // ── 分离条（handle）─────────────────────────────────────────
    handle: Item {
        id: handleItem
        readonly property bool pressedState: SplitHandle.pressed
        readonly property bool hoverState: SplitHandle.hovered

        implicitWidth: splitter.horizontal ? splitter._thickness : splitter.width
        implicitHeight: splitter.horizontal ? splitter.height : splitter._thickness

        onPressedStateChanged: {
            splitter._dragging = handleItem.pressedState
            if (!handleItem.pressedState)
                splitter._commit()
        }

        Rectangle {
            id: sepBar
            anchors.fill: parent
            color: handleItem.pressedState || handleItem.hoverState
                   ? splitter._sepHover : splitter._sepColor
            opacity: splitter.disable ? 0.4 : 0.85
        }

        Loader {
            id: sepCustom
            anchors.fill: parent
            visible: splitter.separatorContent !== null
            sourceComponent: splitter.separatorContent
        }

        Accessible.role: Accessible.Splitter
        Accessible.name: splitter.separatorAriaLabel !== "" ? splitter.separatorAriaLabel
                                                            : splitter.a11yLabel

        NovaFocusRing { target: splitter; offset: 0 }
    }
}
