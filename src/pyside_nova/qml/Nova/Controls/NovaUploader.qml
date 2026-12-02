// src/pyside_nova/qml/Nova/Controls/NovaUploader.qml
// NovaUploader —— 文件上传器（对标 Quasar QUploader）
// QML 无原生上传组件（清单 §1 #6）：本组件遵循 Nova「只发意图不写盘」——
//   选文件发 selectRequested → 宿主回填 files → upload(files) 发 uploadRequested(files) 意图，
//   真实 HTTP 上传由宿主 Python（requests/urllib）执行，进度经 progress 属性回填、状态经 status 派生。
// 复用 2.35.5 缓存 QUploader 元数据（url/method/headers/form-fields/auto-upload/max-files 等 28 props）。
// a11y: interactive —— Button（上传触发器），列表语义由 NovaList 承担
pragma ComponentBehavior: Bound

import QtQuick
import Nova.Behaviors
import Nova.Services
import Nova.Design

Item {
    id: root

    property string a11yLabel: ""
    Accessible.role: Accessible.Button
    Accessible.name: root.a11yLabel !== "" ? root.a11yLabel : (root.label !== "" ? root.label : "NovaUploader")
    Accessible.focusable: !root.disable
    activeFocusOnTab: !root.disable

    // 键盘入口：Enter/Space 选择文件；Ctrl+Enter 立即上传
    Keys.onPressed: function(e) {
        if (root.disable)
            return
        if ((e.key === Qt.Key_Enter || e.key === Qt.Key_Return) && (e.modifiers & Qt.ControlModifier)) {
            root.upload()
            e.accepted = true
        } else if (e.key === Qt.Key_Enter || e.key === Qt.Key_Return || e.key === Qt.Key_Space) {
            root.open()
            e.accepted = true
        }
    }

    objectName: root.name !== "" ? "nova-uploader-" + root.name : ""

    // ── 上游映射（QUploader props，缓存 2.35.5 复用）───────────────
    property string name: ""                       // · 表单标识
    property url url: ""                           // url · CAPABILITY · 上传端点
    property string method: "POST"                 // method · CAPABILITY
    property string fieldName: "file"              // field-name · CAPABILITY
    property var headers: ({})                     // headers · CAPABILITY
    property var formFields: ({})                  // form-fields · CAPABILITY
    property bool withCredentials: false           // with-credentials · CAPABILITY
    property bool multiple: false                  // multiple · CAPABILITY
    property string accept: ""                     // accept · CAPABILITY
    property int maxFiles: 0                       // max-files · CAPABILITY
    property real maxFileSize: 0                   // max-file-size · CAPABILITY · 字节
    property bool autoUpload: true                 // auto-upload · CAPABILITY
    property bool hideUploadBtn: false             // hide-upload-btn · CAPABILITY
    property bool disable: false                   // disable · CAPABILITY
    property bool readonly: false                  // readonly · CAPABILITY
    property string label: "选择文件上传"          // label · CAPABILITY
    property bool square: false                    // square · CAPABILITY
    property bool flat: false                      // flat · CAPABILITY
    property bool bordered: true                   // bordered · CAPABILITY
    property color color: NovaTheme.primary        // color · CAPABILITY

    // 宿主回填状态
    property var files: []                         // 已选文件（路径数组）
    property real progress: 0                      // 上传进度 0–1（宿主回填）
    property string status: "idle"                 // idle/uploading/done/error（宿主回填）
    readonly property bool uploading: root.status === "uploading"

    signal selectRequested(var filters)            // 意图：请求宿主弹文件对话框
    signal uploadRequested(var files, var cfg)     // 意图：请求宿主执行上传
    signal abortRequested()                        // 意图：请求中止上传
    signal uploaded(var result)                    // 完成通知（宿主回填结果）
    signal failed(var reason)                      // 失败通知
    signal rejected(var reason)                    // 校验拒绝

    // T49 状态镜像
    readonly property var t49CapsNovaUploader: ({
        "name": root.name,
        "url": root.url,
        "method": root.method,
        "fieldName": root.fieldName,
        "headers": root.headers,
        "formFields": root.formFields,
        "withCredentials": root.withCredentials,
        "multiple": root.multiple,
        "accept": root.accept,
        "maxFiles": root.maxFiles,
        "maxFileSize": root.maxFileSize,
        "autoUpload": root.autoUpload,
        "hideUploadBtn": root.hideUploadBtn,
        "disable": root.disable,
        "label": root.label,
        "square": root.square,
        "flat": root.flat,
        "bordered": root.bordered,
        "color": root.color,
        "progress": root.progress,
        "status": root.status
    })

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
        root.files = r.value
        if (root.autoUpload && r.value.length > 0)
            root.upload()
        return true
    }

    function open() {
        if (root.disable || root.uploading)
            return false
        root.selectRequested({ accept: root.accept, multiple: root.multiple,
                               maxFiles: root.maxFiles, maxFileSize: root.maxFileSize })
        return true
    }

    function upload() {
        if (root.disable || root.files.length === 0)
            return false
        root.status = "uploading"
        root.progress = 0
        root.uploadRequested(root.files, {
            url: root.url, method: root.method, fieldName: root.fieldName,
            headers: root.headers, formFields: root.formFields,
            withCredentials: root.withCredentials
        })
        return true
    }

    function abort() {
        if (!root.uploading)
            return false
        root.abortRequested()
        root.status = "idle"
        return true
    }

    implicitWidth: 360
    implicitHeight: root.hideUploadBtn ? 64 : 120

    Rectangle {
        anchors.fill: parent
        radius: root.square ? 0 : NovaTheme.radiusM
        color: root.flat ? "transparent" : NovaTheme.surface
        border.width: root.bordered ? 1 : 0
        border.color: NovaTheme.outline
        opacity: root.disable ? 0.6 : 1

        Column {
            anchors.fill: parent
            anchors.margins: 12
            spacing: 8

            Rectangle {
                visible: !root.hideUploadBtn
                width: 96
                height: 32
                radius: NovaTheme.radiusS
                color: Qt.rgba(root.color.r, root.color.g, root.color.b, 0.12)
                Text {
                    anchors.centerIn: parent
                    text: root.uploading ? "上传中…" : root.label
                    color: root.color
                    font.pixelSize: NovaTheme.fontS
                }
                MouseArea {
                    anchors.fill: parent
                    enabled: !root.disable && !root.uploading
                    cursorShape: Qt.PointingHandCursor
                    onClicked: root.open()
                }
            }

            Text {
                visible: root.files.length > 0
                width: parent.width
                text: root.files.length + " 个文件 · " + root.status
                color: NovaTheme.textMuted
                font.pixelSize: 11
            }

            Rectangle {
                visible: root.uploading
                width: parent.width
                height: 4
                radius: 2
                color: NovaTheme.outline
                Rectangle {
                    width: parent.width * Math.max(0, Math.min(1, root.progress))
                    height: parent.height
                    radius: 2
                    color: root.color
                }
            }
        }
    }

    NovaFocusRing { target: root; offset: 0 }
}
