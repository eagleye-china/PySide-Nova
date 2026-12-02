// src/pyside_nova/qml/Nova/Controls/NovaFlashcard.qml
// NovaFlashcard —— 揭示附加内容的翻转闪卡（对标 Quasar QFlashcard 官方应用扩展）
// 上游：CSS transition flashcards for revealing additional content；Nova 以 QML Rotation + 正/背委托实现。
// 工业 HMI 增强：点检/培训引导卡，翻转需二次确认（requireConfirm）防误触揭示关键步骤。
// 契约：frontDelegate / backDelegate 双委托、revealed 状态、revealRequested 意图（壳不含确认逻辑，由宿主注入）。
// a11y: interactive —— Button 角色，主语义由 a11yLabel 承担
pragma ComponentBehavior: Bound

import QtQuick
import Nova.Behaviors

Item {
    id: root

    property string a11yLabel: ""
    Accessible.role: Accessible.Button
    Accessible.name: root.a11yLabel !== "" ? root.a11yLabel : "NovaFlashcard"
    Accessible.description: root.revealed ? "已揭示背面" : "正面，可翻转揭示"
    activeFocusOnTab: !root.disable
    Keys.onReturnPressed: root._requestReveal()
    Keys.onSpacePressed: root._requestReveal()

    // ── 上游映射（QFlashcard / 揭示卡）────────────────────────────
    property Component frontDelegate: null           // · 正面委托（宿主注入）
    property Component backDelegate: null            // · 背面委托（宿主注入）
    property bool revealed: false                    // · 是否已揭示背面
    property bool requireConfirm: false              // 工业 HMI：揭示需二次确认
    property bool disable: false                     // · 禁用
    property int duration: 260                       // · 翻转时长 ms（Theme 无动效时长令牌，暴露可配）
    property real perspective: 900                   // · 3D 透视深度

    signal revealRequested()                         // 揭示意图（宿主完成二次确认后置 revealed）
    signal revealedChangedByUser(bool value)         // 用户翻转意图（避开 revealed 自动派生撞名，坑位 86）

    readonly property bool hasFront: root.frontDelegate !== null
    readonly property bool hasBack: root.backDelegate !== null

    // T49 状态镜像
    readonly property var t49CapsNovaFlashcard: ({
        "revealed": root.revealed,
        "requireConfirm": root.requireConfirm,
        "disable": root.disable,
        "duration": root.duration,
        "hasFront": root.hasFront,
        "hasBack": root.hasBack
    })

    function _requestReveal() {
        if (root.disable)
            return
        root.revealRequested()
        if (!root.requireConfirm)
            root.revealed = !root.revealed
        root.revealedChangedByUser(root.revealed)
    }
    function reveal() { if (!root.revealed) root._requestReveal() }
    function conceal() { root.revealed = false }
    function toggle() { root._requestReveal() }

    implicitWidth: 280
    implicitHeight: 180

    // 翻转容器：绕 Y 轴 180° 切换正/背，opacity 交叉淡入淡出
    Item {
        id: card
        anchors.fill: parent
        transform: Rotation {
            origin.x: card.width / 2
            origin.y: card.height / 2
            axis { x: 0; y: 1; z: 0 }
            angle: root.revealed ? 180 : 0
            Behavior on angle { NumberAnimation { duration: root.duration; easing.type: Easing.InOutCubic } }
        }

        Loader {
            id: frontLoader
            anchors.fill: parent
            sourceComponent: root.frontDelegate
            visible: !root.revealed
        }
        Loader {
            id: backLoader
            anchors.fill: parent
            sourceComponent: root.backDelegate
            visible: root.revealed
            rotation: 180   // 抵消父级 180°，背面文字正立
        }
    }

    MouseArea {
        anchors.fill: parent
        enabled: !root.disable
        cursorShape: Qt.PointingHandCursor
        onClicked: root._requestReveal()
    }

    NovaFocusRing { target: root; offset: 0 }
}
