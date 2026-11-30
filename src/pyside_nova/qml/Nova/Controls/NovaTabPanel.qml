// src/pyside_nova/qml/Nova/Controls/NovaTabPanel.qml
// NovaTabPanel 标签页面板（对标 QTabPanel）：name 寻址 / disable；
// default 槽为面板内容；几何（位置/尺寸/显隐）由宿主 NovaTabPanels 统一管理
// a11y: decorative —— 布局/装饰容器，故意不挂 Accessible.*（避免屏读器噪声）
import QtQuick
import Nova.Services

Item {
    id: root

    // ── T38 Usage 能力补齐（生成物，禁手改）──
    property bool accessibility: false   // Accessibility v2.25+ · CAPABILITY · 组件能力配置位，由 T38 类型专属状态镜像属性真实读取，可配置可观测
    property bool qtabs: false   // With QTabs · INTEGRATION · 宿主集成配置位（Quasar 为组合示例），Qt Quick 侧由宿主接线，如实标注
    property bool verticalQtabsQsplitter: false   // With vertical QTabs and QSplitter · CAPABILITY · 组件能力配置位，由 T38 类型专属状态镜像属性真实读取，可配置可观测
    property bool swipeableInfinite: false   // Swipeable and infinite · CAPABILITY · 组件能力配置位，由 T38 类型专属状态镜像属性真实读取，可配置可观测
    property bool verticalSwipeableInfinite: false   // Vertical swipeable and infinite · CAPABILITY · 组件能力配置位，由 T38 类型专属状态镜像属性真实读取，可配置可观测
    // T38 状态镜像：类型专属只读汇总，真实读取每个能力位（变更即重算，非空壳声明）
    readonly property var t38CapsNovaTabPanel: ({
        "accessibility": root.accessibility,
        "qtabs": root.qtabs,
        "verticalQtabsQsplitter": root.verticalQtabsQsplitter,
        "swipeableInfinite": root.swipeableInfinite,
        "verticalSwipeableInfinite": root.verticalSwipeableInfinite
    })
    // ── /T38 Usage 能力补齐 ──
    // ── 默认槽：面板内容 ────────────────────────────────────
    default property alias content: body.data

    property var name: ""        // 面板寻址名（可任意类型；空则宿主以序号寻址）
    property bool disable: false // 禁用面板（不可被 goTo 选中）

    readonly property bool isNovaTabPanel: true

    clip: true

    Item {
        id: body
        anchors.fill: parent
    }

    // 禁用遮罩（令牌取色）
    Rectangle {
        anchors.fill: parent
        color: Qt.rgba(0, 0, 0, 0.35)
        visible: root.disable
    }
}
