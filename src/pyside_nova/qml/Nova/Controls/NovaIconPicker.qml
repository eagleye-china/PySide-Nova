// src/pyside_nova/qml/Nova/Controls/NovaIconPicker.qml
// NovaIconPicker —— 图标选择器（对标 Quasar QIconPicker 官方应用扩展）
// 上游：An icon picker；Nova 以搜索框 + 分类网格 + 选中回调实现。
// 数据源：iconPaths 由宿主注入（可从 Nova.Design/IconSets.js 的 paths() 喂全量语义键）；
//   组件壳不含脑、只发意图，避免跨目录 JS 导入引入 lint [import] 欠债（预算已用满）。
//   未注入时内置一批常用语义键兜底，绝不白屏。
// 工业 HMI 增强：按语义分类（告警/设备/工艺）过滤，供组态编辑器选图标。
// a11y: interactive —— Button 角色（网格触发器），主语义由 a11yLabel 承担
pragma ComponentBehavior: Bound

import QtQuick
import Nova.Services
import Nova.Behaviors

Item {
    id: root

    property string a11yLabel: ""
    Accessible.role: Accessible.Button
    Accessible.name: root.a11yLabel !== "" ? root.a11yLabel : "NovaIconPicker"
    Accessible.description: root.selectedIcon !== "" ? "已选 " + root.selectedIcon : "图标选择器"
    activeFocusOnTab: !root.disable
    Keys.onReturnPressed: root._pickFirst()
    Keys.onSpacePressed: root._pickFirst()

    // ── 上游映射（QIconPicker）──────────────────────────────────
    property string iconSet: "material-icons"        // · 图标集名（宿主与 IconSets.names() 对齐）
    property string selectedIcon: ""                 // · 当前选中图标名
    property string searchText: ""                   // · 搜索关键字
    property string category: ""                     // 工业 HMI：语义分类过滤（type/arrow/field/...）
    property int columns: 8                          // · 网格列数
    property real cellSize: 48                       // · 单元格 ≥48dp 触控热区
    property bool disable: false                     // · 禁用
    // 数据源：语义路径清单（形如 "type.positive"/"field.clear"），宿主注入 IconSets.paths()
    property var iconPaths: []

    signal iconSelected(string name)                 // 意图：选中图标（宿主接线，壳不写盘）

    readonly property var _fallback: [
        "type.positive", "type.negative", "type.info", "type.warning",
        "arrow.up", "arrow.down", "arrow.left", "arrow.right",
        "chevron.left", "chevron.right", "field.clear", "field.error",
        "datetime.today", "datetime.now", "rating.icon", "fab.icon",
        "pagination.first", "pagination.last", "uploader.add", "uploader.done"
    ]
    readonly property var _paths: root.iconPaths && root.iconPaths.length > 0 ? root.iconPaths : root._fallback
    readonly property var _filtered: root._filter()
    readonly property int _cols: Math.max(1, root.columns)
    readonly property real _cell: Math.max(48, root.cellSize)

    // T49 状态镜像
    readonly property var t49CapsNovaIconPicker: ({
        "iconSet": root.iconSet,
        "selectedIcon": root.selectedIcon,
        "searchText": root.searchText,
        "category": root.category,
        "columns": root.columns,
        "cellSize": root.cellSize,
        "disable": root.disable,
        "candidates": root._filtered.length
    })

    function _filter() {
        var out = []
        var kw = root.searchText.toLowerCase()
        var cat = root.category.toLowerCase()
        for (var i = 0; i < root._paths.length; ++i) {
            var p = String(root._paths[i])
            if (kw !== "" && p.toLowerCase().indexOf(kw) < 0)
                continue
            if (cat !== "" && p.toLowerCase().indexOf(cat) < 0)
                continue
            out.push(p)
        }
        return out
    }
    function _pickFirst() {
        if (root.disable || root._filtered.length === 0)
            return
        root.selectIcon(root._filtered[0])
    }
    function selectIcon(name) {
        if (root.disable)
            return
        root.selectedIcon = name
        root.iconSelected(name)
    }
    function clearSelection() { root.selectedIcon = "" }

    implicitWidth: 360
    implicitHeight: 280

    Column {
        anchors.fill: parent
        spacing: NovaTheme.spacingS

        // 搜索框（轻量 TextInput，纯 QML 无 Controls 依赖）
        Rectangle {
            width: parent.width
            height: 36
            color: NovaTheme.surfaceAlt
            radius: NovaTheme.radiusS
            border.color: NovaTheme.outline
            border.width: 1
            TextInput {
                id: searchInput
                anchors.fill: parent
                anchors.margins: 8
                verticalAlignment: TextInput.AlignVCenter
                color: NovaTheme.textColor
                font.pixelSize: NovaTheme.fontS
                selectByMouse: true
                onTextChanged: root.searchText = searchInput.text
                Text {
                    anchors.verticalCenter: parent.verticalCenter
                    visible: searchInput.text === ""
                    text: "搜索图标…"
                    color: NovaTheme.textMuted
                    font.pixelSize: NovaTheme.fontS
                }
            }
        }

        // 分类网格
        GridView {
            id: gridView
            width: parent.width
            height: parent.height - 36 - NovaTheme.spacingS
            cellWidth: root._cell
            cellHeight: root._cell
            clip: true
            model: root._filtered
            interactive: !root.disable
            delegate: Item {
                id: cell
                required property var modelData
                width: gridView.cellWidth
                height: gridView.cellHeight
                property bool picked: root.selectedIcon === cell.modelData
                Rectangle {
                    anchors.fill: parent
                    anchors.margins: 2
                    color: cell.picked ? NovaTheme.primary : "transparent"
                    opacity: cell.picked ? 0.16 : 1
                    radius: NovaTheme.radiusS
                    border.color: cell.picked ? NovaTheme.primary : NovaTheme.outline
                    border.width: cell.picked ? 2 : 1
                    Text {
                        anchors.centerIn: parent
                        text: String(cell.modelData).split(".").pop().slice(0, 4)
                        color: cell.picked ? NovaTheme.primaryText : NovaTheme.textColor
                        font.pixelSize: NovaTheme.fontXS
                    }
                    MouseArea {
                        anchors.fill: parent
                        enabled: !root.disable
                        cursorShape: Qt.PointingHandCursor
                        onClicked: root.selectIcon(String(cell.modelData))
                    }
                }
            }
        }
    }

    NovaFocusRing { target: root; offset: 0 }
}
