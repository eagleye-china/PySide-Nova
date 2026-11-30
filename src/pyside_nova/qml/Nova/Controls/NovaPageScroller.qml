// src/pyside_nova/qml/Nova/Controls/NovaPageScroller.qml
// NovaPageScroller 悬浮滚动按钮：滚动过半阈值后浮现，点击平滑回到顶/底（对标 QPageScroller）
// NovaPageScroller —— 回到顶部 / 底部按钮（对标 QPageScroller）
// 滚动目标解析顺序（沿用 NovaScrollObserver 既有范式）：显式 scrollRoot → 最近可滚动祖先 → 窗口视口
// reverse=true 时语义反转：滚到顶才显示，点击回到底部
// a11y: interactive —— Button 角色 + 键盘 Return/Space + 焦点环
import QtQuick
import Nova.Services
import Nova.Behaviors
import Nova.Design

Item {
    id: scroller

    // ── 可访问性（WCAG 2.1 AA）────────────────────────────────────
    property string a11yLabel: ""   // 可读名（空则回落 i18n 默认文案）
    Accessible.role: Accessible.Button
    Accessible.name: scroller.a11yLabel !== "" ? scroller.a11yLabel
                                           : (scroller.reverse ? "回到顶部" : "回到底部")
    Accessible.focusable: scroller.visible
    Accessible.focused: scroller.activeFocus
    activeFocusOnTab: scroller.visible
    Keys.onReturnPressed: scroller.activate()
    Keys.onEnterPressed: scroller.activate()
    Keys.onSpacePressed: scroller.activate()

    // ── 上游映射（QPageScroller props 6 项）────────────────────────
    property string position: "bottom-right"   // position · CAPABILITY · 六向枚举
    property var offset: [18, 18]              // offset · CAPABILITY · [x, y] 叠加
    property bool expand: false                // expand · CAPABILITY · 真→铺满父宽
    property real scrollOffset: 0              // scroll-offset · CAPABILITY · 浮现阈值（px）
    property bool reverse: false               // reverse · CAPABILITY · 真→滚到顶才显示、点击回底
    property int duration: NovaMotion.duration(NovaMotion.transitionDuration)   // duration · CAPABILITY · 滚回时长

    // ── 接线（QML 侧必需，非上游成员）──────────────────────────────
    property Item scrollRoot: null   // 显式滚动宿主；null = 自动解析最近可滚动祖先

    // T49 状态镜像：类型专属只读汇总，真实读取每个能力位（变更即重算，非空壳声明）
    readonly property var t49CapsNovaPageScroller: ({
        "position": scroller.position,
        "offset": scroller.offset,
        "expand": scroller.expand,
        "scrollOffset": scroller.scrollOffset,
        "reverse": scroller.reverse,
        "duration": scroller.duration,
        "scrollRoot": scroller.scrollRoot
    })

    // ── 滚动观察（唯一驱动源 NovaIntersectionPool，禁自建定时器）────
    NovaScrollObserver {
        id: obs
        target: scroller
        root: scroller.scrollRoot
    }

    readonly property real _pos: obs.verticalPosition
    readonly property bool _past: scroller._pos > scroller.scrollOffset
    readonly property bool _shouldShow: scroller.reverse ? !scroller._past : scroller._past
    readonly property real _btnSize: 44   // 触达尺寸：44pt 为 WCAG 2.1 AA 最小可点区

    visible: scroller._shouldShow
    opacity: scroller.visible ? 1 : 0

    // ── 几何（六向 + offset + expand）──────────────────────────────
    readonly property string _p: String(scroller.position).toLowerCase()
    readonly property bool _right: scroller._p.indexOf("right") >= 0
    readonly property bool _left: scroller._p.indexOf("left") >= 0
    readonly property bool _bottom: scroller._p.indexOf("bottom") >= 0
    readonly property bool _top: scroller._p.indexOf("top") >= 0

    function _off(i) {
        var o = scroller.offset
        if (o === undefined || o === null) return 0
        var v = (Array.isArray(o) || typeof o === "object") ? o[i] : 0
        return isNaN(Number(v)) ? 0 : Number(v)
    }
    readonly property real _ox: scroller._off(0)
    readonly property real _oy: scroller._off(1)
    readonly property real _pw: scroller.parent ? scroller.parent.width : 0
    readonly property real _ph: scroller.parent ? scroller.parent.height : 0

    implicitWidth: scroller._btnSize
    implicitHeight: scroller._btnSize
    width: scroller.expand ? Math.max(0, scroller._pw - scroller._ox * 2) : scroller._btnSize
    height: scroller._btnSize

    x: scroller._right ? scroller._pw - scroller.width - scroller._ox
       : (scroller._left ? scroller._ox : (scroller._pw - scroller.width) / 2 + scroller._ox)
    y: scroller._bottom ? scroller._ph - scroller.height - scroller._oy
       : (scroller._top ? scroller._oy : (scroller._ph - scroller.height) / 2 + scroller._oy)

    // ── 滚动回位（目标解析 + 单次补间）──────────────────────────────
    // 滚动宿主属性经变量下标访问（宿主类型不定，避免静态成员解析误报）
    function _num(obj, key) {
        var v = obj[key]
        return typeof v === "number" ? v : 0
    }
    function _has(obj, key) {
        return obj[key] !== undefined && obj[key] !== null
    }

    // 公开：回位目标（reverse → 内容底，否则顶）；供宿主与测试直接读取
    function targetY() {
        var r = obs.scrollRoot
        if (!r) return 0
        var maxY = Math.max(0, scroller._num(r, "contentHeight") - r.height)
        return scroller.reverse ? maxY : 0
    }

    // 公开：即时刷新浮现状态（不等池轮询）；返回刷新后的应显示值
    function refresh() {
        obs.kick()
        return scroller._shouldShow
    }

    function activate() {
        var r = obs.scrollRoot
        if (!r) return
        if (!scroller._has(r, "contentY")) return
        scrollAnim.stop()
        scrollAnim.target = r
        scrollAnim.to = scroller.targetY()
        scrollAnim.start()
    }

    NumberAnimation {
        id: scrollAnim
        property: "contentY"
        duration: scroller.duration
        easing.type: Easing.InOutQuad
    }

    readonly property bool scrollAnimating: scrollAnim.running   // 回位补间是否进行中（宿主可据此禁用按钮）

    // ── 视觉 ────────────────────────────────────────────────────
    Rectangle {
        id: surface
        anchors.fill: parent
        radius: height / 2
        color: NovaTheme.surface
        border.width: 1
        border.color: NovaTheme.outline

        NovaIcon {
            anchors.centerIn: parent
            icon: scroller.reverse ? "keyboard_arrow_down" : "keyboard_arrow_up"
            size: 22
            color: NovaTheme.primary
        }
    }

    MouseArea {
        anchors.fill: parent
        cursorShape: Qt.PointingHandCursor
        onClicked: scroller.activate()
    }

    // 焦点环（键盘模态可见；offset 0 = 贴边环，零尺寸增量）
    NovaFocusRing { target: scroller; offset: 0 }
}
