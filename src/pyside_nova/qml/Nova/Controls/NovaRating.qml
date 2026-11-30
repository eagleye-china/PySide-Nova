// src/pyside_nova/qml/Nova/Controls/NovaRating.qml
// NovaRating 评分：NovaIcon 星形渲染 + 半星量化（step 0.5）+ 键盘/点击取值 + 逐星提示
// NovaRating —— 评分（对标 QRating）
// 如实标注：Qt `Accessible.Role` **无 Rating**，选 `Slider`（评分本质是单值连续可调，
//   屏读语义「当前值 / 范围 / 只读」最贴近），理由同步写入 docs/A11Y_MATRIX.md 备注列。
// 受控契约：组件只 emit valueChanged，不写外部 model（坑位 22）
// a11y: interactive —— Slider 角色 + ←/→ ±0.5、Home/End + 焦点环
pragma ComponentBehavior: Bound

import QtQuick
import Nova.Services
import Nova.Behaviors

Item {
    id: rating

    // ── 可访问性（WCAG 2.1 AA）────────────────────────────────────
    property string a11yLabel: ""
    Accessible.role: Accessible.Slider
    Accessible.name: rating.a11yLabel !== "" ? rating.a11yLabel : rating.name
    Accessible.readOnly: rating.readonly || rating.disable
    Accessible.focusable: !rating.disable
    Accessible.focused: rating.activeFocus
    activeFocusOnTab: !rating.disable && !rating.readonly
    enabled: !rating.disable

    // 表单标识派生：objectName 便于宿主与测试定位
    objectName: rating.name !== "" ? "nova-rating-" + rating.name : ""

    // ── 上游映射（QRating props 15 项）─────────────────────────────
    property string name: ""                        // name · CAPABILITY · 表单标识
    property real size: 24                          // size · CAPABILITY · 每颗星尺寸
    property real modelValue: 0                     // model-value · CAPABILITY · 当前评分（支持 0.5 步进）
    property int max: 5                             // max · CAPABILITY · 星数
    property string icon: "star_border"             // icon · CAPABILITY · 未选中图标
    property string iconSelected: "star"            // icon-selected · CAPABILITY · 选中图标
    property string iconHalf: "star_half"           // icon-half · CAPABILITY · 半星图标
    property var iconAriaLabels: null               // icon-aria-label · CAPABILITY · 逐星可读名
    property color tint: NovaTheme.textMuted        // color · CAPABILITY · 未选中色
    property color selectedColor: NovaTheme.primary // color-selected · CAPABILITY · 选中色
    property color halfColor: NovaTheme.primary     // color-half · CAPABILITY · 半星色
    property bool noDimming: false                  // no-dimming · CAPABILITY · 未选中不降透明度
    property bool noReset: false                    // no-reset · CAPABILITY · 再点当前值不清零
    property bool readonly: false                   // readonly · CAPABILITY · 只读展示
    property bool disable: false                    // disable · CAPABILITY · 禁用

    // ── 槽（上游 slot tip-[name] 的 QML 等价）──────────────────────
    property var tips: null   // String→全量套用 / Array|Object→按键（星序号）取文案

    signal valueChanged(real value)   // 对标 update:model-value

    // T49 状态镜像：类型专属只读汇总，真实读取每个能力位（变更即重算，非空壳声明）
    readonly property var t49CapsNovaRating: ({
        "name": rating.name,
        "size": rating.size,
        "modelValue": rating.modelValue,
        "max": rating.max,
        "icon": rating.icon,
        "iconSelected": rating.iconSelected,
        "iconHalf": rating.iconHalf,
        "iconAriaLabels": rating.iconAriaLabels,
        "tint": rating.tint,
        "selectedColor": rating.selectedColor,
        "halfColor": rating.halfColor,
        "noDimming": rating.noDimming,
        "noReset": rating.noReset,
        "readonly": rating.readonly,
        "disable": rating.disable,
        "tips": rating.tips
    })

    // ── 数值管道（step 0.5 量化，钳制 0…max）───────────────────────
    readonly property real step: 0.5
    readonly property int _max: Math.max(1, Math.floor(Number(rating.max)))
    readonly property real _value: Math.max(0, Math.min(rating._max, Number(rating.modelValue)))

    function quantize(v) {
        var q = Math.round(Number(v) / rating.step) * rating.step
        return Math.max(0, Math.min(rating._max, q))
    }

    function setValue(v) {
        var c = rating.quantize(v)
        if (c === Number(rating.modelValue))
            return
        rating.modelValue = c
        rating.valueChanged(c)
    }

    function stepBy(n) {
        if (rating.disable || rating.readonly)
            return
        rating.setValue(rating._value + n * rating.step)
    }

    // 点击第 i 颗（0-based）；ratio<0.5 取半星（Quasar 的 half 语义）
    function tapAt(i, ratio) {
        if (rating.disable || rating.readonly)
            return
        var v = i + (ratio < 0.5 ? 0.5 : 1)
        if (v === rating._value && !rating.noReset) {
            rating.setValue(0)
            return
        }
        rating.setValue(v)
    }

    // 逐星可读名：String 全量套用 / Array 按键取 / 缺省 name + 序号
    function ariaOf(i) {
        var a = rating.iconAriaLabels
        if (typeof a === "string" && a !== "")
            return a
        if (Array.isArray(a) && a.length > i)
            return String(a[i])
        if (a !== null && a !== undefined && typeof a === "object" && a[i] !== undefined)
            return String(a[i])
        return rating.name !== "" ? (rating.name + " " + (i + 1)) : ""
    }

    function tipOf(i) {
        var t = rating.tips
        if (typeof t === "string" && t !== "")
            return t
        if (t !== null && t !== undefined && typeof t === "object" && t[i] !== undefined)
            return String(t[i])
        return ""
    }

    // ── 键盘（←/→ ±0.5，Home/End）──────────────────────────────────
    Keys.onLeftPressed: rating.stepBy(-1)
    Keys.onRightPressed: rating.stepBy(1)
    Keys.onPressed: (e) => {
        if (e.key === Qt.Key_Home) { rating.setValue(0); e.accepted = true }
        else if (e.key === Qt.Key_End) { rating.setValue(rating._max); e.accepted = true }
    }

    // ── 布局与渲染 ───────────────────────────────────────────────
    readonly property real spacing: Math.max(2, rating.size * 0.14)
    implicitWidth: rating._max * rating.size + (rating._max - 1) * rating.spacing
    implicitHeight: rating.size

    Row {
        spacing: rating.spacing

        Repeater {
            model: rating._max

            Item {
                id: star
                required property int index
                width: rating.size
                height: rating.size

                // 该星填充度：1 = 满 / 0.5 = 半 / 0 = 空
                readonly property real fill: rating._value - star.index
                readonly property string iconName: star.fill >= 1 ? rating.iconSelected
                                                 : (star.fill >= 0.5 ? rating.iconHalf : rating.icon)
                readonly property color iconColor: star.fill >= 1 ? rating.selectedColor
                                                  : (star.fill >= 0.5 ? rating.halfColor : rating.tint)
                readonly property bool dimmed: !rating.noDimming && star.fill <= 0

                Accessible.role: Accessible.Button
                Accessible.name: rating.ariaOf(star.index)

                NovaIcon {
                    anchors.fill: parent
                    icon: star.iconName
                    size: rating.size
                    color: star.iconColor
                    opacity: star.dimmed ? 0.45 : 1
                }

                MouseArea {
                    anchors.fill: parent
                    hoverEnabled: true
                    enabled: !rating.disable && !rating.readonly
                    cursorShape: rating.disable || rating.readonly ? Qt.ArrowCursor : Qt.PointingHandCursor
                    onClicked: (m) => rating.tapAt(star.index, m.x / Math.max(1, star.width))
                    onEntered: rating._hoverIndex = star.index
                    onExited: if (rating._hoverIndex === star.index) rating._hoverIndex = -1
                }
            }
        }
    }

    // ── 逐星提示气泡（上游 tip-[name] 槽的 QML 等价）────────────────
    // 不用 NovaTooltip：其 _place() 会把气泡 clamp 进 target 父项（一颗星仅 24px），位置不可用。
    property int _hoverIndex: -1

    Rectangle {
        id: tipBubble
        readonly property string txt: rating._hoverIndex >= 0 ? rating.tipOf(rating._hoverIndex) : ""
        z: 10
        visible: txt !== ""
        width: tipText.implicitWidth + 12
        height: 20
        radius: 4
        color: NovaTheme.isDark ? "#3A3A44" : "#2A2A32"
        y: -height - 6
        x: rating._hoverIndex >= 0
           ? Math.max(0, Math.min(rating.width - width,
                                 rating._hoverIndex * (rating.size + rating.spacing)
                                 + rating.size / 2 - width / 2))
           : 0

        Text {
            id: tipText
            anchors.centerIn: parent
            text: tipBubble.txt
            color: "#FFFFFF"
            font.pixelSize: NovaTheme.fontXS
        }
    }

    // 焦点环（键盘模态可见；offset 0 = 贴边环，零尺寸增量）
    NovaFocusRing { target: rating; offset: 0 }
}
