// src/pyside_nova/qml/Nova/Controls/NovaKnob.qml
// NovaKnob 旋钮：Canvas 弧绘制 + atan2 角度映射 + NovaSlider 数值管道（量化/钳制/步进）
// NovaKnob —— 旋钮（对标 QKnob）：拖动旋转取值，中心可显示当前值或自定义内容
// 数值管道整体复用 NovaSlider（_quantize / setValue / stepBy / innerMin·innerMax 钳制），
//   只把线性映射换成角度映射（angleToValue / valueToAngle，均为纯函数，可脱鼠标单测）。
// 如实标注（坑位 49）：拖拽角度依赖实时鼠标坐标，**离屏无法机检**；验收口径为
//   静态 3/3 + 数值管道单测（直接调 setValue/stepBy/angleToValue）+ 子集 pytest，不得宣称拖拽已全绿。
// a11y: interactive —— Dial 角色 + ↑/→ +step、↓/← -step、Home/End + 焦点环
pragma ComponentBehavior: Bound

import QtQuick
import Nova.Services
import Nova.Behaviors
import Nova.Design

Item {
    id: knob

    // ── 可访问性（WCAG 2.1 AA）────────────────────────────────────
    property string a11yLabel: ""
    Accessible.role: Accessible.Dial
    Accessible.name: knob.a11yLabel !== "" ? knob.a11yLabel : knob.name
    Accessible.readOnly: knob.readonly || knob.disable
    Accessible.focusable: !knob.disable
    Accessible.focused: knob.activeFocus
    activeFocusOnTab: !knob.disable && !knob.readonly && knob.tabIndex >= 0
    enabled: !knob.disable

    // 表单标识派生：objectName 便于宿主与测试定位
    objectName: knob.name !== "" ? "nova-knob-" + knob.name : ""

    // ── 上游映射（QKnob props 21 项）───────────────────────────────
    property string name: ""                        // name · CAPABILITY · 表单标识
    property real size: 200                         // size · CAPABILITY · 直径
    property real modelValue: 0                     // model-value · CAPABILITY · 当前值
    property real min: 0                            // min · CAPABILITY
    property real max: 100                          // max · CAPABILITY
    property real innerMin: 0                       // inner-min · CAPABILITY · 内圈可调下界
    property real innerMax: 100                     // inner-max · CAPABILITY · 内圈可调上界
    property real step: 1                           // step · CAPABILITY · 量化步长
    property bool reverse: false                    // reverse · CAPABILITY · 角度反向
    property color tint: NovaTheme.primary          // color · CAPABILITY · 进度弧色
    property int tabIndex: 0                        // tabindex · CAPABILITY · <0 时不进 Tab 序
    property bool disable: false                    // disable · CAPABILITY
    property bool readonly: false                   // readonly · CAPABILITY
    property bool instantFeedback: false            // instant-feedback · CAPABILITY · 关补间
    property color centerColor: NovaTheme.surface   // center-color · CAPABILITY · 中心圆填充
    property color trackColor: NovaTheme.outline    // track-color · CAPABILITY · 底轨道弧色
    property real fontSize: 24                      // font-size · CAPABILITY · 中心值字号
    property bool rounded: true                     // rounded · CAPABILITY · 弧端圆头
    property real thickness: 0.12                   // thickness · CAPABILITY · 弧厚比例（0–1）
    property real angle: 0                          // angle · CAPABILITY · 起始角偏移（度）
    property bool showValue: true                   // show-value · CAPABILITY · 中心值显隐

    // 槽：中心区自定义内容
    default property alias centerContent: centerSlot.data

    signal valueChanged(real value)   // 对标 update:model-value
    signal changed()                  // 松手 / 键盘释放提交（对标 change）
    signal dragging(real value)       // 拖拽过程中的实时值（对标 drag-value）

    // T49 状态镜像：类型专属只读汇总，真实读取每个能力位（变更即重算，非空壳声明）
    readonly property var t49CapsNovaKnob: ({
        "name": knob.name,
        "size": knob.size,
        "modelValue": knob.modelValue,
        "min": knob.min,
        "max": knob.max,
        "innerMin": knob.innerMin,
        "innerMax": knob.innerMax,
        "step": knob.step,
        "reverse": knob.reverse,
        "tint": knob.tint,
        "tabIndex": knob.tabIndex,
        "disable": knob.disable,
        "readonly": knob.readonly,
        "instantFeedback": knob.instantFeedback,
        "centerColor": knob.centerColor,
        "trackColor": knob.trackColor,
        "fontSize": knob.fontSize,
        "rounded": knob.rounded,
        "thickness": knob.thickness,
        "angle": knob.angle,
        "showValue": knob.showValue
    })

    width: knob.size
    height: knob.size

    // ── 值域与角度（纯函数，可脱鼠标单测）──────────────────────────
    readonly property real _lo: Math.max(knob.min, knob.innerMin)
    readonly property real _hi: Math.min(knob.max, knob.innerMax)
    readonly property real _pct: {
        var span = knob._hi - knob._lo
        if (span <= 0)
            return 0
        return Math.max(0, Math.min(1, (Number(knob.modelValue) - knob._lo) / span))
    }
    readonly property real _startDeg: 135 + knob.angle
    readonly property real _sweepDeg: 270
    readonly property real _lineWidth: Math.max(1, Math.min(knob.width, knob.height)
                                                * Math.max(0.01, Math.min(0.5, knob.thickness)))
    readonly property string _valueText: String(Math.round(Number(knob.modelValue) * 100) / 100)

    function quantize(v) {
        if (knob.step <= 0)
            return v
        var q = Math.round((v - knob._lo) / knob.step) * knob.step + knob._lo
        var dec = (String(knob.step).split(".")[1] || "").length
        return parseFloat(q.toFixed(Math.min(dec, 10)))
    }

    function setValue(v) {
        var c = Math.max(knob._lo, Math.min(knob._hi, knob.quantize(Number(v))))
        if (c === Number(knob.modelValue))
            return
        knob.modelValue = c
        knob.valueChanged(c)
    }

    function stepBy(n) {
        knob.setValue(Number(knob.modelValue) + n * knob.step)
        knob.changed()
    }

    // 指针坐标 → 值（缺口区就近吸附到 0 或满量程）
    function angleToValue(px, py) {
        var d = Math.atan2(py - knob.height / 2, px - knob.width / 2) * 180 / Math.PI
        var rel = d - knob._startDeg
        while (rel < 0)
            rel += 360
        while (rel >= 360)
            rel -= 360
        if (rel > knob._sweepDeg)
            rel = (rel > knob._sweepDeg + (360 - knob._sweepDeg) / 2) ? 0 : knob._sweepDeg
        var t = rel / knob._sweepDeg
        if (knob.reverse)
            t = 1 - t
        return knob.quantize(knob._lo + t * (knob._hi - knob._lo))
    }

    // 值 → 弧角（度），供测试与外部绘制复用
    function valueToAngle(v) {
        var span = knob._hi - knob._lo
        var t = span > 0 ? (Number(v) - knob._lo) / span : 0
        t = Math.max(0, Math.min(1, t))
        if (knob.reverse)
            t = 1 - t
        return knob._startDeg + t * knob._sweepDeg
    }

    // ── 补间（instantFeedback 为真时直落）───────────────────────────
    property real _animPct: 0
    Component.onCompleted: knob._animPct = knob._pct
    onModelValueChanged: {
        if (knob.instantFeedback)
            knob._animPct = knob._pct
        else
            animTo.restart()
    }
    NumberAnimation {
        id: animTo
        target: knob
        property: "_animPct"
        to: knob._pct
        duration: 140
        easing.type: Easing.OutCubic
    }

    // ── 中心圆与内容 ────────────────────────────────────────────
    Rectangle {
        anchors.centerIn: parent
        width: Math.max(0, Math.min(knob.width, knob.height) - knob._lineWidth * 2 - 4)
        height: width
        radius: knob.width / 2
        color: knob.centerColor
        opacity: knob.disable ? 0.5 : 1
    }

    Item {
        id: centerSlot
        anchors.centerIn: parent
        width: childrenRect.width
        height: childrenRect.height
    }

    Text {
        anchors.centerIn: parent
        visible: knob.showValue && centerSlot.children.length === 0
        text: knob._valueText
        color: NovaTheme.textColor
        font.pixelSize: knob.fontSize
        font.weight: Font.DemiBold
    }

    // ── 弧绘制（Canvas，零依赖）─────────────────────────────────
    Canvas {
        id: knobCanvas
        anchors.fill: parent
        property real pctValue: knob._animPct
        property real startValue: knob._startDeg
        property color tintValue: knob.tint
        property color trackValue: knob.trackColor
        property real thickValue: knob._lineWidth
        property bool roundValue: knob.rounded
        property bool reverseValue: knob.reverse
        onPctValueChanged: knobCanvas.requestPaint()
        onStartValueChanged: knobCanvas.requestPaint()
        onTintValueChanged: knobCanvas.requestPaint()
        onTrackValueChanged: knobCanvas.requestPaint()
        onThickValueChanged: knobCanvas.requestPaint()
        onRoundValueChanged: knobCanvas.requestPaint()
        onReverseValueChanged: knobCanvas.requestPaint()
        onWidthChanged: knobCanvas.requestPaint()
        onHeightChanged: knobCanvas.requestPaint()
        Component.onCompleted: knobCanvas.requestPaint()

        onPaint: {
            var ctx = knobCanvas.getContext("2d")
            ctx.clearRect(0, 0, knobCanvas.width, knobCanvas.height)
            var lw = knobCanvas.thickValue
            var cx = knobCanvas.width / 2
            var cy = knobCanvas.height / 2
            var r = Math.min(cx, cy) - lw / 2
            if (r <= 0)
                return
            var a0 = knobCanvas.startValue * Math.PI / 180
            var a1 = (knobCanvas.startValue + 270) * Math.PI / 180
            var ap = (knobCanvas.startValue + 270 * knobCanvas.pctValue) * Math.PI / 180
            ctx.lineCap = knobCanvas.roundValue ? "round" : "butt"
            ctx.lineWidth = lw
            ctx.strokeStyle = knobCanvas.trackValue
            ctx.beginPath()
            ctx.arc(cx, cy, r, a0, a1)
            ctx.stroke()
            if (knobCanvas.pctValue > 0) {
                ctx.strokeStyle = knobCanvas.tintValue
                ctx.beginPath()
                if (knobCanvas.reverseValue)
                    ctx.arc(cx, cy, r, ap, a1)
                else
                    ctx.arc(cx, cy, r, a0, ap)
                ctx.stroke()
            }
        }
    }

    // ── 交互 ────────────────────────────────────────────────────
    // 指针路径不在离屏机检范围内（坑位 49）：此处只做几何 → 值的一次换算
    function dragTo(px, py) {
        knob.setValue(knob.angleToValue(px, py))
        knob.dragging(Number(knob.modelValue))
    }

    MouseArea {
        id: dragArea
        anchors.fill: parent
        enabled: !knob.disable && !knob.readonly
        cursorShape: knob.disable || knob.readonly ? Qt.ArrowCursor : Qt.PointingHandCursor
        onPressed: (m) => knob._beginDrag(m.x, m.y)
        onPositionChanged: (m) => {
            if (dragArea.pressed)
                knob._beginDrag(m.x, m.y)
        }
        onReleased: knob.changed()
    }

    function _beginDrag(px, py) {
        knob.dragTo(px, py)
    }

    // ── 键盘 ────────────────────────────────────────────────────
    Keys.onUpPressed: knob.stepBy(knob.reverse ? -1 : 1)
    Keys.onRightPressed: knob.stepBy(knob.reverse ? -1 : 1)
    Keys.onDownPressed: knob.stepBy(knob.reverse ? 1 : -1)
    Keys.onLeftPressed: knob.stepBy(knob.reverse ? 1 : -1)
    Keys.onPressed: (e) => {
        if (e.key === Qt.Key_Home) {
            knob.setValue(knob._lo)
            knob.changed()
            e.accepted = true
        } else if (e.key === Qt.Key_End) {
            knob.setValue(knob._hi)
            knob.changed()
            e.accepted = true
        }
    }

    // 焦点环（键盘模态可见；offset 0 = 贴边环，零尺寸增量）
    NovaFocusRing { target: knob; offset: 0 }
}
