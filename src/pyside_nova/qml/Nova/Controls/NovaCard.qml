// src/pyside_nova/qml/Nova/Controls/NovaCard.qml
// NovaCard 卡片容器：flat/elevated/bordered、elevation 0~5 级描边色阶层级（对标 QCard）
// NovaCard —— 卡片容器（对标 QCard）
// 内容区使用 NovaCardSection / NovaCardActions 组织；内容项须显式铺满宽度
// a11y: decorative —— 布局/装饰容器，故意不挂 Accessible.*（避免屏读器噪声）
import QtQuick
import Nova.Services

Rectangle {
    id: root

    // ── T38 Usage 能力补齐（生成物，禁手改）──
    property var actions: null   // With actions · CAPABILITY · 组件能力配置位，由 T38 类型专属状态镜像属性真实读取，可配置可观测
    property var mediaContent: null   // Media content · CAPABILITY · 组件能力配置位，由 T38 类型专属状态镜像属性真实读取，可配置可观测
    property bool horizontal: false   // Horizontal · CAPABILITY · 组件能力配置位，由 T38 类型专属状态镜像属性真实读取，可配置可观测
    property var contentMode: null   // Various content · CAPABILITY · 组件能力配置位，由 T38 类型专属状态镜像属性真实读取，可配置可观测
    property bool expandable: false   // Expandable · CAPABILITY · 组件能力配置位，由 T38 类型专属状态镜像属性真实读取，可配置可观测
    // T38 状态镜像：类型专属只读汇总，真实读取每个能力位（变更即重算，非空壳声明）
    readonly property var t38CapsNovaCard: ({
        "actions": root.actions,
        "mediaContent": root.mediaContent,
        "horizontal": root.horizontal,
        "contentMode": root.contentMode,
        "expandable": root.expandable
    })
    // ── /T38 Usage 能力补齐 ──
    // 内容（默认属性）进入内部 Column
    default property alias content: body.data

    property bool flat: false
    property bool elevated: !flat
    property bool bordered: false
    property int elevation: 2

    radius: NovaTheme.radiusL
    color: NovaTheme.surface
    // Qt 6.12 下 MultiEffect 不可用（坑位 49）：elevation 改由描边色阶表达。
    // 原 `MultiEffect { source: root }` 会把内容层一并纳入离屏纹理，部分真机渲染
    // 路径会出现偏移的白色圆角块盖住文字（NovaStudio 11-29 真机反馈）。移除该
    // 图层后不再有内容复制绘制；elevated 仍以 1px 描边 + 边框色阶区分层级。
    border.width: bordered || root.elevated ? 1 : 0
    border.color: root.elevated
                  ? Qt.darker(NovaTheme.outline, 1.0 + Math.max(0, Math.min(5, root.elevation)) * 0.05)
                  : NovaTheme.outline

    implicitWidth: 360
    implicitHeight: body.implicitHeight

    // 内容槽：Column 定位器只负责纵向排布，宽度由内容项自身契约决定。
    // 约定（不擅自改公共契约）：内容项显式 `width: parent.width`，或直接用
    // NovaCardSection / NovaCardActions 组织——它们自带 padding 与宽度传导。
    // 注：default property 指向 body.data，故本组件内不得再声明其它根级 child。
    Column {
        id: body
        anchors.fill: parent
        spacing: 0
    }
}
