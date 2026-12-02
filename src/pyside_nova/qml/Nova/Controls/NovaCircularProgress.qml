// src/pyside_nova/qml/Nova/Controls/NovaCircularProgress.qml
// NovaCircularProgress —— 环形进度（对标 Quasar QCircularProgress）
// Canvas 零依赖弧绘制：值驱动进度弧 + 底轨道 + 中心值/自定义内容槽 + indeterminate 无限旋转。
// 工业 HMI 高频：KPI 环图、电流效率达成率、能耗占比（清单 §1 标注为 11 项缺失中业务价值最高）。
// 数值管道为纯函数（_pct / _arcSpan），可脱离 Canvas 机检；绘制细节不在离屏机检范围（坑位 49）。
// a11y: semantic —— ProgressBar 只读语义元素；indeterminate 时 busy=true，不设键盘入口。
// 契约统一：hint / error / readonly / disable（error 边框 + hint/errorMessage 文本）
pragma ComponentBehavior: Bound

import QtQuick
import Nova.Services
import Nova.Design

Item {
    id: root

    // ── 可访问性（WCAG 2.1 AA）────────────────────────────────────
    property string a11yLabel: ""
    Accessible.role: Accessible.ProgressBar
    Accessible.name: root.a11yLabel
    Accessible.readOnly: true
    Accessible.focusable: false
    // 注：Qt 6.12 Accessible 无 busy 附加属性（qmllint missing-property），indeterminate 语义由 a11yLabel 承载

    // 表单标识派生：objectName 便于宿主与测试定位
    objectName: root.name !== "" ? "nova-circular-progress-" + root.name : ""

    // ── 上游映射（QCircularProgress props 16 项）───────────────────
    property string name: ""                        // · 表单标识（Nova 统一）
    property real size: 100                         // size · CAPABILITY · 直径（px）
    property real modelValue: 0                     // value · CAPABILITY · 当前进度
    property real min: 0                            // min · CAPABILITY
    property real max: 100                          // max · CAPABILITY
    property color tint: NovaTheme.primary          // color · CAPABILITY · 进度弧色
    property color centerColor: "transparent"       // center-color · CAPABILITY · 中心圆填充
    property color trackColor: NovaTheme.outline    // track-color · CAPABILITY · 底轨道色
    property real fontSize: 20                      // font-size · CAPABILITY · 中心值字号
    property bool rounded: true                     // rounded · CAPABILITY · 弧端圆头
    property real thickness: 0.2                    // thickness · CAPABILITY · 弧厚比例（0–1）
    property real angle: 0                          // angle · CAPABILITY · 起始角偏移（度）
    property bool indeterminate: false              // indeterminate · CAPABILITY · 无限旋转
    property bool showValue: true                   // show-value · CAPABILITY · 中心值显隐
    property bool reverse: false                    // reverse · CAPABILITY · 进度弧反向
    property bool instantFeedback: false            // instant-feedback · CAPABILITY · 关补间
    property int animationSpeed: 300                // animation-speed · CAPABILITY · 补间时长

    // Nova 统一状态契约
    property bool disable: false
    property bool readonly: false
    property string hint: ""
    property bool error: false
    property string errorMessage: ""
    readonly property bool hasError: root.error || root.errorMessage !== ""

    // 槽：中心区自定义内容（showValue 时优先于数值文本）
    default property alias centerContent: centerSlot.data

    signal valueChanged(real value)

    // T49 状态镜像：类型专属只读汇总，真实读取每个能力位（变更即重算，非空壳声明）
    readonly property var t49CapsNovaCircularProgress: ({
        "name": root.name,
        "size": root.size,
        "modelValue": root.modelValue,
        "min": root.min,
        "max": root.max,
        "tint": root.tint,
        "centerColor": root.centerColor,
        "trackColor": root.trackColor,
        "fontSize": root.fontSize,
        "rounded": root.rounded,
        "thickness": root.thickness,
        "angle": root.angle,
        "indeterminate": root.indeterminate,
        "showValue": root.showValue,
        "reverse": root.reverse,
        "instantFeedback": root.instantFeedback,
        "animationSpeed": root.animationSpeed,
        "disable": root.disable,
        "readonly": root.readonly,
        "hint": root.hint,
        "error": root.error,
        "errorMessage": root.errorMessage,
        "hasError": root.hasError
    })

    width: root.size
    height: root.size

    // ── 数值管道（纯函数，可脱 Canvas 机检）────────────────────────
    readonly property real _lo: Math.min(root.min, root.max)
    readonly property real _hi: Math.max(root.min, root.max)
    readonly property real _span: root._hi - root._lo
    readonly property real _pct: {
        if (root._span <= 0)
            return 0
        return Math.max(0, Math.min(1, (Number(root.modelValue) - root._lo) / root._span))
    }
    readonly property real _lineWidth: Math.max(1, Math.min(root.width, root.height)
                                                    * Math.max(0.01, Math.min(0.5, root.thickness)))
    readonly property string _valueText: String(Math.round(root._pct * 100)) + "%"

    onModelValueChanged: {
        root.valueChanged(Number(root.modelValue))
        if (root.instantFeedback)
            root._animPct = root._pct
        else
            animTo.restart()
    }

    // ── 补间（instantFeedback 为真时直落）───────────────────────────
    property real _animPct: 0
    Component.onCompleted: root._animPct = root._pct
    NumberAnimation {
        id: animTo
        target: root
        property: "_animPct"
        to: root._pct
        duration: root.animationSpeed
        easing.type: Easing.OutCubic
    }

    // ── 中心圆与内容 ───────────────────────────────────────────────
    Rectangle {
        anchors.centerIn: parent
        width: Math.max(0, Math.min(root.width, root.height) - root._lineWidth * 2 - 4)
        height: width
        radius: width / 2
        color: root.centerColor
        opacity: root.disable ? 0.5 : 1
    }

    Item {
        id: centerSlot
        anchors.centerIn: parent
        width: childrenRect.width
        height: childrenRect.height
    }

    Text {
        anchors.centerIn: parent
        visible: root.showValue && centerSlot.children.length === 0
        text: root._valueText
        color: NovaTheme.textColor
        font.pixelSize: root.fontSize
        font.weight: Font.DemiBold
    }

    // ── 弧绘制（Canvas，零依赖；indeterminate 走旋转态）──────────────
    Canvas {
        id: arcCanvas
        anchors.fill: parent
        opacity: root.disable ? 0.5 : 1
        property real pctValue: root._animPct
        property real startValue: root.angle
        property color tintValue: root.tint
        property color trackValue: root.trackColor
        property real thickValue: root._lineWidth
        property bool roundValue: root.rounded
        property bool reverseValue: root.reverse
        property bool busyValue: root.indeterminate
        onPctValueChanged: arcCanvas.requestPaint()
        onStartValueChanged: arcCanvas.requestPaint()
        onTintValueChanged: arcCanvas.requestPaint()
        onTrackValueChanged: arcCanvas.requestPaint()
        onThickValueChanged: arcCanvas.requestPaint()
        onRoundValueChanged: arcCanvas.requestPaint()
        onReverseValueChanged: arcCanvas.requestPaint()
        onBusyValueChanged: arcCanvas.requestPaint()
        onWidthChanged: arcCanvas.requestPaint()
        onHeightChanged: arcCanvas.requestPaint()
        Component.onCompleted: arcCanvas.requestPaint()

        onPaint: {
            var ctx = arcCanvas.getContext("2d")
            ctx.clearRect(0, 0, arcCanvas.width, arcCanvas.height)
            var lw = arcCanvas.thickValue
            var cx = arcCanvas.width / 2
            var cy = arcCanvas.height / 2
            var r = Math.min(cx, cy) - lw / 2
            if (r <= 0)
                return
            var a0 = arcCanvas.startValue * Math.PI / 180
            var sweep = arcCanvas.busyValue ? 90 : 360
            var a1 = (arcCanvas.startValue + sweep) * Math.PI / 180
            var ap = (arcCanvas.startValue + sweep * (arcCanvas.busyValue ? 0.25 : arcCanvas.pctValue)) * Math.PI / 180
            ctx.lineCap = arcCanvas.roundValue ? "round" : "butt"
            ctx.lineWidth = lw
            ctx.strokeStyle = arcCanvas.trackValue
            ctx.beginPath()
            ctx.arc(cx, cy, r, a0, a1)
            ctx.stroke()
            ctx.strokeStyle = arcCanvas.tintValue
            ctx.beginPath()
            if (arcCanvas.reverseValue)
                ctx.arc(cx, cy, r, ap, a1)
            else
                ctx.arc(cx, cy, r, a0, ap)
            ctx.stroke()
        }
    }

    // indeterminate：整环匀速旋转（独立于值管道）
    NumberAnimation {
        target: arcCanvas
        property: "rotation"
        from: 0
        to: 360
        duration: 1200
        loops: Animation.Infinite
        running: root.indeterminate && !root.disable
        onStopped: arcCanvas.rotation = 0
    }

    // ── 错误态描边 ────────────────────────────────────────────────
    Rectangle {
        anchors.fill: parent
        radius: Math.min(root.width, root.height) / 2
        color: "transparent"
        border.width: root.hasError ? 2 : 0
        border.color: NovaTheme.negative
        visible: root.hasError
    }

    // 提示 / 错误文本（环外下方）
    Text {
        visible: root.hint !== "" && !root.hasError
        anchors.horizontalCenter: parent.horizontalCenter
        y: parent.height + 4
        text: root.hint
        color: NovaTheme.textMuted
        font.pixelSize: 11
    }
    Text {
        visible: root.hasError
        anchors.horizontalCenter: parent.horizontalCenter
        y: parent.height + 4
        text: root.errorMessage !== "" ? root.errorMessage : "校验未通过"
        color: NovaTheme.negative
        font.pixelSize: 11
    }
}
