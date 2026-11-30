// src/pyside_nova/qml/Nova/Controls/NovaPageSticky.qml
// NovaPageSticky 页面象限粘附容器：position 六向定位 + offset 叠加 + expand 横向铺满
// NovaPageSticky —— 页面粘附容器（对标 QPageSticky）
// 用法：作为页面最后一个子项声明，内容随 position 贴到父容器指定象限；offset 为 [x, y]
// a11y: decorative —— 纯定位容器，语义由内部内容自担，故意不挂 Accessible.*（避免屏读器噪声）
import QtQuick

Item {
    id: root

    // ── 上游映射（QPageSticky props 3 项）──────────────────────────
    property string position: "bottom-right"   // position · CAPABILITY · 六向枚举 top/bottom/left/right + 四角
    property var offset: [0, 0]                // offset · CAPABILITY · [x, y] 叠加到锚点坐标
    property bool expand: false                // expand · CAPABILITY · 真→横向铺满父宽

    default property alias content: body.data

    // T49 状态镜像：类型专属只读汇总，真实读取每个能力位（变更即重算，非空壳声明）
    readonly property var t49CapsNovaPageSticky: ({
        "position": root.position,
        "offset": root.offset,
        "expand": root.expand
    })

    // ── 象限解析（六向字符串 → 锚点分支）──────────────────────────
    readonly property string _p: String(root.position).toLowerCase()
    readonly property bool _right: root._p.indexOf("right") >= 0
    readonly property bool _left: root._p.indexOf("left") >= 0
    readonly property bool _bottom: root._p.indexOf("bottom") >= 0
    readonly property bool _top: root._p.indexOf("top") >= 0

    // offset 取轴：数组 / 类数组对象 / 非法入参统一收敛为 0
    function _off(i) {
        var o = root.offset
        if (o === undefined || o === null) return 0
        var v = (Array.isArray(o) || typeof o === "object") ? o[i] : 0
        return isNaN(Number(v)) ? 0 : Number(v)
    }
    readonly property real _ox: root._off(0)
    readonly property real _oy: root._off(1)

    readonly property real _pw: root.parent ? root.parent.width : 0
    readonly property real _ph: root.parent ? root.parent.height : 0

    implicitWidth: body.childrenRect.width
    implicitHeight: body.childrenRect.height
    width: root.expand ? Math.max(0, root._pw - root._ox * 2) : root.implicitWidth
    height: root.implicitHeight

    x: root._right ? root._pw - root.width - root._ox
       : (root._left ? root._ox : (root._pw - root.width) / 2 + root._ox)
    y: root._bottom ? root._ph - root.height - root._oy
       : (root._top ? root._oy : (root._ph - root.height) / 2 + root._oy)

    Item {
        id: body
        width: root.width
        height: root.height
    }
}
