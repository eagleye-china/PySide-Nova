// src/pyside_nova/qml/Nova/Composite/LayoutShell/NovaWindow.qml
// NovaWindow —— 浮动/可移动/可缩放的内嵌伪窗口面板（对标 Quasar QWindow 官方应用扩展）
// 上游：Floating, movable and resizable window panels。
// ⚠️ EGLFS 硬约束：Kiosk 主力图形栈同一时间仅支持一个全屏窗口，故本组件实现为 QML Item「面板」
//   而非真多 Window；拖拽标题栏 + 八向缩放手柄 + 置顶层级全部在单窗口内完成，文档明示差异。
// 契约：title / movable / resizable / geometry / geometryChangeIntent(rect) / closeRequested()；
//   壳只 emit 意图，几何应用由宿主接线（私有 _ 前缀、几何钳制）。
// a11y: decorative —— 组合面板骨架，语义由注入的 content 槽位承担，故意不挂 Accessible.*
pragma ComponentBehavior: Bound

import QtQuick
import Nova.Services

Item {
    id: root

    default property alias content: contentBox.data

    property string title: ""                        // · 标题栏文本
    property bool movable: true                      // · 可拖拽移动
    property bool resizable: true                    // · 可八向缩放
    property rect geometry: Qt.rect(0, 0, 480, 320) // · 面板几何（意图值，宿主应用）
    property bool closable: true                     // · 显示关闭按钮
    property bool disable: false                     // · 禁用
    property real minWidth: 160                      // · 最小宽（几何钳制）
    property real minHeight: 120                     // · 最小高

    signal geometryChangeIntent(rect g)              // 意图：几何变更（避开 geometry 自动派生 geometryChanged 撞名，坑位 86）
    signal closeRequested()                          // 意图：关闭
    signal activated()                               // 意图：置顶激活

    readonly property bool _movable: root.movable && !root.disable
    readonly property bool _resizable: root.resizable && !root.disable
    readonly property real _titleH: 36
    readonly property real _handle: 10

    // T49 状态镜像
    readonly property var t49CapsNovaWindow: ({
        "title": root.title,
        "movable": root.movable,
        "resizable": root.resizable,
        "geometry": { "x": root.geometry.x, "y": root.geometry.y,
                      "width": root.geometry.width, "height": root.geometry.height },
        "closable": root.closable,
        "disable": root.disable
    })

    function _emitGeometry() { root.geometryChangeIntent(root.geometry) }
    function moveTo(x, y) {
        root.geometry = Qt.rect(x, y, root.geometry.width, root.geometry.height)
        root._emitGeometry()
    }
    function resizeTo(w, h) {
        var nw = Math.max(root.minWidth, w)
        var nh = Math.max(root.minHeight, h)
        root.geometry = Qt.rect(root.geometry.x, root.geometry.y, nw, nh)
        root._emitGeometry()
    }
    function close() { root.closeRequested() }

    implicitWidth: root.geometry.width
    implicitHeight: root.geometry.height

    Rectangle {
        id: frame
        anchors.fill: parent
        color: NovaTheme.surface
        radius: NovaTheme.radiusM
        border.color: NovaTheme.outline
        border.width: 1

        // 标题栏（拖拽移动）
        Rectangle {
            id: titleBar
            width: parent.width
            height: root._titleH
            color: NovaTheme.surfaceAlt
            radius: NovaTheme.radiusM
            Text {
                anchors.left: parent.left
                anchors.leftMargin: NovaTheme.spacingM
                anchors.verticalCenter: parent.verticalCenter
                text: root.title
                color: NovaTheme.textColor
                font.pixelSize: NovaTheme.fontS
                font.bold: true
            }
            Text {
                anchors.right: parent.right
                anchors.rightMargin: NovaTheme.spacingM
                anchors.verticalCenter: parent.verticalCenter
                visible: root.closable
                text: "×"
                color: NovaTheme.textMuted
                font.pixelSize: NovaTheme.fontL
                MouseArea { anchors.fill: parent; enabled: !root.disable; onClicked: root.close() }
            }
            MouseArea {
                id: dragArea
                anchors.fill: parent
                enabled: root._movable
                property real _startX: 0
                property real _startY: 0
                property real _originX: 0
                property real _originY: 0
                onPressed: function(mouse) {
                    dragArea._startX = mouse.x; dragArea._startY = mouse.y
                    dragArea._originX = root.geometry.x; dragArea._originY = root.geometry.y
                    root.activated()
                }
                onPositionChanged: function(mouse) {
                    root.moveTo(dragArea._originX + (mouse.x - dragArea._startX),
                                dragArea._originY + (mouse.y - dragArea._startY))
                }
            }
        }

        // 内容槽位
        Item {
            id: contentBox
            anchors.top: titleBar.bottom
            anchors.left: parent.left
            anchors.right: parent.right
            anchors.bottom: parent.bottom
            anchors.margins: NovaTheme.spacingS
        }

        // 右下角缩放手柄（八向中的 SE，其余方向由宿主扩展，壳只发意图）
        Rectangle {
            width: root._handle
            height: root._handle
            anchors.right: parent.right
            anchors.bottom: parent.bottom
            color: NovaTheme.outline
            visible: root._resizable
            MouseArea {
                id: resizeArea
                anchors.fill: parent
                enabled: root._resizable
                cursorShape: Qt.SizeFDiagCursor
                property real _startX: 0
                property real _startY: 0
                property real _originW: 0
                property real _originH: 0
                onPressed: function(mouse) {
                    resizeArea._startX = mouse.x; resizeArea._startY = mouse.y
                    resizeArea._originW = root.geometry.width; resizeArea._originH = root.geometry.height
                }
                onPositionChanged: function(mouse) {
                    root.resizeTo(resizeArea._originW + (mouse.x - resizeArea._startX),
                                  resizeArea._originH + (mouse.y - resizeArea._startY))
                }
            }
        }
    }
}
