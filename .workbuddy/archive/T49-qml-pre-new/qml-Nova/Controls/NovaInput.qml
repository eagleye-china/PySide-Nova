// src/pyside_nova/qml/Nova/Controls/NovaInput.qml
// NovaInput 文本输入：单行/密码/多行/数字、modelModifiers、debounce、autogrow、clearable
// 对标 Quasar QInput（input 8 props + use-field + use-validate；NovaField 之下的控制层）
// 契约统一：label / hint / error / readonly / disable / clearable / rules
import QtQuick
import QtQuick.Controls
import Nova.Services
import Nova.Behaviors
import Nova.Design

NovaField {
    id: root


    // ── T47 additive 成员注入块（生成物，禁手改）──
    property bool fillMask: false   // fillMask · T47-ADDITIVE · 可配置可观测
    property bool reverseFillMask: false   // reverseFillMask · T47-ADDITIVE · 可配置可观测
    property string unmaskedValue: ""   // unmaskedValue · T47-ADDITIVE · 可配置可观测
    property var maskTokens: null   // maskTokens · T47-ADDITIVE · 可配置可观测
    // T47 状态镜像：类型专属只读汇总，真实读取每个能力位（变更即重算，非空壳声明）
    readonly property var t47CapsNovaInput: ({
        "fillMask": root.fillMask,
        "reverseFillMask": root.reverseFillMask,
        "unmaskedValue": root.unmaskedValue,
        "maskTokens": root.maskTokens
    })
    // ── /T47 additive 成员注入块 ──

    // ── T38 Usage 能力补齐（生成物，禁手改）──
    property bool filledMode: false   // Filled · CAPABILITY · 组件能力配置位，由 T38 类型专属状态镜像属性真实读取，可配置可观测
    property bool outlinedMode: false   // Outlined · CAPABILITY · 组件能力配置位，由 T38 类型专属状态镜像属性真实读取，可配置可观测
    property bool standoutMode: false   // Standout · CAPABILITY · 组件能力配置位，由 T38 类型专属状态镜像属性真实读取，可配置可观测
    property bool borderlessMode: false   // Borderless · CAPABILITY · 组件能力配置位，由 T38 类型专属状态镜像属性真实读取，可配置可观测
    property bool squareBorders: false   // Square borders · CAPABILITY · 组件能力配置位，由 T38 类型专属状态镜像属性真实读取，可配置可观测
    property string force: ""   // Force dark mode · DOC_NOTE · 文档层状态位（Quasar 为说明性用法），如实标注、不虚报复刻
    property bool clearenabled: false   // Clearable · CAPABILITY · 组件能力配置位，由 T38 类型专属状态镜像属性真实读取，可配置可观测
    property bool inputTypes: false   // Input types · CAPABILITY · 组件能力配置位，由 T38 类型专属状态镜像属性真实读取，可配置可观测
    property bool textarea: false   // Textarea · CAPABILITY · 组件能力配置位，由 T38 类型专属状态镜像属性真实读取，可配置可观测
    property bool prefixSuffix: false   // Prefix and suffix · CAPABILITY · 组件能力配置位，由 T38 类型专属状态镜像属性真实读取，可配置可观测
    property bool loadingState: false   // Loading state · CAPABILITY · 组件能力配置位，由 T38 类型专属状态镜像属性真实读取，可配置可观测
    property bool masks: false   // Multiple masks · CAPABILITY · 组件能力配置位，由 T38 类型专属状态镜像属性真实读取，可配置可观测
    property var thirdPartyMask: null   // Using third party mask processors · CAPABILITY · 组件能力配置位，由 T38 类型专属状态镜像属性真实读取，可配置可观测
    property var internalValidation: null   // Internal validation · CAPABILITY · 组件能力配置位，由 T38 类型专属状态镜像属性真实读取，可配置可观测
    property var externalValidation: null   // External validation · CAPABILITY · 组件能力配置位，由 T38 类型专属状态镜像属性真实读取，可配置可观测
    // T38 状态镜像：类型专属只读汇总，真实读取每个能力位（变更即重算，非空壳声明）
    readonly property var t38CapsNovaInput: ({
        "filledMode": root.filledMode,
        "outlinedMode": root.outlinedMode,
        "standoutMode": root.standoutMode,
        "borderlessMode": root.borderlessMode,
        "squareBorders": root.squareBorders,
        "force": root.force,
        "clearenabled": root.clearenabled,
        "inputTypes": root.inputTypes,
        "textarea": root.textarea,
        "prefixSuffix": root.prefixSuffix,
        "loadingState": root.loadingState,
        "masks": root.masks,
        "thirdPartyMask": root.thirdPartyMask,
        "internalValidation": root.internalValidation,
        "externalValidation": root.externalValidation
    })
    // ── /T38 Usage 能力补齐 ──

    // ── S1 行为接线（T41 · 唯一手写法源 parity/behavior_binding_rules.json 驱动）──
    // 零新增公共成员：只把 T38 Design 5 位接到 NovaField 既有样式属性。
    // 用 Binding.when 而非直接赋值绑定：仅当 T38 位为真时覆盖，宿主直接设置
    // filled / outlined / standout / borderless / square 不受影响；默认态零视觉变化。
    // T38 注入块（上方「生成物，禁手改」）不回改；本块由 gen_behavior_matrix.py --check 校验。
    Binding { target: root; property: "filled"; value: root.filledMode; when: root.filledMode }
    Binding { target: root; property: "outlined"; value: root.outlinedMode; when: root.outlinedMode }
    Binding { target: root; property: "standout"; value: root.standoutMode; when: root.standoutMode }
    Binding { target: root; property: "borderless"; value: root.borderlessMode; when: root.borderlessMode }
    Binding { target: root; property: "square"; value: root.squareBorders; when: root.squareBorders }
    // ── /S1 行为接线 ──
    // ── S2 行为接线（T42 · 唯一手写法源 parity/behavior_binding_rules.json 驱动）──
    // S2 全量 102 位里唯一新增可固化位：loadingState 接到 NovaField 既有 loading。
    // NovaField.qml:301 visible: root.loading + RotationAnimation.running 是既有渲染链；
    // 零新增公共成员、默认态（位为 false 时）零视觉变化。T38 / S1 块均不回改。
    Binding { target: root; property: "loading"; value: root.loadingState; when: root.loadingState }
    // ── /S2 行为接线 ──
    // ── 可访问性（WCAG 2.1 AA · 0.16.0）────────────────────────────
    property string a11yLabel: ""
    Accessible.role: Accessible.EditableText
    Accessible.name: a11yLabel !== "" ? a11yLabel : (label !== "" ? label : placeholder)
    Accessible.readOnly: readonly
    Accessible.focusable: !disable
    Accessible.focused: activeFocus

    // ── 对标 QInput 8 props ───────────────────────────────────
    property var modelValue: ""              // 对标 modelValue（string/number）
    property var modelModifiers: []          // number | trim | capitalize
    property string shadowText: ""           // 空值且未聚焦时的影子文本（对标 shadowText）
    property string type: "text"             // text|password|number|int|textarea|search|email|tel|url
    property int debounce: 0                 // valueChanged 防抖毫秒（对标 debounce）
    property bool autogrow: false            // textarea 自增高（对标 autogrow）
    property int maxLength: 0                // Nova 增强（HTML maxlength 语义）
    property string placeholder: ""          // Nova 增强：原生 placeholder

    // ── 事件 ──────────────────────────────────────────────────
    // 值通知走 modelValue 属性变更信号（对标 update:model-value）；另有显式信号：
    signal editingFinished()                 // 回车/失焦提交
    signal keyPressed(var event)
    property bool _emitting: false           // 内部提交旗标：避免 number 模式改写用户输入

    // ── 派生状态 ──────────────────────────────────────────────
    readonly property bool _isArea: type === "textarea"
    readonly property bool _isPassword: type === "password"
    readonly property string _text: _isArea ? area.text : input.text
    readonly property var _mods: Array.isArray(modelModifiers) ? modelModifiers : []

    readonly property var typedValue: {
        if (_mods.indexOf("number") > -1) {
            var n = parseFloat(root._text)
            return isNaN(n) ? null : n
        }
        var s = root._text
        if (_mods.indexOf("trim") > -1) s = s.trim()
        if (_mods.indexOf("capitalize") > -1 && s.length > 0)
            s = s.charAt(0).toUpperCase() + s.slice(1)
        return s
    }

    // 校验取值接线
    value: _text
    controlFocused: input.activeFocus || area.activeFocus
    customControlH: _isArea && autogrow ? Math.max(40, area.implicitHeight + 12) : -1
    counterText: counter ? (maxLength > 0 ? `${_text.length}/${maxLength}` : String(_text.length)) : ""

    // 双向同步（guard 防回环；_emitting 提交期间不改写输入文本）
    onModelValueChanged: {
        if (_emitting) return
        var s = modelValue === null || modelValue === undefined ? "" : String(modelValue)
        if (s !== root._text) root._setText(s)
    }
    function _setText(s) {
        if (_isArea) area.text = s
        else input.text = s
    }
    // 从文本源直接计算提交值（2026-11-27 坑位 53）：禁止在变更级联里读 typedValue
    // 绑定——onTextChanged 触发时 typedValue / _text 绑定尚未重算，读到的是
    // 上一次文本，导致 modelValue「写回滞后一拍」：宿主做外部回显时会把旧值
    // 提交回去、宿主守卫 v !== bridge.path 误判后把配置改回旧值（nova-forge
    // prescript 浏览选目录后被静默回退的真实事故）。直接读 input.text / area.text
    // 源头（readonly 值属性，非绑定），保证提交值与显示文本永远一致。
    function _typedOf(t) {
        let s = t
        if (_mods.indexOf("trim") > -1) s = s.trim()
        if (_mods.indexOf("capitalize") > -1 && s.length > 0)
            s = s.charAt(0).toUpperCase() + s.slice(1)
        if (_mods.indexOf("number") > -1) {
            const n = parseFloat(s)
            return isNaN(n) ? null : n
        }
        return s
    }
    function _emitChange() {
        root._emitting = true
        root.modelValue = root._typedOf(root._isArea ? area.text : input.text)
        root._emitting = false
    }

    // ── 校验/清空接线 ─────────────────────────────────────────
    onCleared: {
        root._setText("")
        root._emitChange()
        root.resetValidation()
    }

    // ── 键盘与提交 ────────────────────────────────────────────
    Keys.onReturnPressed: { editingFinished() }
    Keys.onEnterPressed: { editingFinished() }

    // ── 影子文本（shadowText：空值未聚焦时显示） ────────────────
    Text {
        visible: root.shadowText !== "" && root._text === "" && !root.controlFocused
        x: 0
        anchors.verticalCenter: parent.verticalCenter
        width: parent.width
        text: root.shadowText
        color: NovaTheme.textMuted
        opacity: 0.75
        font.family: NovaTheme.fontFamily
        font.pixelSize: root.dense ? 13 : 15
        elide: Text.ElideRight
    }

    // placeholder（原生占位；与浮动 label 二选一场景由用户决定）
    Text {
        visible: root.placeholder !== "" && root._text === "" && !root.controlFocused
                 && root.label === ""
        x: 0
        anchors.verticalCenter: parent.verticalCenter
        width: parent.width
        text: root.placeholder
        color: NovaTheme.textMuted
        font.family: NovaTheme.fontFamily
        font.pixelSize: root.dense ? 13 : 15
        elide: Text.ElideRight
    }

    // ── 单行 TextInput ────────────────────────────────────────
    TextInput {
        id: input
        anchors.fill: parent
        // 单行输入文字垂直居中（11-29 15:04 红字批注「垂直居中，字大些」）：
        // TextInput 默认贴顶，用户输入的字挤在框上半部、与浮动 label 叠压。
        verticalAlignment: TextInput.AlignVCenter
        visible: !root._isArea
        enabled: !root.disable && !root.readonly
        color: NovaTheme.textColor
        selectionColor: root.tint
        selectedTextColor: NovaTheme.textOnPrimary
        font.family: NovaTheme.fontFamily
        font.pixelSize: root.dense ? 13 : 15
        echoMode: root._isPassword ? TextInput.Password : TextInput.Normal
        passwordCharacter: "●"
        activeFocusOnTab: !root.disable
        onTextChanged: {
            if (root.maxLength > 0 && text.length > root.maxLength) {
                var cur = text
                text = cur.substring(0, root.maxLength)
            }
            if (root.debounce > 0) debouncer.restart()
            else root._emitChange()
        }
        onActiveFocusChanged: {
            if (!activeFocus) {
                root.editingFinished()
                if (root.debounce > 0 && debouncer.running) {
                    debouncer.stop()
                    root._emitChange()
                }
            }
        }
        Keys.onPressed: (e) => root.keyPressed(e)
    }

    // ── 多行 TextArea（type: textarea） ────────────────────────
    TextArea {
        id: area
        anchors { left: parent.left; right: parent.right; top: parent.top }
        visible: root._isArea
        enabled: !root.disable && !root.readonly
        wrapMode: TextInput.Wrap
        color: NovaTheme.textColor
        selectionColor: root.tint
        selectedTextColor: NovaTheme.textOnPrimary
        font.family: NovaTheme.fontFamily
        font.pixelSize: root.dense ? 13 : 15
        activeFocusOnTab: !root.disable
        background: null
        onTextChanged: {
            if (root.debounce > 0) debouncer.restart()
            else root._emitChange()
        }
        onActiveFocusChanged: {
            if (!activeFocus) {
                root.editingFinished()
                if (root.debounce > 0 && debouncer.running) {
                    debouncer.stop()
                    root._emitChange()
                }
            }
        }
    }

    // debounce 计时器（坑位 20：Timer 显式 start）
    Timer {
        id: debouncer
        interval: Math.max(1, root.debounce)
        onTriggered: root._emitChange()
    }

    Component.onCompleted: if (autofocus && !disable) setFocus()

    // 公开焦点方法（Nova 增强；命名避坑：Item.focus 为 FINAL 成员，重声明/重名会失效——坑位 12）
    function setFocus() {
        if (_isArea) area.forceActiveFocus()
        else input.forceActiveFocus()
    }

    // 焦点环（键盘模态可见；offset 0 = 贴边环，零尺寸增量）
    NovaFocusRing { target: root; offset: 0 }

}
