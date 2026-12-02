// src/pyside_nova/qml/Nova/Controls/NovaPanel.qml
// NovaPanel —— 通用面板容器（对标 Quasar QPanel）
// 轻量面板：带可选标题栏、边框、圆角、可折叠的通用内容容器；
// 与 NovaDrawerPanel（LayoutShell 抽屉面板）分工：Panel 是内联通用面板，DrawerPanel 是侧滑骨架。
// 与 NovaCard 分工：Card 强调卡片阴影层级，Panel 强调折叠与标题栏工具区。
// a11y: decorative —— 通用面板容器，故意不挂 Accessible.*（语义由内部内容承担）。
import QtQuick
import Nova.Services
import Nova.Design

Item {
    id: root

    default property alias content: body.data

    property string title: ""                      // · 面板标题
    property string subtitle: ""                   // · 副标题
    property bool collapsible: false               // · 可折叠
    property bool collapsed: false                 // · 折叠态（受控）
    property int padding: NovaTheme.spacingM       // · 内边距
    property color borderColor: NovaTheme.outline  // · 边框色
    property bool bordered: true                   // · 显示边框
    property int radius: NovaTheme.radiusM         // · 圆角

    signal collapseRequested(bool collapsed)       // 折叠意图（对标 update:collapsed）

    readonly property int _pad: Math.max(0, Math.min(root.padding,
                                                     Math.floor(root.width / 2),
                                                     Math.floor(root.height / 2)))
    readonly property bool _expanded: !(root.collapsible && root.collapsed)
    readonly property bool _hasHeader: root.title !== "" || root.subtitle !== "" || root.collapsible

    implicitWidth: 360
    implicitHeight: 240

    function toggleCollapse() {
        if (!root.collapsible)
            return
        root.collapsed = !root.collapsed
        root.collapseRequested(root.collapsed)
    }

    Rectangle {
        anchors.fill: parent
        radius: root.radius
        color: NovaTheme.surface
        border.width: root.bordered ? 1 : 0
        border.color: root.borderColor
    }

    Column {
        anchors.fill: parent
        anchors.margins: root._pad + (root.bordered ? 1 : 0)
        spacing: 8

        // 标题栏
        Item {
            visible: root._hasHeader
            width: parent.width
            height: root._hasHeader ? Math.max(24, headerCol.implicitHeight) : 0
            Column {
                id: headerCol
                width: parent.width - (root.collapsible ? 30 : 0)
                Text {
                    visible: root.title !== ""
                    width: parent.width
                    text: root.title
                    color: NovaTheme.textColor
                    font.pixelSize: NovaTheme.fontL
                    font.weight: Font.DemiBold
                    elide: Text.ElideRight
                }
                Text {
                    visible: root.subtitle !== ""
                    width: parent.width
                    text: root.subtitle
                    color: NovaTheme.textMuted
                    font.pixelSize: NovaTheme.fontS
                    elide: Text.ElideRight
                }
            }
            Text {
                visible: root.collapsible
                anchors.right: parent.right
                anchors.verticalCenter: parent.verticalCenter
                text: root.collapsed ? "▸" : "▾"
                color: NovaTheme.textMuted
                font.pixelSize: 16
            }
            MouseArea {
                visible: root.collapsible
                anchors.fill: parent
                cursorShape: Qt.PointingHandCursor
                onClicked: root.toggleCollapse()
            }
        }

        // 内容体
        Item {
            id: body
            width: parent.width
            visible: root._expanded
            height: root._expanded
                    ? Math.max(0, parent.height - (root._hasHeader ? Math.max(24, headerCol.implicitHeight) + 8 : 0))
                    : 0
        }
    }

    // T49 状态镜像
    readonly property var t49CapsNovaPanel: ({
        "title": root.title,
        "subtitle": root.subtitle,
        "collapsible": root.collapsible,
        "collapsed": root.collapsed,
        "padding": root.padding,
        "borderColor": root.borderColor,
        "bordered": root.bordered,
        "radius": root.radius
    })
}
