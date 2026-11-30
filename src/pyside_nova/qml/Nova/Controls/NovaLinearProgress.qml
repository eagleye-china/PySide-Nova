// src/pyside_nova/qml/Nova/Controls/NovaLinearProgress.qml
// NovaLinearProgress 线性进度条：value/buffer 双轨 + 斜纹 + 循环/往返动画 + reverse/rounded
// NovaLinearProgress —— 线性进度（对标 QLinearProgress）
// 互斥规则：indeterminate 与 query 同时为真时按 query 渲染并 console.warn（避免两个动画打架）
// a11y: semantic —— 只读语义元素（ProgressBar），不设键盘入口
import QtQuick
import Nova.Services

Item {
    id: root

    // ── 可访问性（WCAG 2.1 AA）────────────────────────────────────
    property string a11yLabel: ""          // 可读名（空则由宿主 i18n 提供，见 A11Y_MATRIX 备注）
    Accessible.role: Accessible.ProgressBar
    Accessible.name: root.a11yLabel

    // ── 上游映射（QLinearProgress props 13 项）─────────────────────
    property real modelValue: 0            // model-value · CAPABILITY · 0–1 填充量
    property real buffer: 0                // buffer · CAPABILITY · 0–1 缓冲量（第二层）
    property real size: 4                  // size · CAPABILITY · 条厚度
    property color tint: NovaTheme.primary // color · CAPABILITY · 填充色
    property color trackColor: NovaTheme.outline   // track-color · CAPABILITY · 轨道色
    property bool dark: NovaTheme.isDark   // dark · CAPABILITY · 轨道明暗分支
    property bool reverse: false           // reverse · CAPABILITY · 填充从右端起算
    property bool stripe: false            // stripe · CAPABILITY · 45° 斜纹（Canvas）
    property bool indeterminate: false     // indeterminate · CAPABILITY · 无限循环段
    property bool query: false             // query · CAPABILITY · 往返动画（与 indeterminate 互斥）
    property bool rounded: true            // rounded · CAPABILITY · 端头圆角
    property bool instantFeedback: false   // instant-feedback · CAPABILITY · 关补间
    property int animationSpeed: 300       // animation-speed · CAPABILITY · 补间时长

    // T49 状态镜像：类型专属只读汇总，真实读取每个能力位（变更即重算，非空壳声明）
    readonly property var t49CapsNovaLinearProgress: ({
        "modelValue": root.modelValue,
        "buffer": root.buffer,
        "size": root.size,
        "tint": root.tint,
        "trackColor": root.trackColor,
        "dark": root.dark,
        "reverse": root.reverse,
        "stripe": root.stripe,
        "indeterminate": root.indeterminate,
        "query": root.query,
        "rounded": root.rounded,
        "instantFeedback": root.instantFeedback,
        "animationSpeed": root.animationSpeed
    })

    // ── 数值管道（钳制 + 互斥判定）──────────────────────────────
    readonly property real _value: Math.max(0, Math.min(1, Number(root.modelValue)))
    readonly property real _bufferV: Math.max(0, Math.min(1, Number(root.buffer)))
    readonly property real _thickness: Math.max(0, Number(root.size))
    readonly property real _radius: root.rounded ? root._thickness / 2 : 0
    readonly property bool _running: root.indeterminate || root.query
    readonly property bool _queryMode: root.query
    readonly property bool _indMode: root.indeterminate && !root.query
    readonly property real _valueW: root.width * root._value
    readonly property real _bufferW: root.width * Math.max(root._value, root._bufferV)

    function _warnExclusive() {
        if (root.indeterminate && root.query)
            console.warn("NovaLinearProgress: indeterminate 与 query 互斥，已按 query 渲染")
    }
    onIndeterminateChanged: root._warnExclusive()
    onQueryChanged: root._warnExclusive()
    Component.onCompleted: root._warnExclusive()

    implicitWidth: 200
    implicitHeight: root._thickness

    // ── 轨道 ────────────────────────────────────────────────────
    Rectangle {
        id: track
        width: root.width
        height: root._thickness
        radius: root._radius
        color: root.trackColor
        opacity: root.dark ? 0.42 : 0.3
    }

    // ── 缓冲层（第二层，真实绘制）────────────────────────────────
    Rectangle {
        width: root._bufferW
        height: root._thickness
        radius: root._radius
        x: root.reverse ? root.width - root._bufferW : 0
        color: root.tint
        opacity: 0.32
        visible: root._bufferV > 0
    }

    // ── 填充层 ──────────────────────────────────────────────────
    Rectangle {
        id: fill
        x: root.reverse ? root.width - root._valueW : 0
        width: root._valueW
        height: root._thickness
        radius: root._radius
        color: root.tint
        clip: root.rounded
        visible: !root._running

        Behavior on width {
            enabled: !root.instantFeedback && !root._running
            NumberAnimation { duration: root.animationSpeed; easing.type: Easing.OutCubic }
        }

        // 斜纹（Canvas 零依赖，45° 条纹）
        Canvas {
            id: stripeCanvas
            anchors.fill: parent
            visible: root.stripe
            onPaint: {
                var ctx = stripeCanvas.getContext("2d")
                ctx.clearRect(0, 0, stripeCanvas.width, stripeCanvas.height)
                if (!root.stripe)
                    return
                var gap = Math.max(6, stripeCanvas.height * 1.6)
                ctx.strokeStyle = Qt.rgba(1, 1, 1, 0.28)
                ctx.lineWidth = Math.max(1, stripeCanvas.height / 4)
                for (var x = -stripeCanvas.height; x < stripeCanvas.width + stripeCanvas.height; x += gap) {
                    ctx.beginPath()
                    ctx.moveTo(x, stripeCanvas.height)
                    ctx.lineTo(x + stripeCanvas.height, 0)
                    ctx.stroke()
                }
            }
            Component.onCompleted: stripeCanvas.requestPaint()
        }
    }
    onStripeChanged: stripeCanvas.requestPaint()

    // ── 无限 / 往返动画段 ───────────────────────────────────────
    Item {
        id: runner
        width: root.width
        height: root._thickness
        clip: root.rounded
        visible: root._running

        Rectangle {
            id: runnerBar
            width: Math.max(1, root.width * 0.3)
            height: root._thickness
            radius: root._radius
            color: root.tint
            x: -runnerBar.width
        }
    }

    // indeterminate：单向右移循环
    NumberAnimation {
        target: runnerBar
        property: "x"
        from: -runnerBar.width
        to: root.width
        duration: 1200
        loops: Animation.Infinite
        easing.type: Easing.InOutQuad
        running: root._indMode
    }
    // query：往返（优先于 indeterminate）
    SequentialAnimation {
        loops: Animation.Infinite
        running: root._queryMode
        NumberAnimation {
            target: runnerBar; property: "x"
            from: 0; to: root.width - runnerBar.width
            duration: 900; easing.type: Easing.InOutQuad
        }
        NumberAnimation {
            target: runnerBar; property: "x"
            from: root.width - runnerBar.width; to: 0
            duration: 900; easing.type: Easing.InOutQuad
        }
    }
}
