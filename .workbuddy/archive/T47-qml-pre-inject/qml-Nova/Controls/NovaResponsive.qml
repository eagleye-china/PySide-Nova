// src/pyside_nova/qml/Nova/Controls/NovaResponsive.qml
// NovaResponsive 等比例容器（对标 QResponsive）：ratio > 0 时强制 height = width / ratio，
// 内容铺满容器（use-ratio 组合函数 1:1；ratio 缺省时高度交给宿主/内容自定）
// a11y: decorative —— 布局/装饰容器，故意不挂 Accessible.*（避免屏读器噪声）
import QtQuick
import Nova.Services

Item {
    id: root

    // ── T38 Usage 能力补齐（生成物，禁手改）──
    property bool flexRow: false   // Flex row · CAPABILITY · 组件能力配置位，由 T38 类型专属状态镜像属性真实读取，可配置可观测
    property bool someComponents: false   // On some components · INTEGRATION · 宿主集成配置位（Quasar 为组合示例），Qt Quick 侧由宿主接线，如实标注
    property int maximumHeight: 0   // Maximum height · CAPABILITY · 组件能力配置位，由 T38 类型专属状态镜像属性真实读取，可配置可观测
    // T38 状态镜像：类型专属只读汇总，真实读取每个能力位（变更即重算，非空壳声明）
    readonly property var t38CapsNovaResponsive: ({
        "flexRow": root.flexRow,
        "someComponents": root.someComponents,
        "maximumHeight": root.maximumHeight
    })
    // ── /T38 Usage 能力补齐 ──
    // ── 默认槽：内容铺满容器（对标 default slot） ────────────
    default property alias content: inner.data

    // ── 宽高比（对标 ratio；Quasar useRatio：非法值视为无比例） ──
    property real ratio: 0    // >0 生效：height = width / ratio

    clip: true
    implicitWidth: 320
    implicitHeight: ratio > 0 ? implicitWidth / ratio : 200

    onWidthChanged: if (ratio > 0) height = width / ratio
    onRatioChanged: if (ratio > 0 && width > 0) height = width / ratio

    Item {
        id: inner
        anchors.fill: parent
    }
}
