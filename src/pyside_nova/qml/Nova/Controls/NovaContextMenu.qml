// src/pyside_nova/qml/Nova/Controls/NovaContextMenu.qml
// NovaContextMenu —— 右键上下文菜单（对标 Quasar QContextMenu）
// 基于 NovaMenu（contextMenu 内建右键挂接）的便捷封装：省去宿主每处手配 contextMenu/target，
// 以 items 槽直接声明菜单项；列表/表格行右键操作的标准件（清单 P1）。
// 委托原则：菜单定位/动画/键盘/auto-close 全由 NovaMenu 承担，本组件只做默认值收口与意图转发。
// a11y: semantic —— Menu，主语义由内部 NovaMenu 承担
pragma ComponentBehavior: Bound

import QtQuick
import Nova.Controls
import Nova.Services

Item {
    id: root

    property string a11yLabel: ""
    Accessible.role: Accessible.Menu
    Accessible.name: root.a11yLabel

    // ── 上游映射（QContextMenu + Nova 统一）────────────────────────
    property var target: null                      // target · CAPABILITY · 右键挂接目标（Item 或坐标点）
    property bool disable: false                   // disable · CAPABILITY
    property bool persistent: false                // persistent · 点击菜单项后不自动关闭
    property bool noEscDismiss: false              // no-esc-dismiss · Esc 不关闭
    property bool fit: true                        // fit · 菜单适配目标宽度
    property real offsetX: 0                       // · 水平偏移
    property real offsetY: 0                       // · 垂直偏移
    readonly property bool opened: menu.modelValue // 只读：当前展开态

    // 菜单项槽（直接转发给内部 NovaMenu）
    default property alias items: menu.content

    signal beforeShow()
    signal shown()
    signal beforeHide()
    signal hidden()
    signal itemTriggered(var item)                 // 菜单项点击意图（宿主可监听做命令分发）

    // T49 状态镜像
    readonly property var t49CapsNovaContextMenu: ({
        "target": root.target,
        "disable": root.disable,
        "persistent": root.persistent,
        "noEscDismiss": root.noEscDismiss,
        "fit": root.fit,
        "offsetX": root.offsetX,
        "offsetY": root.offsetY,
        "opened": root.opened
    })

    // ── 意图通道 ──────────────────────────────────────────────────
    function show() { if (!root.disable) menu.show() }
    function hide() { menu.hide() }
    function toggle() { root.opened ? root.hide() : root.show() }

    NovaMenu {
        id: menu
        contextMenu: true
        target: root.target
        autoClose: !root.persistent
        persistent: root.persistent
        noEscDismiss: root.noEscDismiss
        fit: root.fit
        offset: Qt.point(root.offsetX, root.offsetY)
        modelValue: false
        visible: !root.disable ? menu.modelValue : false
        onBeforeShow: root.beforeShow()
        onShown: root.shown()
        onBeforeHide: root.beforeHide()
        onHidden: root.hidden()
        Component.onCompleted: {
            // 菜单项 clicked 意图透传：扫描直接子项的 clicked 信号（存在即挂接）
            for (var i = 0; i < menu.content.length; i++) {
                (function(item) {
                    if (item && item.clicked) {
                        item.clicked.connect(function() { root.itemTriggered(item) })
                    }
                })(menu.content[i])
            }
        }
    }

    implicitWidth: 0
    implicitHeight: 0
}
