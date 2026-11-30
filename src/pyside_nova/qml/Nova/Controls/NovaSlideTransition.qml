// src/pyside_nova/qml/Nova/Controls/NovaSlideTransition.qml
// NovaSlideTransition 横向滑动过渡薄壳：固定 slide-right 预设，转发 NovaTransition 的 entered/exited
// NovaSlideTransition —— 滑动过渡（对标 QSlideTransition）；**薄壳**，不新增任何动画能力
// 映射差异（如实标注）：Quasar 由 v-show 指令驱动，QML 无指令，必须显式绑定 show；
//   appear 为真时首帧播进场（先以 show=false 建树，再翻真触发进场动画）。
// 事件：上游 show/hide 两个事件 → 复用 NovaTransition 既有 entered()/exited()（零新增动画信号）
// a11y: decorative —— 过渡容器，故意不挂 Accessible.*（避免屏读器噪声）
import QtQuick
import Nova.Design

Item {
    id: root

    // ── 上游映射（QSlideTransition props 2 项 + 必需状态位 show）──────
    property bool appear: false   // appear · CAPABILITY · 创建完成即播进场
    property bool show: true      // v-show 等价状态位（QML 无指令，必须显式绑定）
    property int duration: NovaMotion.duration(NovaMotion.transitionDuration)   // duration · CAPABILITY · 透传 NovaTransition
    readonly property string name: "slide-right"   // 固定预设（不可改，保持单一职责）

    default property alias content: inner.data

    signal entered()
    signal exited()

    // T49 状态镜像：类型专属只读汇总，真实读取每个能力位（变更即重算，非空壳声明）
    readonly property var t49CapsNovaSlideTransition: ({
        "appear": root.appear,
        "duration": root.duration,
        "preset": root.name
    })

    // 首帧武装：appear=true 时建树阶段 show 先为假，完成后再翻真以触发进场动画
    property bool _armed: false
    Component.onCompleted: root._armed = true

    NovaTransition {
        id: inner
        anchors.fill: parent
        name: root.name
        show: root.show && (root._armed || !root.appear)
        duration: root.duration
        onEntered: root.entered()
        onExited: root.exited()
    }
}
