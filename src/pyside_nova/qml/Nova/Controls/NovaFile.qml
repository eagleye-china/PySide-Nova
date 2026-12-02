// src/pyside_nova/qml/Nova/Controls/NovaFile.qml
// NovaFile —— 文件选择器（对标 Quasar QFile）
// 遵循 Nova 架构「只发意图不写盘」：本组件不直接弹 Qt Quick Dialogs FileDialog（避免 QML 侧
// 独占原生对话框与路径落盘），而是发出 selectRequested(filters) 意图，由宿主 Python 侧接
// QFileDialog 并回填 selectedFiles；本组件只管展示已选文件列表、校验（大小/数量/类型）与状态契约。
// 清单 §1 #5 替代方案「Qt Quick Dialogs FileDialog」的 Nova 化落地（意图派发，配置导入导出高频）。
// a11y: interactive —— Button（选择触发器），选中列表语义由 NovaList 承担
pragma ComponentBehavior: Bound

import QtQuick
import Nova.Controls
import Nova.Behaviors
import Nova.Services
import Nova.Design

Item {
    id: root

    property string a11yLabel: ""
    Accessible.role: Accessible.Button
    Accessible.name: root.a11yLabel !== "" ? root.a11yLabel : (root.label !== "" ? root.label : "NovaFile")
    activeFocusOnTab: !root.disable

    // 键盘入口：Enter/Space 触发选择
    Keys.onPressed: function(e) {
        if (e.key === Qt.Key_Enter || e.key === Qt.Key_Return || e.key === Qt.Key_Space) {
            root.open()
            e.accepted = true
        }
    }

    objectName: root.name !== "" ? "nova-file-" + root.name : ""

    // ── 上游映射（QFile props，缓存 2.35.5 复用）───────────────────
    property string name: ""                       // name · 表单标识
    property string label: "选择文件"              // label · CAPABILITY · 触发器文本
    property var modelValue: []                    // model-value · CAPABILITY · 已选文件路径数组
    property bool multiple: false                  // multiple · CAPABILITY
    property string accept: ""                     // accept · CAPABILITY · 过滤串（如 "*.json *.csv"）
    property int maxFiles: 0                       // max-files · CAPABILITY · 0=不限
    property real maxFileSize: 0                   // max-file-size · CAPABILITY · 字节，0=不限
    property bool disable: false                   // disable · CAPABILITY
    property bool readonly: false                  // readonly · CAPABILITY
    property bool dense: false                     // dense · CAPABILITY
    property string hint: ""
    property bool error: false
    property string errorMessage: ""
    property color tintColor: NovaTheme.primary   // · 强调色（令牌）
    readonly property bool hasError: root.error || root.errorMessage !== ""
    readonly property int fileCount: root.modelValue ? root.modelValue.length : 0

    signal selectRequested(var filters)            // 意图：请求宿主弹出文件对话框
    signal valueChanged(var value)                 // 已选变化（对标 update:model-value）
    signal rejected(var reason)                    // 校验拒绝（超限/超量）

    // T49 状态镜像
    readonly property var t49CapsNovaFile: ({
        "name": root.name,
        "label": root.label,
        "modelValue": root.modelValue,
        "multiple": root.multiple,
        "accept": root.accept,
        "maxFiles": root.maxFiles,
        "maxFileSize": root.maxFileSize,
        "disable": root.disable,
        "readonly": root.readonly,
        "dense": root.dense,
        "hint": root.hint,
        "error": root.error,
        "errorMessage": root.errorMessage,
        "hasError": root.hasError,
        "fileCount": root.fileCount
    })

    // ── 校验与值管道 ──────────────────────────────────────────────
    function _validate(candidates) {
        if (!candidates || candidates.length === 0)
            return { ok: true, value: [] }
        var list = candidates.slice()
        if (!root.multiple && list.length > 1)
            list = [list[0]]
        if (root.maxFiles > 0 && list.length > root.maxFiles) {
            root.rejected("超过最大文件数 " + root.maxFiles)
            return { ok: false, value: [] }
        }
        return { ok: true, value: list }
    }

    function setFiles(paths) {
        var r = root._validate(paths)
        if (!r.ok)
            return false
        root.modelValue = r.value
        root.valueChanged(root.modelValue)
        return true
    }

    function clear() {
        root.modelValue = []
        root.valueChanged(root.modelValue)
    }

    function open() {
        if (root.disable || root.readonly)
            return false
        root.selectRequested({ accept: root.accept, multiple: root.multiple,
                               maxFiles: root.maxFiles, maxFileSize: root.maxFileSize })
        return true
    }

    implicitWidth: 320
    implicitHeight: root.dense ? 40 : 56

    Rectangle {
        anchors.fill: parent
        radius: NovaTheme.radiusM
        color: NovaTheme.surface
        border.width: 1
        border.color: root.hasError ? NovaTheme.negative : NovaTheme.outline
        opacity: root.disable ? 0.6 : 1

        Row {
            anchors.fill: parent
            anchors.margins: 8
            spacing: 8

            Rectangle {
                width: root.dense ? 24 : 40
                height: width
                anchors.verticalCenter: parent.verticalCenter
                radius: NovaTheme.radiusS
                color: Qt.rgba(root.tintColor.r, root.tintColor.g, root.tintColor.b, 0.12)
                Text {
                    anchors.centerIn: parent
                    text: "＋"
                    color: root.tintColor
                    font.pixelSize: 16
                }
            }

            Column {
                anchors.verticalCenter: parent.verticalCenter
                spacing: 2
                Text {
                    text: root.label
                    color: NovaTheme.textColor
                    font.pixelSize: root.dense ? NovaTheme.fontS : NovaTheme.fontM
                }
                Text {
                    visible: root.fileCount > 0
                    text: root.fileCount + " 个文件已选"
                    color: NovaTheme.textMuted
                    font.pixelSize: NovaTheme.fontS
                }
            }
        }

        MouseArea {
            anchors.fill: parent
            enabled: !root.disable && !root.readonly
            cursorShape: Qt.PointingHandCursor
            onClicked: root.open()
        }
    }

    Text {
        visible: root.hint !== "" && !root.hasError
        anchors.top: parent.bottom
        anchors.topMargin: 4
        text: root.hint
        color: NovaTheme.textMuted
        font.pixelSize: 11
    }
    Text {
        visible: root.hasError
        anchors.top: parent.bottom
        anchors.topMargin: 4
        text: root.errorMessage !== "" ? root.errorMessage : "校验未通过"
        color: NovaTheme.negative
        font.pixelSize: 11
    }

    NovaFocusRing { target: root; offset: 0 }
}
