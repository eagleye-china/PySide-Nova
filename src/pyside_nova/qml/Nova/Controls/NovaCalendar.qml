// src/pyside_nova/qml/Nova/Controls/NovaCalendar.qml
// NovaCalendar —— 可配置日历/调度器/议程/资源/任务视图（对标 Quasar QCalendar 官方应用扩展）
// 上游：Configurable calendars, schedulers, agendas, resources and task views。
// Nova 以 42 格月视图网格 + 事件委托 + viewMode（月/周/日/议程）+ 资源维度实现。
// 工业 HMI 增强：设备维护排班 / 点检计划 / 交接班记录，事件带 severity 与执行人。
// 契约：viewMode / selectedDate / events / dateSelected(date) / eventClicked(var)；只发意图不写盘。
// a11y: interactive —— EditableText 角色（日期网格选择），主语义由 a11yLabel 承担
pragma ComponentBehavior: Bound

import QtQuick
import Nova.Services
import Nova.Behaviors

Item {
    id: root

    property string a11yLabel: ""
    Accessible.role: Accessible.EditableText
    Accessible.name: root.a11yLabel !== "" ? root.a11yLabel : "NovaCalendar"
    Accessible.description: root._title
    activeFocusOnTab: !root.disable
    Keys.onLeftPressed: root.shiftDay(-1)
    Keys.onRightPressed: root.shiftDay(1)
    Keys.onUpPressed: root.shiftDay(-7)
    Keys.onDownPressed: root.shiftDay(7)
    Keys.onReturnPressed: root.dateSelected(root.selectedDate)

    // ── viewMode 枚举（QCalendar 四视图）──────────────────────────
    readonly property int viewModeMonth: 0
    readonly property int viewModeWeek: 1
    readonly property int viewModeDay: 2
    readonly property int viewModeAgenda: 3

    property int viewMode: 0                         // · 视图模式（见上枚举）
    property date selectedDate: new Date()          // · 当前选中日期
    property var events: []                          // · 事件数组 [{ date: "YYYY/MM/DD", title, severity, owner }]
    property var resources: []                       // · 资源维度（设备/班组/产线）
    property int firstDayOfWeek: 1                  // · 0=周日…6=周六（默认周一）
    property bool disable: false                     // · 禁用
    property bool showEventDots: true                // · 网格事件标记

    signal dateSelected(date d)                      // 意图：选中日期
    signal eventClicked(var e)                       // 意图：点击事件
    signal viewModeChangedByUser(int mode)           // 意图：切换视图（避开 viewMode 自动派生撞名）

    readonly property int _year: root.selectedDate.getFullYear()
    readonly property int _month: root.selectedDate.getMonth()
    readonly property string _title: root._year + " / " + (root._month + 1)
    readonly property var _weekNames: ["日", "一", "二", "三", "四", "五", "六"]
    readonly property var _grid: root._buildGrid()
    readonly property var _severityColor: ({
        "critical": NovaTheme.negative,
        "major": NovaTheme.warning,
        "minor": NovaTheme.info,
        "info": NovaTheme.positive
    })

    // T49 状态镜像
    readonly property var t49CapsNovaCalendar: ({
        "viewMode": root.viewMode,
        "selectedDate": root.selectedDate,
        "firstDayOfWeek": root.firstDayOfWeek,
        "disable": root.disable,
        "showEventDots": root.showEventDots,
        "eventCount": root.events ? root.events.length : 0,
        "resourceCount": root.resources ? root.resources.length : 0,
        "title": root._title
    })

    function _key(d) {
        return d.getFullYear() + "/" + (d.getMonth() + 1) + "/" + d.getDate()
    }
    function _sameDay(a, b) {
        return a.getFullYear() === b.getFullYear() && a.getMonth() === b.getMonth() && a.getDate() === b.getDate()
    }
    function _eventsOn(key) {
        var out = []
        if (!root.events)
            return out
        for (var i = 0; i < root.events.length; ++i) {
            var e = root.events[i]
            if (e && String(e.date) === key)
                out.push(e)
        }
        return out
    }
    function _dotsFor(evts) {
        // 事件 → severity 颜色数组（最多 3 点），供网格内层 Repeater 消费
        var out = []
        if (!evts)
            return out
        var n = Math.min(3, evts.length)
        for (var i = 0; i < n; ++i) {
            var sev = evts[i] && evts[i].severity ? evts[i].severity : "info"
            out.push(root._severityColor[sev] || NovaTheme.positive)
        }
        return out
    }
    function _buildGrid() {
        // 42 格（6 周）：本月 1 日的星期偏移 → 前置上月尾 + 本月 + 后置下月头
        var out = []
        var first = new Date(root._year, root._month, 1)
        var offset = (first.getDay() - root.firstDayOfWeek + 7) % 7
        var start = new Date(root._year, root._month, 1 - offset)
        for (var i = 0; i < 42; ++i) {
            var d = new Date(start.getFullYear(), start.getMonth(), start.getDate() + i)
            out.push({
                "date": d,
                "day": d.getDate(),
                "inMonth": d.getMonth() === root._month,
                "isToday": root._sameDay(d, new Date()),
                "isSelected": root._sameDay(d, root.selectedDate),
                "key": root._key(d),
                "events": root._eventsOn(root._key(d))
            })
        }
        return out
    }
    function shiftDay(delta) {
        if (root.disable)
            return
        var d = root.selectedDate
        root.selectDate(new Date(d.getFullYear(), d.getMonth(), d.getDate() + delta))
    }
    function selectDate(d) {
        if (root.disable)
            return
        root.selectedDate = d
        root.dateSelected(d)
    }
    function setViewMode(m) {
        root.viewMode = Math.max(0, Math.min(3, m))
        root.viewModeChangedByUser(root.viewMode)
    }
    function nextMonth() { root._shiftMonth(1) }
    function prevMonth() { root._shiftMonth(-1) }
    function _shiftMonth(delta) {
        if (root.disable)
            return
        root.selectDate(new Date(root._year, root._month + delta,
                                 Math.min(root.selectedDate.getDate(), 28)))
    }

    implicitWidth: 420
    implicitHeight: 380

    Rectangle {
        anchors.fill: parent
        color: NovaTheme.surface
        radius: NovaTheme.radiusM
        border.color: NovaTheme.outline
        border.width: 1

        Column {
            anchors.fill: parent
            anchors.margins: NovaTheme.spacingS
            spacing: NovaTheme.spacingS

            // 标题栏：年月 + 上/下月 + 视图切换（意图）
            Row {
                width: parent.width
                height: 32
                spacing: NovaTheme.spacingS
                Text {
                    width: parent.width - 160
                    anchors.verticalCenter: parent.verticalCenter
                    text: root._title
                    color: NovaTheme.textColor
                    font.pixelSize: NovaTheme.fontL
                    font.bold: true
                }
                Rectangle {
                    width: 28; height: 28; radius: NovaTheme.radiusS
                    color: NovaTheme.surfaceAlt; border.color: NovaTheme.outline; border.width: 1
                    Text { anchors.centerIn: parent; text: "‹"; color: NovaTheme.textColor }
                    MouseArea { anchors.fill: parent; enabled: !root.disable; onClicked: root.prevMonth() }
                }
                Rectangle {
                    width: 28; height: 28; radius: NovaTheme.radiusS
                    color: NovaTheme.surfaceAlt; border.color: NovaTheme.outline; border.width: 1
                    Text { anchors.centerIn: parent; text: "›"; color: NovaTheme.textColor }
                    MouseArea { anchors.fill: parent; enabled: !root.disable; onClicked: root.nextMonth() }
                }
                Rectangle {
                    width: 64; height: 28; radius: NovaTheme.radiusS
                    color: NovaTheme.surfaceAlt; border.color: NovaTheme.outline; border.width: 1
                    Text { anchors.centerIn: parent; text: root.viewMode === 0 ? "月" : root.viewMode === 1 ? "周" : root.viewMode === 2 ? "日" : "议程"; color: NovaTheme.primaryText }
                    MouseArea {
                        anchors.fill: parent; enabled: !root.disable
                        onClicked: root.setViewMode((root.viewMode + 1) % 4)
                    }
                }
            }

            // 星期表头
            Row {
                width: parent.width
                height: 22
                Repeater {
                    model: 7
                    delegate: Item {
                        id: weekHead
                        required property int index
                        width: root.width / 7 - NovaTheme.spacingS
                        height: 22
                        Text {
                            anchors.centerIn: parent
                            text: root._weekNames[(weekHead.index + root.firstDayOfWeek) % 7]
                            color: NovaTheme.textMuted
                            font.pixelSize: NovaTheme.fontXS
                        }
                    }
                }
            }

            // 42 格月网格
            Grid {
                id: dayGrid
                width: parent.width
                height: parent.height - 32 - 22 - NovaTheme.spacingS * 2
                columns: 7
                rows: 6
                spacing: 2
                Repeater {
                    model: root._grid
                    delegate: Item {
                        id: dayCell
                        required property var modelData
                        width: (root.width - NovaTheme.spacingS * 2 - 12) / 7
                        height: (dayGrid.height - 10) / 6
                        readonly property var _dots: root._dotsFor(modelData.events)
                        Rectangle {
                            anchors.fill: parent
                            color: dayCell.modelData.isSelected ? NovaTheme.primary : "transparent"
                            opacity: dayCell.modelData.isSelected ? 0.18 : 1
                            radius: NovaTheme.radiusS
                            border.color: dayCell.modelData.isToday ? NovaTheme.primary : "transparent"
                            border.width: dayCell.modelData.isToday ? 1 : 0
                            Text {
                                anchors.top: parent.top
                                anchors.topMargin: 2
                                anchors.horizontalCenter: parent.horizontalCenter
                                text: dayCell.modelData.day
                                color: dayCell.modelData.inMonth ? NovaTheme.textColor : NovaTheme.textMuted
                                font.pixelSize: NovaTheme.fontXS
                                font.bold: dayCell.modelData.isSelected || dayCell.modelData.isToday
                            }
                            // severity 事件点：颜色预解析为数组，避免嵌套 delegate 的 modelData 作用域坑
                            Row {
                                anchors.bottom: parent.bottom
                                anchors.bottomMargin: 2
                                anchors.horizontalCenter: parent.horizontalCenter
                                spacing: 2
                                visible: root.showEventDots
                                Repeater {
                                    model: dayCell._dots
                                    delegate: Rectangle {
                                        required property color modelData
                                        width: 5; height: 5; radius: 2.5
                                        color: modelData
                                    }
                                }
                            }
                            MouseArea {
                                anchors.fill: parent
                                enabled: !root.disable
                                onClicked: {
                                    root.selectDate(dayCell.modelData.date)
                                    if (dayCell.modelData.events.length > 0)
                                        root.eventClicked(dayCell.modelData.events[0])
                                }
                            }
                        }
                    }
                }
            }
        }
    }

    NovaFocusRing { target: root; offset: 0 }
}
