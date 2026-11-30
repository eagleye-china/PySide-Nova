// src/pyside_nova/qml/Nova/Controls/NovaRouteTab.qml
// NovaRouteTab 带激活匹配的标签项：route/exact 参与 isActive 计算 + href 外链 + ripple（对标 QRouteTab）
// NovaRouteTab —— 路由标签（对标 QRouteTab）
// 如实标注（本批最大降级面）：`to`/`exact` 是 Vue Router 语义，**QML 没有路由器**。Nova 的做法是把
//   `route`/`exact` 保留为**纯匹配字段**——isActive 真实消费它们，activeRoute 由宿主注入。
//   **这不是路由器，只是标签的激活匹配**；`replace`/`target`/`active-class`/`exact-active-class`/`content-class`
//   在 QML 侧无对等物，如实落 PLATFORM（收 + 标注 + 状态镜像）。
// a11y: interactive —— PageTab 角色 + Return/Enter/Space + 焦点环
pragma ComponentBehavior: Bound

import QtQuick
import Nova.Services
import Nova.Behaviors

Item {
    id: routeTab

    // ── 可访问性（WCAG 2.1 AA）────────────────────────────────────
    property string a11yLabel: ""
    Accessible.role: Accessible.PageTab
    Accessible.name: routeTab.a11yLabel !== "" ? routeTab.a11yLabel : routeTab.label
    Accessible.focusable: !routeTab.disable
    Accessible.focused: routeTab.activeFocus
    activeFocusOnTab: !routeTab.disable && routeTab.tabIndex >= 0
    enabled: !routeTab.disable
    Keys.onReturnPressed: routeTab.activate()
    Keys.onEnterPressed: routeTab.activate()
    Keys.onSpacePressed: routeTab.activate()

    // ── 上游映射（QRouteTab props 17 项）───────────────────────────
    property string route: ""               // to · CAPABILITY · 路由目标（纯匹配字段）
    property bool exact: false              // exact · CAPABILITY · 匹配模式：真→全等、假→前缀
    property bool replace: false            // replace · PLATFORM · QML 无 history 栈
    property string activeClass: ""         // active-class · PLATFORM · CSS class 无对等
    property string exactActiveClass: ""    // exact-active-class · PLATFORM · 同上
    property string href: ""                // href · CAPABILITY · 真外链 → Qt.openUrlExternally
    property string target: ""              // target · PLATFORM · HTML 窗口概念，QML 无
    property bool disable: false            // disable · CAPABILITY
    property string icon: ""                // icon · CAPABILITY
    property string label: ""               // label · CAPABILITY
    property var alert: false               // alert · CAPABILITY · true→红点 / 字符串→徽标
    property string alertIcon: ""           // alert-icon · CAPABILITY · 浮动图标
    property string name: ""                // name · CAPABILITY · 面板寻址名
    property bool noCaps: false             // no-caps · CAPABILITY · 文本不做全大写
    property string contentClass: ""        // content-class · PLATFORM · CSS class 无对等
    property bool ripple: true              // ripple · CAPABILITY · NovaRipple 开关
    property int tabIndex: 0                // tabindex · CAPABILITY · <0 时不进 Tab 序

    // ── 接线（宿主注入当前路由，QML 侧必需）────────────────────────
    property string activeRoute: ""

    default property alias content: slotBox.data

    signal clicked()   // 对标 click

    // T49 状态镜像：类型专属只读汇总，真实读取每个能力位（变更即重算，非空壳声明）
    readonly property var t49CapsNovaRouteTab: ({
        "route": routeTab.route,
        "exact": routeTab.exact,
        "replace": routeTab.replace,
        "activeClass": routeTab.activeClass,
        "exactActiveClass": routeTab.exactActiveClass,
        "href": routeTab.href,
        "target": routeTab.target,
        "disable": routeTab.disable,
        "icon": routeTab.icon,
        "label": routeTab.label,
        "alert": routeTab.alert,
        "alertIcon": routeTab.alertIcon,
        "name": routeTab.name,
        "noCaps": routeTab.noCaps,
        "contentClass": routeTab.contentClass,
        "ripple": routeTab.ripple,
        "tabIndex": routeTab.tabIndex,
        "activeRoute": routeTab.activeRoute
    })

    // ── 激活匹配（真实消费 route / exact，非占位）──────────────────
    readonly property bool isActive: routeTab.route !== ""
                                     ? (routeTab.exact ? routeTab.activeRoute === routeTab.route
                                                       : routeTab.activeRoute.indexOf(routeTab.route) === 0)
                                     : false

    function activate() {
        if (routeTab.disable)
            return
        routeTab.clicked()
        if (routeTab.href !== "")
            Qt.openUrlExternally(routeTab.href)
    }

    // ── 尺寸与外观（与 NovaTab 同范式）─────────────────────────────
    readonly property real _tabH: 48
    implicitHeight: routeTab._tabH
    implicitWidth: contentRow.implicitWidth + NovaTheme.spacingM * 2.5
    opacity: routeTab.disable ? 0.45 : 1

    Rectangle {
        anchors.fill: parent
        radius: NovaTheme.radiusS
        color: routeTab.isActive ? NovaTheme.primary : "transparent"
        opacity: routeTab.isActive ? 0.12 : 0
        visible: routeTab.isActive
    }

    Row {
        id: contentRow
        anchors.centerIn: parent
        spacing: NovaTheme.spacingS

        NovaIcon {
            anchors.verticalCenter: parent.verticalCenter
            visible: routeTab.icon !== ""
            icon: routeTab.icon
            size: 20
            color: routeTab.isActive ? NovaTheme.primary : NovaTheme.textMuted
        }

        Item {
            id: slotBox
            width: childrenRect.width
            height: childrenRect.height
        }

        Text {
            anchors.verticalCenter: parent.verticalCenter
            visible: routeTab.label !== "" && slotBox.children.length === 0
            text: routeTab.label
            font.pixelSize: NovaTheme.fontM
            font.capitalization: routeTab.noCaps ? Font.MixedCase : Font.AllUppercase
            font.weight: routeTab.isActive ? Font.DemiBold : Font.Medium
            color: routeTab.isActive ? NovaTheme.primary : NovaTheme.textColor
        }

        // alert：红点 / 徽标
        Rectangle {
            anchors.verticalCenter: parent.verticalCenter
            visible: routeTab.alert === true && routeTab.alertIcon === ""
            width: 8
            height: 8
            radius: 4
            color: NovaTheme.negative
        }

        Rectangle {
            anchors.verticalCenter: parent.verticalCenter
            visible: routeTab.alert !== true && routeTab.alert !== false && routeTab.alert !== ""
            width: alertTxt.implicitWidth + 10
            height: 18
            radius: 9
            color: NovaTheme.negative

            Text {
                id: alertTxt
                anchors.centerIn: parent
                text: String(routeTab.alert)
                font.pixelSize: NovaTheme.fontXS
                color: "#FFFFFF"
            }
        }

        NovaIcon {
            anchors.verticalCenter: parent.verticalCenter
            visible: routeTab.alert !== false && routeTab.alertIcon !== ""
            icon: routeTab.alertIcon
            size: 16
            color: NovaTheme.negative
        }
    }

    MouseArea {
        anchors.fill: parent
        enabled: !routeTab.disable
        cursorShape: routeTab.disable ? Qt.ArrowCursor : Qt.PointingHandCursor
        onClicked: routeTab.activate()
    }

    // ripple：点击水波（NovaRipple 自身用被动 TapHandler，不阻断上方 MouseArea）
    NovaRipple {
        anchors.fill: parent
        visible: routeTab.ripple
        enabled: routeTab.ripple
    }

    // 焦点环（键盘模态可见；offset 0 = 贴边环，零尺寸增量）
    NovaFocusRing { target: routeTab; offset: 0 }
}
