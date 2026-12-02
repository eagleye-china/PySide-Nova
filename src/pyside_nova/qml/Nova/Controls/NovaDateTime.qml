// src/pyside_nova/qml/Nova/Controls/NovaDateTime.qml
// NovaDateTime —— 日期时间联合选择器（对标 Quasar QDateTime）
// 组合 NovaDate + NovaTime 双选择器：日期/时间各自管道完全委托，本组件只做联合值契约与互斥协调。
// 联合值 modelValue = { date: <mask 串>, time: "HH:mm(:ss)" }；分设 dateValue/timeValue 便于单向绑定。
// 工业 HMI：班次时间戳 / 报警发生时刻 / 采样时间窗高频必备（清单 P0 项）。
// 契约统一：hint / error / readonly / disable（透传两侧选择器）。
// a11y: interactive —— Grouping 容器，主语义由内部 NovaDate（EditableText）承担
pragma ComponentBehavior: Bound

import QtQuick
import Nova.Controls
import Nova.Behaviors
import Nova.Services
import Nova.Design

Item {
    id: root

    property string a11yLabel: ""
    Accessible.role: Accessible.Grouping
    Accessible.name: root.a11yLabel
    Accessible.focusable: !root.disable && !root.readonly
    activeFocusOnTab: !root.disable && !root.readonly

    // 键盘入口：上下切换日期/时间焦点目标（日期选择器承载主键盘交互）
    Keys.onTabPressed: {
        if (root.stacked)
            datePicker.forceActiveFocus()
        else
            timePicker.forceActiveFocus()
        event.accepted = true
    }

    objectName: root.name !== "" ? "nova-datetime-" + root.name : ""

    // ── 上游映射（QDateTime 联合组件）─────────────────────────────
    property string name: ""                       // · 表单标识
    property var modelValue: null                   // { date, time } 联合值
    property string dateMask: "YYYY/MM/DD"          // mask · 日期格式（透传 NovaDate）
    property bool format24h: false                  // format24h · 时间 24h 制
    property bool withSeconds: false                // with-seconds · 时间含秒
    property string separator: " "                  // · 联合显示分隔串
    property bool stacked: false                    // · 布局：竖排/横排
    property real spacing: 12                       // · 两选择器间距

    // 透传日期选择器能力
    property var minimal: null
    property var events: null
    property color eventColor: NovaTheme.primary
    property bool todayBtn: false
    property bool range: false
    property bool multiple: false
    property int firstDayOfWeek: 0

    // 共享状态契约
    property bool disable: false
    property bool readonly: false
    property string hint: ""
    property bool error: false
    property string errorMessage: ""
    readonly property bool hasError: root.error || root.errorMessage !== ""

    signal valueChanged(var value)
    signal dateChanged(var date)
    signal timeChanged(var time)

    // T49 状态镜像
    readonly property var t49CapsNovaDateTime: ({
        "name": root.name,
        "modelValue": root.modelValue,
        "dateMask": root.dateMask,
        "format24h": root.format24h,
        "withSeconds": root.withSeconds,
        "separator": root.separator,
        "stacked": root.stacked,
        "spacing": root.spacing,
        "minimal": root.minimal,
        "todayBtn": root.todayBtn,
        "range": root.range,
        "multiple": root.multiple,
        "firstDayOfWeek": root.firstDayOfWeek,
        "disable": root.disable,
        "readonly": root.readonly,
        "hint": root.hint,
        "error": root.error,
        "errorMessage": root.errorMessage,
        "hasError": root.hasError
    })

    // 派生单向值（供绑定；空值安全）
    readonly property var dateValue: root.modelValue && root.modelValue.date ? root.modelValue.date : null
    readonly property var timeValue: root.modelValue && root.modelValue.time ? root.modelValue.time : null
    readonly property string displayText: {
        if (!root.modelValue)
            return ""
        var d = root.dateValue || ""
        var t = root.timeValue || ""
        return (d !== "" && t !== "") ? (d + root.separator + t) : (d !== "" ? d : t)
    }

    // ── 外部赋值 → 拆分下发（防回环：仅在差异时写子值）──────────────
    function _syncDown() {
        var dv = root.dateValue
        var tv = root.timeValue
        if (dv !== null && dv !== datePicker.modelValue)
            datePicker.modelValue = dv
        if (tv !== null && tv !== timePicker.modelValue)
            timePicker.modelValue = tv
    }
    onModelValueChanged: root._syncDown()
    Component.onCompleted: root._syncDown()

    // ── 子值变化 → 合并上报 ──────────────────────────────────────
    function _emit() {
        var out = { date: datePicker.modelValue, time: timePicker.modelValue }
        root.modelValue = out
        root.valueChanged(out)
    }
    function _onDateChanged(v) {
        root.dateChanged(v)
        root._emit()
    }
    function _onTimeChanged(v) {
        root.timeChanged(v)
        root._emit()
    }

    // 编程通道（测试/宿主）
    function setDate(v) { datePicker.modelValue = v; root._onDateChanged(v) }
    function setTime(v) { timePicker.modelValue = v; root._onTimeChanged(v) }
    function clearValue() {
        root.modelValue = null
        datePicker.clearValue()
        root.dateChanged(null)
        root.timeChanged(null)
        root.valueChanged(null)
    }

    implicitWidth: 320
    implicitHeight: root.stacked ? 520 : 360

    Flow {
        anchors.fill: parent
        anchors.margins: 8
        spacing: root.spacing
        flow: root.stacked ? Flow.TopToBottom : Flow.LeftToRight

        NovaDate {
            id: datePicker
            width: root.stacked ? parent.width : Math.min(292, parent.width * 0.55)
            height: 352
            mask: root.dateMask
            modelValue: root.dateValue
            minimal: root.minimal
            events: root.events
            eventColor: root.eventColor
            todayBtn: root.todayBtn
            range: root.range
            multiple: root.multiple
            firstDayOfWeek: root.firstDayOfWeek
            disable: root.disable
            readonly: root.readonly
            error: root.hasError
            errorMessage: root.errorMessage
            onValueChanged: function(v) { root._onDateChanged(v) }
        }

        Column {
            width: root.stacked ? parent.width : (parent.width - datePicker.width - root.spacing)
            spacing: 8
            NovaTime {
                id: timePicker
                width: Math.min(220, parent.width)
                modelValue: root.timeValue
                format24h: root.format24h
                withSeconds: root.withSeconds
                disable: root.disable
                readonly: root.readonly
                error: root.hasError
                errorMessage: root.errorMessage
                onValueChanged: function(v) { root._onTimeChanged(v) }
            }
            Text {
                visible: root.hint !== "" && !root.hasError
                width: parent.width
                wrapMode: Text.Wrap
                text: root.hint
                color: NovaTheme.textMuted
                font.pixelSize: 11
            }
            Text {
                visible: root.hasError
                width: parent.width
                wrapMode: Text.Wrap
                text: root.errorMessage !== "" ? root.errorMessage : "校验未通过"
                color: NovaTheme.negative
                font.pixelSize: 11
            }
        }
    }

    NovaFocusRing { target: root; offset: 0 }
}
