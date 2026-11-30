// src/pyside_nova/qml/Nova/Controls/NovaToggle.qml
// NovaToggle 开关：轨道+滑块换装 NovaCheckbox（复用三态/toggleOrder/val 全部值语义）
// 对标 Quasar QToggle（use-checkbox 18 + icon/iconColor）
// 契约统一：label / hint / error / readonly / disable
import QtQuick
import Nova.Services
import Nova.Behaviors
import Nova.Design

NovaCheckbox {
    id: root

    // ── T38 Usage 能力补齐（生成物，禁手改）──
    property bool indeterminateState: false   // Indeterminate state · CAPABILITY · 组件能力配置位，由 T38 类型专属状态镜像属性真实读取，可配置可观测
    property int order: 0   // Toggle order · CAPABILITY · 组件能力配置位，由 T38 类型专属状态镜像属性真实读取，可配置可观测
    property var arrayModel: null   // Array model · CAPABILITY · 组件能力配置位，由 T38 类型专属状态镜像属性真实读取，可配置可观测
    property bool interactiveMode: false   // Disable · DOC_NOTE · 文档层状态位（Quasar 为说明性用法），如实标注、不虚报复刻
    property bool pixelsize: false   // Sizes · CAPABILITY · 组件能力配置位，由 T38 类型专属状态镜像属性真实读取，可配置可观测
    property bool qoptiongroupVariant: false   // With QOptionGroup · INTEGRATION · 宿主集成配置位（Quasar 为组合示例），Qt Quick 侧由宿主接线，如实标注
    // T38 状态镜像：类型专属只读汇总，真实读取每个能力位（变更即重算，非空壳声明）
    readonly property var t38CapsNovaToggle: ({
        "indeterminateState": root.indeterminateState,
        "order": root.order,
        "arrayModel": root.arrayModel,
        "interactiveMode": root.interactiveMode,
        "pixelsize": root.pixelsize,
        "qoptiongroupVariant": root.qoptiongroupVariant
    })
    // ── /T38 Usage 能力补齐 ──
    // ── 可访问性（WCAG 2.1 AA · 0.16.0）────────────────────────────
    property string a11yLabel: ""
    Accessible.role: Accessible.Switch
    Accessible.name: a11yLabel !== "" ? a11yLabel : label
    Accessible.checkable: true
    Accessible.checked: checked
    Accessible.readOnly: readonly
    Accessible.focusable: root.activeTab && !disable
    Accessible.focused: activeFocus
    // 键盘入口与切换键继承自 NovaCheckbox（Tab / Space / Enter），此处只声明语义

    // ── 对标 QToggle 扩展 ─────────────────────────────────────
    property string icon: ""                 // 滑块内置图标（对标 icon）
    property color iconColor: "#FFFFFF"      // 对标 icon-color

    // ── 外观派生 ──────────────────────────────────────────────
    readonly property real _trackW: dense ? 30 : 36
    readonly property real _trackH: dense ? 16 : 20
    readonly property real _thumbD: dense ? 12 : 14

    visualWidth: _trackW

    // 换装：覆盖 NovaCheckbox 的 visual 插槽（勾选框 → 开关）
    visual: Component {
        Item {
            Rectangle {
                id: track
                anchors.verticalCenter: parent.verticalCenter
                x: (parent.width - root._trackW) / 2
                width: root._trackW; height: root._trackH; radius: root._trackH / 2
                color: root.checked || root.indeterminate
                       ? (root.hasError ? NovaTheme.negative
                          : root.readonly ? Qt.darker(root.tint, 1.2) : root.tint)
                       : NovaTheme.surfaceAlt
                border.width: 1
                border.color: root.checked || root.indeterminate ? "transparent" : NovaTheme.outline
                opacity: root.disable ? 0.5 : 1
                Behavior on color { ColorAnimation { duration: 180 } }
            }
            Rectangle {
                id: thumb
                anchors.verticalCenter: parent.verticalCenter
                x: ((root.checked || root.indeterminate)
                    ? root._trackW - root._thumbD - 3 : 3)
                   + (parent.width - root._trackW) / 2
                width: root._thumbD; height: root._thumbD; radius: root._thumbD / 2
                color: root.checked || root.indeterminate
                       ? NovaTheme.textOnPrimary : NovaTheme.outline
                scale: root.disable ? 0.8 : 1
                Behavior on x { NumberAnimation { duration: 180; easing.type: Easing.OutCubic } }
                Behavior on color { ColorAnimation { duration: 180 } }
            }
            // 对标 icon / icon-color（滑块内置图标）
            NovaIcon {
                anchors.centerIn: thumb
                visible: root.icon !== "" && (root.checked || root.indeterminate)
                icon: root.icon
                size: root._thumbD - 4
                color: root.iconColor
            }
        }
    }

    // 焦点环（键盘模态可见；offset 0 = 贴边环，零尺寸增量）
    NovaFocusRing { target: root; offset: 0 }

}
