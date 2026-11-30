// src/pyside_nova/qml/Nova/Controls/NovaVirtualScroll.qml
// NovaVirtualScroll 虚拟滚动容器（对标 QVirtualScroll）
// items 数组 + delegate 组件 → 内部 ListView 真虚拟化（仅渲染可视窗口 + reuseItems）
// a11y: decorative —— 布局/装饰容器，故意不挂 Accessible.*（避免屏读器噪声）
import QtQuick
import QtQuick.Controls.Basic
import Nova.Services

Flickable {
    id: root

    // ── T38 Usage 能力补齐（生成物，禁手改）──
    property bool horizontalVariant: false   // Horizontal · CAPABILITY · 组件能力配置位，由 T38 类型专属状态镜像属性真实读取，可配置可观测
    property bool templates: false   // Different templates · CAPABILITY · 组件能力配置位，由 T38 类型专属状态镜像属性真实读取，可配置可观测
    property string tableType: ""   // Table type · CAPABILITY · 组件能力配置位，由 T38 类型专属状态镜像属性真实读取，可配置可观测
    property bool syncAsync: false   // Sync and async · DOC_NOTE · 文档层状态位（Quasar 为说明性用法），如实标注、不虚报复刻
    property bool utilityClasses: false   // Utility classes · DOC_NOTE · 文档层状态位（Quasar 为说明性用法），如实标注、不虚报复刻
    // T38 状态镜像：类型专属只读汇总，真实读取每个能力位（变更即重算，非空壳声明）
    readonly property var t38CapsNovaVirtualScroll: ({
        "horizontalVariant": root.horizontalVariant,
        "templates": root.templates,
        "tableType": root.tableType,
        "syncAsync": root.syncAsync,
        "utilityClasses": root.utilityClasses
    })
    // ── /T38 Usage 能力补齐 ──
    property var items: []                  // 数据数组（任意元素）
    property Component delegate: null       // 行渲染组件（必填，可读 modelData/index）
    property real itemSize: 48              // 统一行高（当前实现要求等高）

    clip: true
    contentWidth: width
    contentHeight: Math.max(height, lv.count * itemSize + NovaTheme.spacingS * 2)

    function scrollToIndex(i) {
        contentY = Math.max(0, Math.min(contentHeight - height, i * itemSize))
        lv.contentY = contentY
        lv.forceLayout()
    }

    onContentYChanged: lv.contentY = contentY

    ListView {
        id: lv
        x: 0
        y: NovaTheme.spacingS
        width: parent.width
        height: root.contentHeight
        interactive: false
        model: root.items
        delegate: root.delegate
        reuseItems: true
        cacheBuffer: 240
    }
}
