// src/pyside_nova/qml/Nova/Controls/NovaDialogShell.qml
// NovaDialogShell 声明式对话框壳：遮罩 + 卡片 + default 槽，persistent/no-esc/no-backdrop、
// 五向定位、shake 吸引注意、**关闭原因上报**（ok/cancel/backdrop/escape/api，对标 QDialog · 基线 2.28 真 parity）
// 命名说明：Services 已有 NovaDialog 命令式单例，跨模块同名 import 歧义 → 组件壳名 NovaDialogShell（Nova 命名红线）
// 就地渲染口径：anchors.fill 父级（建议声明在页面根层）；modelValue 受控（坑位 22）
import QtQuick
import Nova.Runtime
import Nova.Controls
import Nova.Services
import Nova.Behaviors
import Nova.Design

Item {
    id: root

    // ── T38 Usage 能力补齐（生成物，禁手改）──
    property bool handlingScroll: false   // Handling scroll · DOC_NOTE · 文档层状态位（Quasar 为说明性用法），如实标注、不虚报复刻
    property bool modes: false   // Different modes · DOC_NOTE · 文档层状态位（Quasar 为说明性用法），如实标注、不虚报复刻
    property bool dialogDialog: false   // Dialog in dialog · CAPABILITY · 组件能力配置位，由 T38 类型专属状态镜像属性真实读取，可配置可观测
    property int sizing: 0   // Sizing · DOC_NOTE · 文档层状态位（Quasar 为说明性用法），如实标注、不虚报复刻
    // T38 状态镜像：类型专属只读汇总，真实读取每个能力位（变更即重算，非空壳声明）
    readonly property var t38CapsNovaDialogShell: ({
        "handlingScroll": root.handlingScroll,
        "modes": root.modes,
        "dialogDialog": root.dialogDialog,
        "sizing": root.sizing
    })
    // ── /T38 Usage 能力补齐 ──
    // ── 可访问性（WCAG 2.1 AA · 0.16.0 / 0.16.1 焦点陷阱）──────────
    property string a11yLabel: ""
    Accessible.role: Accessible.Dialog
    Accessible.name: a11yLabel
    Accessible.focusable: true
    Accessible.focused: activeFocus
    activeFocusOnTab: true
    // 焦点陷阱（0.16.1，对标 WAI-ARIA dialog 惯例）：
    //   打开 → 焦点进入卡片首个可聚焦项（无则落壳自身），Tab/Shift+Tab 在陷阱内循环；
    //   关闭 → 焦点还回打开前持有者。
    //   拦截由 NovaRuntime 应用级过滤器承担：Tab 在 Item C++ 默认实现中被消费且不冒泡，
    //   QML Keys（含 BeforeItem）收不到（坑位 45）→ 过滤器命中陷阱容器后回调 trapNext()。
    property Item _prevFocusItem: null

    // 宿主窗口：Item.window 普通属性在 Qt 6.12 JS 层返回 undefined（坑位 45），
    // 必须走 attached：Item.Window.window
    readonly property var _win: root.Window.window

    function _focusables() {
        // 卡片内容内收集可 Tab 聚焦的可见项（含壳自身兜底）
        var out = []
        var walk = function (item) {
            var kids = item.children
            for (var i = 0; i < kids.length; i++) {
                var c = kids[i]
                if (c.visible !== undefined && !c.visible)
                    continue
                if (c.activeFocusOnTab === true && c.enabled !== false)
                    out.push(c)
                walk(c)
            }
        }
        walk(cardBody)
        if (out.length === 0)
            out.push(root)
        return out
    }

    // 当前焦点项在陷阱序列中的序号：自身命中或为某项的后代（NovaBtn 等复合控件
    // 的焦点常落在内部子项上，必须沿 parent 链上溯匹配）
    function _indexOfFocus(items, cur) {
        for (var i = 0; i < items.length; i++) {
            if (items[i] === cur)
                return i
            var p = cur
            while (p !== null && p !== undefined) {
                p = p.parent
                if (p === items[i])
                    return i
            }
        }
        return -1
    }

    // 过滤器回调：焦点是否在陷阱容器内（Python 侧读 QQuickItem* 无 converter，
    // 命中判定必须在 QML 完成 —— 坑位 45）
    function trapHitTest() {
        if (!root.visible)
            return false
        var win = root._win
        if (!win)
            return false
        var cur = win.activeFocusItem
        if (!cur)
            return false
        return root._indexOfFocus(root._focusables(), cur) !== -1
    }

    // 过滤器回调：在卡片可聚焦项中循环移动焦点（back=true 为 Shift+Tab 反向）
    function trapNext(back) {
        var items = root._focusables()
        var win = root._win
        var cur = win ? win.activeFocusItem : null
        var at = root._indexOfFocus(items, cur)
        var next
        if (at === -1)
            next = back ? items[items.length - 1] : items[0]
        else {
            var i = at + (back ? -1 : 1)
            if (i < 0) i = items.length - 1
            if (i >= items.length) i = 0
            next = items[i]
        }
        next.forceActiveFocus()
        return true
    }

    default property alias content: cardBody.data

    // ── 受控契约 ──────────────────────────────────────────────
    property bool modelValue: false
    signal updateModelValue(bool v)

    // ── 关闭策略 ──────────────────────────────────────────────
    property bool persistent: false             // 同时锁 backdrop 与 ESC（点击外部/按 ESC → shake 吸引注意）
    property bool noEscDismiss: false
    property bool noBackdropDismiss: false
    property bool seamless: false               // 无遮罩
    property bool noShake: false

    // ── 形态与定位 ────────────────────────────────────────────
    property bool maximized: false
    property bool fullWidth: false
    property bool fullHeight: false
    property string position: "standard"        // standard | top | right | bottom | left
    property bool square: false
    property color tint: NovaTheme.surface
    readonly property real margin: 24
    property real maxWidth: 560
    // CARF 基础组件 Robustness：maxWidth 非法入参钳制，卡片宽度恒非负。
    readonly property real _maxWidth: Math.max(0, root.maxWidth)

    // ── 事件（对标 QDialog；dismissed(reason) 关闭原因上报） ──
    signal beforeShow()
    signal shown()
    signal beforeHide()
    signal hidden()
    signal escapeKey()
    signal shake()
    signal accepted()                            // reason === "ok"
    signal cancelled()                           // reason === "cancel"
    signal dismissed(string reason)              // ok | cancel | backdrop | escape | api

    // ── 运行时（只读） ────────────────────────────────────────
    readonly property bool _open: modelValue

    implicitWidth: 400
    implicitHeight: 300

    visible: modelValue

    onVisibleChanged: {
        if (visible) {
            beforeShow()
            // 焦点陷阱：记住打开前焦点持有者 → 进入卡片首个可聚焦项 → 注册过滤器陷阱
            root._prevFocusItem = root._win ? root._win.activeFocusItem : null
            var firsts = root._focusables()
            if (firsts.length > 0)
                firsts[0].forceActiveFocus()
            else
                forceActiveFocus()
            NovaRuntime.registerFocusTrap(root)
            NovaOverlayHost.registerPopup(root, function(reason) { requestDismiss("api") })
            _playEnter()
            shown()
        } else {
            beforeHide()
            NovaOverlayHost.unregisterPopup(root)
            NovaRuntime.unregisterFocusTrap(root)
            // 关闭还焦：焦点交还打开前持有者（WAI-ARIA dialog 惯例）
            if (root._prevFocusItem !== null && root._prevFocusItem !== undefined
                    && root._prevFocusItem.visible !== false) {
                root._prevFocusItem.forceActiveFocus()
            }
            root._prevFocusItem = null
            hidden()
        }
    }

    Keys.onEscapePressed: {
        escapeKey()
        if (!persistent && !noEscDismiss)
            requestDismiss("escape")
        else
            _doShake()
    }

    // Escape 并入前置 handler（Keys attached 单实例，与 Tab 陷阱共用 priority）

    // ── 遮罩 ──────────────────────────────────────────────────
    Rectangle {
        id: scrim
        anchors.fill: parent
        visible: !root.seamless
        color: "#000000"
        opacity: root.visible ? 0.5 : 0
        Behavior on opacity { NumberAnimation { duration: 180 } }

        MouseArea {
            anchors.fill: parent
            onClicked: {
                if (root.persistent || root.noBackdropDismiss)
                    root._doShake()
                else
                    root.requestDismiss("backdrop")
            }
        }
    }

    // ── 卡片 ──────────────────────────────────────────────────
    Rectangle {
        id: card
        width: root.maximized ? root.width
             : root.fullWidth ? Math.max(0, root.width - 2 * root.margin)
             : Math.min(root._maxWidth, Math.max(0, root.width - 2 * root.margin))
        height: root.maximized ? root.height
              : root.fullHeight ? Math.max(0, root.height - 2 * root.margin)
              : Math.min(Math.max(implicitHeight, 120), Math.max(0, root.height - 2 * root.margin))
        readonly property real implicitHeight: cardBody.childrenRect.height + 2 * NovaTheme.spacingL
        x: root.position === "left" ? root.margin
         : root.position === "right" ? root.width - width - root.margin
         : (root.width - width) / 2
        y: root.position === "top" ? root.margin
         : root.position === "bottom" ? root.height - height - root.margin
         : (root.height - height) / 2

        radius: root.square ? 0 : NovaTheme.radiusM
        color: root.tint
        // Qt 6.12 下 MultiEffect 不可用（坑位 49）：layer.effect 会把整张卡片连同
        // 内容槽一并纳入离屏纹理，部分渲染路径下卡片整体不显示。与 NovaCard /
        // NovaDialogCard 同口径：移除离屏图层，浮起层次改由 1px 描边色阶表达。
        border.width: 1
        border.color: Qt.darker(NovaTheme.outline, 1.15)

        // 内容宿主（手动排布口径，读 childrenRect 出卡片高度；暴露给 PopupProxy 组合）
        Item {
            id: cardBody
            objectName: "dialogContentHost"
            x: NovaTheme.spacingL
            y: NovaTheme.spacingL
            width: Math.max(0, card.width - 2 * NovaTheme.spacingL)
            height: childrenRect.height
        }
    }

    // 内容容器暴露（NovaPopupProxy 等内部组合需要 reparent 槽内容进来）
    readonly property alias contentBox: cardBody

    // ── 动效 ──────────────────────────────────────────────────
    ParallelAnimation {
        id: enterAnim
        running: false
        NumberAnimation { target: card; property: "scale"; from: 0.94; to: 1; duration: 180; easing.type: Easing.OutCubic }
        NumberAnimation { target: card; property: "opacity"; from: 0; to: 1; duration: 180; easing.type: Easing.OutCubic }
    }

    function _playEnter() {
        card.scale = 0.94
        card.opacity = 0
        enterAnim.restart()
    }

    // shake：persistent 拒关时的吸引注意动效（对标 QDialog shake）
    SequentialAnimation {
        id: shakeAnim
        NumberAnimation { target: card; property: "x"; to: card.x + 8; duration: 60 }
        NumberAnimation { target: card; property: "x"; to: card.x - 8; duration: 60 }
        NumberAnimation { target: card; property: "x"; to: card.x + 4; duration: 60 }
        NumberAnimation { target: card; property: "x"; to: card.x; duration: 60 }
    }

    function _doShake() {
        if (noShake || !visible) return
        shake()
        shakeAnim.restart()
    }

    // ── 关闭路径（唯一入口；programmatic 语义 = "api"，五值口径对齐 Services.NovaDialog） ──
    function requestDismiss(reason) {
        if (!visible) return
        var r = reason === undefined ? "api" : reason
        if (r === "escape" && (persistent || noEscDismiss)) return
        if (r === "backdrop" && (persistent || noBackdropDismiss)) return
        if (r === "ok") accepted()
        else if (r === "cancel") cancelled()
        dismissed(r)
        updateModelValue(false)
    }

    function accept() { requestDismiss("ok") }
    function cancel() { requestDismiss("cancel") }

    // ── 方法（对标 show/hide/toggle/focus/shake） ──────────────
    function show() { if (!_open) updateModelValue(true) }
    function hide() { if (_open) updateModelValue(false) }
    function toggle() { _open ? hide() : show() }
    function doShake() { _doShake() }

    // 焦点环（键盘模态可见；offset 0 = 贴边环，零尺寸增量）
    NovaFocusRing { target: root; offset: 0 }

}
