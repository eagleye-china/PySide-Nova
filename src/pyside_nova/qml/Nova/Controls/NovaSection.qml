// src/pyside_nova/qml/Nova/Controls/NovaSection.qml
// NovaSection —— 语义分区容器（对标 Quasar QSection）
// 内容区块/语义化分区，用于把表单、卡片、报表切分为带标题的独立区块；
// 与 NovaCardSection 分工：CardSection 隶属卡片内部，Section 是页面级通用分区。
// a11y: decorative —— 语义分区容器，故意不挂 Accessible.*（语义由内部内容承担）。
import QtQuick
import Nova.Services
import Nova.Design

Item {
    id: root

    default property alias content: body.data

    property string title: ""                      // · 分区标题（空则不显示标题栏）
    property int padding: NovaTheme.spacingL       // · 内边距
    property int spacing: NovaTheme.spacingS       // · 标题与内容间距
    property color dividerColor: NovaTheme.outline // · 标题下划线色

    readonly property int _pad: Math.max(0, Math.min(root.padding,
                                                     Math.floor(root.width / 2),
                                                     Math.floor(root.height / 2)))
    readonly property bool _hasTitle: root.title !== ""

    implicitWidth: 400
    implicitHeight: 240

    Column {
        anchors.fill: parent
        anchors.margins: root._pad
        spacing: root.spacing

        Column {
            visible: root._hasTitle
            width: parent.width
            spacing: 4
            Text {
                width: parent.width
                text: root.title
                color: NovaTheme.textColor
                font.pixelSize: NovaTheme.fontL
                font.weight: Font.DemiBold
                elide: Text.ElideRight
            }
            Rectangle {
                width: parent.width
                height: 1
                color: root.dividerColor
            }
        }

        Item {
            id: body
            width: parent.width
            height: Math.max(0, parent.height - (root._hasTitle ? root._titleH + root.spacing : 0))
        }
    }

    readonly property real _titleH: NovaTheme.fontL + 8

    // T49 状态镜像
    readonly property var t49CapsNovaSection: ({
        "title": root.title,
        "padding": root.padding,
        "spacing": root.spacing,
        "dividerColor": root.dividerColor
    })
}
