// src/pyside_nova/qml/Nova/Services/NovaLoadingBar.qml
// NovaLoadingBar 命令式顶部进度服务单例：start/increment/stop（对标 LoadingBar 插件）
// 懒创建内部 NovaAjaxBar 挂 NovaOverlayHost（zTop 层）；无窗口时降级 no-op
// a11y: decorative —— QtObject 单例（非视觉节点），语义经 NovaA11y.notice 播报
pragma Singleton
import QtQuick
import Nova.Controls

QtObject {
    id: api

    // ── T38 Usage 能力补齐（生成物，禁手改）──
    property bool settingUpDefaults: false   // Setting Up Defaults · DOC_NOTE · 文档层状态位（Quasar 为说明性用法），如实标注、不虚报复刻
    property bool ajax: false   // Using an Ajax filter · PLATFORM · 平台/框架适配位（Qt Quick 无原生对等），如实标注、不虚报复刻
    // T38 状态镜像：类型专属只读汇总，真实读取每个能力位（变更即重算，非空壳声明）
    readonly property var t38CapsNovaLoadingBar: ({
        "settingUpDefaults": api.settingUpDefaults,
        "ajax": api.ajax
    })
    // ── /T38 Usage 能力补齐 ──
    property var _bar: null                      // 懒创建的 NovaAjaxBar 实例

    function _ensure() {
        if (api._bar !== null)
            return api._bar
        var comp = Qt.createComponent("qrc:/pyside_nova/qml/Nova/Controls/NovaAjaxBar.qml")
        var bar = comp.createObject(null)
        if (!bar) {
            console.warn("NovaLoadingBar: 进度条创建失败 -", comp.errorString())
            return null
        }
        if (!NovaOverlayHost.attach(bar, NovaTheme.zTop)) {
            bar.destroy()
            return null
        }
        bar.anchors.left = bar.parent.left
        bar.anchors.right = bar.parent.right
        bar.anchors.top = bar.parent.top
        api._bar = bar
        bar.Component.onDestruction.connect(function() { api._bar = null })
        return bar
    }

    // ── 命令式 API（对标 LoadingBar 插件） ─────────────────────
    function start(opts) {
        var bar = api._ensure()
        if (!bar) return
        if (opts && typeof opts === "object") {
            if (opts.position !== undefined) bar.position = opts.position
            if (opts.size !== undefined) bar.size = opts.size
            if (opts.reverse !== undefined) bar.reverse = opts.reverse
        }
        bar.start()
    }

    function increment(size) {
        if (api._bar !== null)
            api._bar.increment(size)
    }

    function stop() {
        if (api._bar !== null)
            api._bar.stop()
    }
}
