// src/pyside_nova/qml/Nova/Controls/NovaPageContainer.qml
// NovaPageContainer —— 页面根容器（对标 Quasar QPageContainer）
// QLayout 内包裹 QPage 的根容器；NovaLayout 象限体系中的页面区显式包装器，
// 供需要独立于 NovaLayout 自行管理页面栈的宿主使用（多页面切换 / StackView 根）。
// 与 NovaPage 分工：Page 是单页内容包装（含 padding），PageContainer 是页面栈的根容器（可容纳多 Page）。
// a11y: decorative —— 页面栈根容器，故意不挂 Accessible.*（避免屏读器噪声），语义由内部页面承担。
import QtQuick
import Nova.Services

Item {
    id: root

    default property alias content: body.data

    property int padding: 0                        // · 内边距（容器级，传给页面栈）
    property bool clipContent: true                // · 越界裁剪

    // Robustness：padding 极端非法入参钳制（负数/超大值），几何稳态；公共签名不变（私有 _ PATCH）
    readonly property int _pad: Math.max(0, Math.min(root.padding,
                                                     Math.floor(root.width / 2),
                                                     Math.floor(root.height / 2)))

    implicitWidth: 400
    implicitHeight: 300
    clip: root.clipContent

    Item {
        id: body
        anchors {
            fill: parent
            margins: root._pad
        }
    }

    // T49 状态镜像
    readonly property var t49CapsNovaPageContainer: ({
        "padding": root.padding,
        "clipContent": root.clipContent
    })
}
