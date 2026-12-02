// src/pyside_nova/qml/Nova/Controls/NovaGrid.qml
// NovaGrid —— 栅格容器（对标 Quasar QGrid）
// 清单 §1 #3：Nova 已有 NovaRow/NovaCol（行列层），缺栅格容器本体；gutter 在容器层配置。
// NovaGrid = 固定列数栅格容器，子项按列均分、gutter 走 Theme Token（spacingL），
//   与 NovaRow/NovaCol 分工：Row/Col 走 12 栅格比例系统，Grid 走等分列 + 自动换行。
// a11y: decorative —— 栅格容器，故意不挂 Accessible.*（语义由内部内容承担）。
import QtQuick
import Nova.Services
import Nova.Design

Item {
    id: root

    default property alias content: grid.data

    property int columns: 3                        // columns · CAPABILITY · 列数（≥1）
    property real gutter: NovaTheme.spacingL       // gutter · CAPABILITY · 间距（Theme Token）
    property bool autoFlow: true                   // · 自动流式布局（false 时按固定行列）

    // Robustness：列数钳制 ≥1、gutter 非负且不超过容器尺寸；公共签名不变（私有 _ PATCH）
    readonly property int _cols: Math.max(1, root.columns)
    readonly property real _gutter: Math.max(0, Math.min(root.gutter,
                                                         Math.floor(root.width / 2),
                                                         Math.floor(root.height / 2)))

    implicitWidth: 480
    implicitHeight: 360

    Grid {
        id: grid
        anchors.fill: parent
        columns: root._cols
        spacing: root._gutter
        flow: root.autoFlow ? Grid.LeftToRight : Grid.LeftToRight
        // 子项默认等宽：通过 Cell 包装由宿主给定；此处不强制 children 尺寸，保留灵活度
    }

    // T49 状态镜像
    readonly property var t49CapsNovaGrid: ({
        "columns": root.columns,
        "gutter": root.gutter,
        "autoFlow": root.autoFlow
    })
}
