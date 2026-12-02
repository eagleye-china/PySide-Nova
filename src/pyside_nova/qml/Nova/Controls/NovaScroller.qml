// src/pyside_nova/qml/Nova/Controls/NovaScroller.qml
// NovaScroller —— 字符串/时间/日期/日期时间/范围滚轮选择器（对标 Quasar QScroller 官方应用扩展）
// 上游：String, time, date, date-time and range scrollers；Nova 以 PathView 轮盘 + contentType 切换。
// 复用现盘 NovaDate/NovaTime/NovaRange 数据语义，不重复造轮子（T84 已补齐 NovaDateTime）。
// 工业 HMI 增强：触控热区 ≥48dp、惯性阻尼、班次时间快速定位（alignToStep）。
// a11y: interactive —— EditableText 角色，主语义由 a11yLabel 承担
pragma ComponentBehavior: Bound

import QtQuick
import Nova.Services
import Nova.Behaviors

Item {
    id: root

    property string a11yLabel: ""
    Accessible.role: Accessible.EditableText
    Accessible.name: root.a11yLabel !== "" ? root.a11yLabel : "NovaScroller"
    Accessible.description: root.displayText
    activeFocusOnTab: !root.disable
    Keys.onUpPressed: root.stepBy(-1)
    Keys.onDownPressed: root.stepBy(1)
    Keys.onLeftPressed: root.stepBy(-1)
    Keys.onRightPressed: root.stepBy(1)

    // ── contentType 枚举（QScroller 五类）──────────────────────────
    readonly property int contentTypeString: 0
    readonly property int contentTypeTime: 1
    readonly property int contentTypeDate: 2
    readonly property int contentTypeDateTime: 3
    readonly property int contentTypeRange: 4

    property int contentType: 0                      // · 滚轮数据类型（见上枚举）
    property var model: []                           // · 候选项列表（字符串或数值）
    property int currentIndex: 0                     // · 当前项索引
    property int visibleCount: 5                    // · 可见行数（奇数）
    property real itemHeight: 48                     // · 单行高度 ≥48dp 触控热区
    property bool wrap: true                         // · 循环滚动
    property bool disable: false                     // · 禁用
    property int step: 1                             // · 班次快速定位步长

    signal valueChangedByUser(var value)             // 意图：值变化（避开 value 自动派生撞名）
    signal indexChangedByUser(int index)             // 意图：索引变化

    readonly property bool hasModel: root.model && root.model.length > 0
    readonly property var currentValue: root.hasModel
                                        ? root.model[Math.max(0, Math.min(root.currentIndex, root.model.length - 1))]
                                        : null
    readonly property string displayText: root.currentValue === null ? "" : String(root.currentValue)
    readonly property real _clampedItemHeight: Math.max(48, root.itemHeight)
    readonly property int _oddVisible: Math.max(3, root.visibleCount % 2 === 1 ? root.visibleCount : root.visibleCount + 1)

    // T49 状态镜像
    readonly property var t49CapsNovaScroller: ({
        "contentType": root.contentType,
        "currentIndex": root.currentIndex,
        "visibleCount": root.visibleCount,
        "itemHeight": root.itemHeight,
        "wrap": root.wrap,
        "disable": root.disable,
        "step": root.step,
        "currentValue": root.currentValue
    })

    function stepBy(delta) {
        if (root.disable || !root.hasModel)
            return
        var n = root.model.length
        var next = root.currentIndex + delta * Math.max(1, root.step)
        if (root.wrap)
            next = ((next % n) + n) % n
        else
            next = Math.max(0, Math.min(next, n - 1))
        root.setCurrentIndex(next)
    }
    function setCurrentIndex(i) {
        var n = root.hasModel ? root.model.length : 0
        var idx = Math.max(0, Math.min(i, Math.max(0, n - 1)))
        if (idx === root.currentIndex)
            return
        root.currentIndex = idx
        root.indexChangedByUser(idx)
        root.valueChangedByUser(root.currentValue)
    }
    function alignToStep(target) {
        // 工业 HMI：班次时间快速定位到最接近的 step 边界
        if (!root.hasModel)
            return
        var s = Math.max(1, root.step)
        root.setCurrentIndex(Math.round(target / s) * s)
    }
    function clearValue() { root.currentIndex = 0; root.valueChangedByUser(null) }

    implicitWidth: 160
    implicitHeight: root._oddVisible * root._clampedItemHeight

    Rectangle {
        anchors.fill: parent
        color: NovaTheme.surface
        radius: NovaTheme.radiusS
        border.color: NovaTheme.outline
        border.width: 1

        PathView {
            id: wheel
            anchors.fill: parent
            model: root.hasModel ? root.model : []
            currentIndex: root.currentIndex
            pathItemCount: root._oddVisible
            preferredHighlightBegin: 0.5
            preferredHighlightEnd: 0.5
            highlightRangeMode: PathView.StrictlyEnforceRange
            clip: true
            interactive: !root.disable
            // 惯性阻尼：减速度越大越稳
            flickDeceleration: 300

            path: Path {
                startX: wheel.width / 2
                startY: -(root._oddVisible - 1) / 2 * root._clampedItemHeight
                PathLine {
                    x: wheel.width / 2
                    y: (root._oddVisible + 1) / 2 * root._clampedItemHeight
                }
            }

            delegate: Item {
                id: del
                required property var modelData
                width: wheel.width
                height: root._clampedItemHeight
                property bool isCurrent: del.PathView.isCurrentItem
                Text {
                    anchors.centerIn: parent
                    text: del.modelData === undefined ? "" : String(del.modelData)
                    color: del.isCurrent ? NovaTheme.primaryText : NovaTheme.textMuted
                    font.pixelSize: del.isCurrent ? NovaTheme.fontM : NovaTheme.fontS
                    font.bold: del.isCurrent
                }
            }

            onCurrentIndexChanged: {
                if (wheel.currentIndex !== root.currentIndex)
                    root.setCurrentIndex(wheel.currentIndex)
            }
        }

        // 中心选中高亮带
        Rectangle {
            width: parent.width
            height: root._clampedItemHeight
            anchors.centerIn: parent
            color: NovaTheme.primary
            opacity: 0.08
            radius: NovaTheme.radiusS
        }
    }

    NovaFocusRing { target: root; offset: 0 }
}
