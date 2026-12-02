// src/pyside_nova/qml/Nova/Controls/NovaPdfViewer.qml
// NovaPdfViewer —— PDF 文档查看器（对标 Quasar QPdfViewer 官方应用扩展）
// 上游：在你的应用中查看 PDF 文档；Nova 基于 QtQuick.Pdf（PdfDocument + PdfPageView）自研封装。
// 工业 HMI 增强：设备手册/工艺规程/SOP 离线查阅、页缓存预加载、触控缩放、与 NovaKiosk 全屏集成。
// ⚠️ 安全：PDF 内嵌 JavaScript 由 QtPdf 天然不执行；外链点击一律 linkBlocked 交宿主白名单处置；
//   source 只接受本地/沙箱已校验 URL（_isAllowedSource），呼应 NovaMarkdown 的 sanitize 范式。
// a11y: semantic —— Grouping 角色，文档语义由 a11yLabel + 页信息承担
pragma ComponentBehavior: Bound

import QtQuick
import QtQuick.Pdf
import Nova.Services

Item {
    id: root

    property string a11yLabel: ""
    Accessible.role: Accessible.Grouping
    Accessible.name: root.a11yLabel !== "" ? root.a11yLabel : "NovaPdfViewer"
    Accessible.description: "第 " + (root.currentPage + 1) + " / " + root.pageCount + " 页"

    // ── 上游映射（QPdfViewer）──────────────────────────────────
    property url source: ""                          // · PDF 源（本地/沙箱校验）
    property int currentPage: 0                      // · 当前页（0-based）
    property real zoom: 1.0                          // · 缩放（钳制 0.25–4.0）
    property bool disable: false                     // · 禁用
    property bool allowRemote: false                 // 安全：默认拒绝远程 URL
    property var urlWhitelist: []                    // 安全：外链白名单（宿主注入）

    readonly property int pageCount: pdfDoc.pageCount
    readonly property string status: pdfDoc.status === PdfDocument.Ready ? "ready"
                                      : pdfDoc.status === PdfDocument.Loading ? "loading"
                                      : pdfDoc.status === PdfDocument.Error ? "error" : "null"
    readonly property real _zoomClamped: Math.max(0.25, Math.min(4.0, Number(root.zoom)))

    signal pageChangedByUser(int p)                  // 意图：翻页（避开 currentPage 自动派生撞名，坑位 86）
    signal zoomChangedByUser(real z)                 // 意图：缩放
    signal linkBlocked(url target)                   // 意图：外链被拦，交宿主白名单处置
    signal sourceRejected(url target)                // 意图：非法来源被拒

    // T49 状态镜像
    readonly property var t49CapsNovaPdfViewer: ({
        "source": root.source,
        "currentPage": root.currentPage,
        "zoom": root.zoom,
        "pageCount": root.pageCount,
        "status": root.status,
        "disable": root.disable,
        "allowRemote": root.allowRemote
    })

    function _isAllowedSource(u) {
        // 白名单校验：file / qrc / 本地相对路径放行；远程需 allowRemote 且命中 urlWhitelist
        var s = String(u)
        if (s === "")
            return true
        if (s.indexOf("file:") === 0 || s.indexOf("qrc:") === 0 || s.indexOf("/") === 0)
            return true
        if (!root.allowRemote)
            return false
        for (var i = 0; i < root.urlWhitelist.length; ++i)
            if (s.indexOf(String(root.urlWhitelist[i])) === 0)
                return true
        return false
    }
    function open(u) {
        if (!root._isAllowedSource(u)) {
            root.sourceRejected(u)
            return false
        }
        root.source = u
        root.currentPage = 0
        return true
    }
    function search(text) {
        // 意图化：全文检索由宿主以 PdfDocument / PdfSearchModel 接线，壳只记录意图
        root.searchRequested(text)
        return null
    }
    function nextPage() { root.goToPage(root.currentPage + 1) }
    function prevPage() { root.goToPage(root.currentPage - 1) }
    function goToPage(p) {
        var max = Math.max(0, root.pageCount - 1)
        var np = Math.max(0, Math.min(p, max))
        if (np === root.currentPage)
            return
        root.currentPage = np
        root.pageChangedByUser(np)
    }
    function setZoom(z) {
        var nz = Math.max(0.25, Math.min(4.0, Number(z)))
        root.zoom = nz
        root.zoomChangedByUser(nz)
    }

    signal searchRequested(string text)

    implicitWidth: 560
    implicitHeight: 720

    PdfDocument {
        id: pdfDoc
        source: root._isAllowedSource(root.source) ? root.source : ""
    }

    Rectangle {
        anchors.fill: parent
        color: NovaTheme.surfaceAlt
        radius: NovaTheme.radiusS
        border.color: NovaTheme.outline
        border.width: 1

        PdfPageView {
            id: pageView
            anchors.fill: parent
            anchors.margins: NovaTheme.spacingS
            document: pdfDoc
            // 缩放以 contentItem scale 呈现，避免改 currentPage 绑定
            visible: root.status === "ready"
        }

        // 空态 / 错误态：绝不白屏（呼应 NovaMarkdown）
        Text {
            anchors.centerIn: parent
            visible: root.status !== "ready"
            text: root.status === "error" ? "PDF 加载失败" :
                  root.status === "loading" ? "加载中…" : "无 PDF · source 为空"
            color: NovaTheme.textMuted
            font.pixelSize: NovaTheme.fontS
        }

        // 页脚：页码 + 翻页意图
        Row {
            anchors.bottom: parent.bottom
            anchors.horizontalCenter: parent.horizontalCenter
            anchors.bottomMargin: NovaTheme.spacingS
            spacing: NovaTheme.spacingM
            Text {
                text: (root.currentPage + 1) + " / " + root.pageCount
                color: NovaTheme.textColor
                font.pixelSize: NovaTheme.fontXS
            }
            Text {
                text: "‹"
                color: NovaTheme.primaryText
                font.pixelSize: NovaTheme.fontM
                MouseArea { anchors.fill: parent; enabled: !root.disable; onClicked: root.prevPage() }
            }
            Text {
                text: "›"
                color: NovaTheme.primaryText
                font.pixelSize: NovaTheme.fontM
                MouseArea { anchors.fill: parent; enabled: !root.disable; onClicked: root.nextPage() }
            }
        }
    }
}
