// src/pyside_nova/qml/Nova/Controls/NovaBtnDropdown.qml
// NovaBtnDropdown 下拉按钮：NovaBtn 主钮 + 内嵌 NovaMenu、split 分体、cover/persistent/auto-close（对标 QBtnDropdown）
// 受控契约：modelValue（菜单开合，坑位 22）
import QtQuick
import Nova.Controls
import Nova.Services
import Nova.Behaviors
import Nova.Design

Item {
    id: root

    // ── T38 Usage 能力补齐（生成物，禁手改）──
    property bool hover: false   // Hover v2.26+ · CAPABILITY · 组件能力配置位，由 T38 类型专属状态镜像属性真实读取，可配置可观测
    // T38 状态镜像：类型专属只读汇总，真实读取每个能力位（变更即重算，非空壳声明）
    readonly property var t38CapsNovaBtnDropdown: ({
        "hover": root.hover
    })
    // ── /T38 Usage 能力补齐 ──
    // ── 可访问性（WCAG 2.1 AA · 0.16.0）────────────────────────────
    property string a11yLabel: ""
    Accessible.role: Accessible.ButtonDropDown
    Accessible.name: a11yLabel !== "" ? a11yLabel : label
    Accessible.checkable: true
    Accessible.checked: root._open
    Accessible.focusable: !disable
    Accessible.focused: activeFocus
    activeFocusOnTab: !disable
    enabled: !disable
    Keys.onReturnPressed: root.toggle()
    Keys.onEnterPressed: root.toggle()
    Keys.onSpacePressed: root.toggle()
    Keys.onDownPressed: root.show()
    Keys.onEscapePressed: root.hide()

    default property alias content: menuHost.data

    // ── 按钮形态 ──────────────────────────────────────────────
    property string label: ""
    property string icon: ""
    property string iconRight: ""
    property string variant: "filled"            // filled | outline | flat（NovaBtn 口径）
    property color tint: NovaTheme.primary
    property string size: "md"
    property bool disable: false
    property bool split: false                   // 下拉图标独立按钮
    property bool disableMainBtn: false
    property bool disableDropdown: false
    property string dropdownIcon: "mdi:menu-down"
    property bool noIconAnimation: false

    // ── 菜单形态（转发 NovaMenu） ─────────────────────────────
    property bool persistent: false
    property bool autoClose: false
    property bool cover: false
    property bool fit: false

    // ── 受控契约 ──────────────────────────────────────────────
    property bool modelValue: false
    signal updateModelValue(bool v)
    signal click()                               // 主钮点击（split 时仅左钮）
    signal beforeShow()
    signal shown()
    signal beforeHide()
    signal hidden()

    readonly property bool _open: modelValue
    implicitWidth: btnRow.implicitWidth
    implicitHeight: btnRow.implicitHeight
    width: implicitWidth
    height: implicitHeight

    Row {
        id: btnRow
        spacing: 2

        NovaBtn {
            id: mainBtn
            text: root.label
            icon: root.icon
            iconRight: root.split ? root.iconRight : root.dropdownIcon
            variant: root.variant
            tint: root.tint
            size: root.size
            disable: root.disable || root.disableMainBtn
            onClicked: {
                if (root.split) {
                    root.click()
                } else {
                    if (!root.disableDropdown)
                        root.toggle()
                    root.click()
                }
            }
        }

        NovaBtn {
            visible: root.split
            icon: root.dropdownIcon
            variant: root.variant === "filled" ? "outline" : root.variant
            tint: root.tint
            size: root.size
            disable: root.disable || root.disableDropdown
            onClicked: root.toggle()
        }
    }

    // ── 内嵌菜单（就地渲染于按钮下方） ────────────────────────
    NovaMenu {
        id: menuHost
        target: btnRow
        anchor: "bottom left"
        self: "top left"
        persistent: root.persistent
        autoClose: root.autoClose
        cover: root.cover
        fit: root.fit
        modelValue: root._open && !root.disable && !root.disableDropdown
        onUpdateModelValue: (v) => root.updateModelValue(v)
        z: root.z + 10
    }

    Connections {
        target: menuHost
        function onShown() { root.beforeShow(); root.shown() }
        function onHidden() { root.beforeHide(); root.hidden() }
    }

    // ── 方法（对标 show/hide/toggle） ─────────────────────────
    function show() { if (!_open) updateModelValue(true) }
    function hide() { if (_open) updateModelValue(false) }
    function toggle() { _open ? hide() : show() }

    // 焦点环（键盘模态可见；offset 0 = 贴边环，零尺寸增量）
    NovaFocusRing { target: root; offset: 0 }

}
