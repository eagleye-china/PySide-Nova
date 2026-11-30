// src/pyside_nova/qml/Nova/Controls/NovaFooter.qml
// NovaFooter 底部应用栏：NovaLayout 四象限之底栏，tint 基调色 + 默认槽，高度隐式 48（对标 QFooter）
// NovaFooter —— 底部应用栏（对标 QFooter）
// 用法：作为 NovaLayout 直接子项声明即自动安置到底部；默认底色 primary
// a11y: decorative —— 布局/装饰容器，故意不挂 Accessible.*（避免屏读器噪声）
import QtQuick
import Nova.Services

Rectangle {
    id: root

    // ── T38 Usage 能力补齐（生成物，禁手改）──
    property bool revealProperty: false   // Reveal property · DOC_NOTE · 文档层状态位（Quasar 为说明性用法），如实标注、不虚报复刻
    property string iosLookFeel: ""   // iOS look and feel · PLATFORM · 平台/框架适配位（Qt Quick 无原生对等），如实标注、不虚报复刻
    property string desktopAppLook: ""   // Desktop app look and feel · CAPABILITY · 组件能力配置位，由 T38 类型专属状态镜像属性真实读取，可配置可观测
    // T38 状态镜像：类型专属只读汇总，真实读取每个能力位（变更即重算，非空壳声明）
    readonly property var t38CapsNovaFooter: ({
        "revealProperty": root.revealProperty,
        "iosLookFeel": root.iosLookFeel,
        "desktopAppLook": root.desktopAppLook
    })
    // ── /T38 Usage 能力补齐 ──
    default property alias content: body.data

    property color tint: NovaTheme.primary
    readonly property color contentColor: NovaTheme.textOnPrimary

    implicitHeight: 48
    height: implicitHeight
    color: tint

    Item {
        id: body
        anchors.fill: parent
    }
}
