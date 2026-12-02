// src/pyside_nova/qml/Nova/Controls/NovaPopover.qml
// NovaPopover —— 锚定气泡浮层（对标 Quasar QPopover）
// 基于 NovaPopupProxy（受控 modelValue + 定位/动画/键盘全委托）的轻量封装：
// 以 anchor 目标 + content 槽直接声明气泡内容，适配信息卡/快捷操作/校验提示。
// 与 NovaContextMenu 分工：Popover 走普通点击锚定，ContextMenu 走右键；二者共用 NovaPopupProxy/NovaMenu 底座。
// a11y: semantic —— Grouping 容器，语义由浮层内部内容承担
pragma ComponentBehavior: Bound

import QtQuick
import Nova.Controls
import Nova.Services

Item {
    id: root

    property string a11yLabel: ""
    Accessible.role: Accessible.Grouping
    Accessible.name: root.a11yLabel

    // ── 上游映射（QPopover + Nova 统一）───────────────────────────
    property var target: null                      // target · CAPABILITY · 锚定元素
    property bool modelValue: false                // model-value · CAPABILITY · 受控展开态
    property bool disable: false                   // disable · CAPABILITY
    property string anchor: "bottom"               // anchor · CAPABILITY · bottom/top/left/right
    property bool noBackdropDismiss: false         // no-backdrop-dismiss · 点遮罩不关闭
    property bool noEscDismiss: false              // no-esc-dismiss · Esc 不关闭
    property real offset: 4                        // offset · 锚定偏移
    property color tint: NovaTheme.primary         // tint · 边框强调色
    readonly property bool opened: root.modelValue

    // 浮层内容槽（转发给 NovaPopupProxy）
    default property alias content: proxy.content

    signal updateModelValue(bool v)                // 对标 update:model-value
    signal beforeShow()
    signal shown()
    signal beforeHide()
    signal hidden()

    // T49 状态镜像
    readonly property var t49CapsNovaPopover: ({
        "target": root.target,
        "modelValue": root.modelValue,
        "disable": root.disable,
        "anchor": root.anchor,
        "noBackdropDismiss": root.noBackdropDismiss,
        "noEscDismiss": root.noEscDismiss,
        "offset": root.offset,
        "tint": root.tint,
        "opened": root.opened
    })

    onModelValueChanged: root.updateModelValue(root.modelValue)

    // ── 意图通道 ──────────────────────────────────────────────────
    function show() { if (!root.disable) root.modelValue = true }
    function hide() { root.modelValue = false }
    function toggle() { root.modelValue = !root.modelValue }

    NovaPopupProxy {
        id: proxy
        target: root.target
        modelValue: root.modelValue
        anchor: root.anchor
        offset: root.offset
        noBackdropDismiss: root.noBackdropDismiss
        noEscDismiss: root.noEscDismiss
        tint: root.tint
        onUpdateModelValue: function(v) { root.modelValue = v }
        onBeforeShow: root.beforeShow()
        onShown: root.shown()
        onBeforeHide: root.beforeHide()
        onHidden: root.hidden()
    }

    implicitWidth: 0
    implicitHeight: 0
}
