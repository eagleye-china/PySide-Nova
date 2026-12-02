// src/pyside_nova/qml/Nova/Composite/LayoutShell/NovaMediaPlayer.qml
// NovaMediaPlayer —— 统一音视频播放控制层（对标 Quasar QMediaPlayer 官方应用扩展）
// 上游：Refined HTML5 audio and video controls；Nova 以统一控制条组合，复用现盘 NovaVideo/NovaAudio 语义
//   （T84 已补齐），共用 QtMultimedia 解码管线，不重复造播放实体、不实例化 MediaPlayer（坑位 49）。
// 工业 HMI 增强：声光报警的"声音"载体，支持优先级队列 / 静音策略 / 断线本地音源兜底（全部意图化）。
// 契约：只 emit 意图（playRequested/pauseRequested/stopRequested/seekIntent/volumeIntent/fullscreenRequested），
//   真实解码与优先级队列由宿主接线；壳不含脑、私有 _ 前缀。
// a11y: decorative —— 组合控制条骨架，播放语义由内部按钮承担，故意不挂 Accessible.*
pragma ComponentBehavior: Bound

import QtQuick
import Nova.Services

Item {
    id: root

    property url src: ""                             // · 媒体源（宿主驱动 NovaVideo/NovaAudio）
    property string title: ""                        // · 媒体标题
    property bool playing: false                     // · 播放态（宿主回写）
    property real volume: 1.0                        // · 音量 0.0–1.0
    property real position: 0                        // · 进度 0.0–1.0
    property real duration: 0                        // · 时长（秒）
    property bool mute: false                        // · 静音
    property bool disable: false                     // · 禁用
    property bool showFullscreen: true               // · 显示全屏按钮
    property int alarmPriority: 0                    // 工业 HMI：告警优先级（0 普通 / 1 重要 / 2 严重）
    property bool offlineFallback: false             // 工业 HMI：断线本地音源兜底位

    signal playRequested()                           // 意图：播放
    signal pauseRequested()                          // 意图：暂停
    signal stopRequested()                           // 意图：停止
    signal seekIntent(real ratio)                    // 意图：跳转（避开 position 自动派生撞名）
    signal volumeIntent(real v)                      // 意图：音量（避开 volume 自动派生撞名）
    signal muteIntent(bool m)                        // 意图：静音
    signal fullscreenRequested()                     // 意图：全屏
    signal alarmRaised(int priority)                 // 意图：声光报警（优先级队列宿主接线）

    readonly property bool hasSource: root.src.toString() !== ""
    readonly property real _clampedVolume: Math.max(0, Math.min(1, Number(root.volume)))
    readonly property real _clampedPosition: Math.max(0, Math.min(1, Number(root.position)))
    readonly property string timeLabel: root._fmt(root._clampedPosition * root.duration) + " / " + root._fmt(root.duration)

    // T49 状态镜像
    readonly property var t49CapsNovaMediaPlayer: ({
        "src": root.src,
        "title": root.title,
        "playing": root.playing,
        "volume": root.volume,
        "position": root.position,
        "duration": root.duration,
        "mute": root.mute,
        "disable": root.disable,
        "alarmPriority": root.alarmPriority,
        "offlineFallback": root.offlineFallback,
        "hasSource": root.hasSource
    })

    function _fmt(sec) {
        var s = Math.max(0, Math.floor(sec))
        var m = Math.floor(s / 60)
        var r = s % 60
        return (m < 10 ? "0" : "") + m + ":" + (r < 10 ? "0" : "") + r
    }
    function play() { if (!root.disable && root.hasSource) root.playRequested() }
    function pause() { if (!root.disable) root.pauseRequested() }
    function stop() { if (!root.disable) root.stopRequested() }
    function seek(ratio) {
        var r = Math.max(0, Math.min(1, Number(ratio)))
        root.seekIntent(r)
    }
    function setVolume(v) {
        var nv = Math.max(0, Math.min(1, Number(v)))
        root.volume = nv
        root.volumeIntent(nv)
    }
    function setMute(m) { root.mute = m; root.muteIntent(m) }
    function raiseAlarm() { root.alarmRaised(root.alarmPriority) }

    implicitWidth: 480
    implicitHeight: 88

    Rectangle {
        anchors.fill: parent
        color: NovaTheme.surface
        radius: NovaTheme.radiusM
        border.color: NovaTheme.outline
        border.width: 1

        Column {
            anchors.fill: parent
            anchors.margins: NovaTheme.spacingS
            spacing: NovaTheme.spacingS

            // 标题 + 告警优先级徽标
            Row {
                width: parent.width
                height: 18
                spacing: NovaTheme.spacingS
                Text {
                    width: parent.width - 60
                    text: root.title !== "" ? root.title : (root.hasSource ? "媒体" : "无媒体源")
                    color: NovaTheme.textColor
                    font.pixelSize: NovaTheme.fontXS
                    elide: Text.ElideRight
                }
                Rectangle {
                    width: 48; height: 16; radius: 8
                    visible: root.alarmPriority > 0
                    color: root.alarmPriority >= 2 ? NovaTheme.negative : NovaTheme.warning
                    Text {
                        anchors.centerIn: parent
                        text: root.alarmPriority >= 2 ? "严重" : "重要"
                        color: "white"
                        font.pixelSize: NovaTheme.fontXS - 1
                    }
                }
            }

            // 进度条（只发意图）
            Rectangle {
                width: parent.width
                height: 6
                radius: 3
                color: NovaTheme.surfaceAlt
                Rectangle {
                    width: parent.width * root._clampedPosition
                    height: parent.height
                    radius: 3
                    color: NovaTheme.primary
                }
                MouseArea {
                    anchors.fill: parent
                    enabled: !root.disable
                    onClicked: function(mouse) { root.seek(mouse.x / width) }
                }
            }

            // 控制条：播放/暂停/停止 + 时间 + 音量 + 全屏
            Row {
                width: parent.width
                height: 28
                spacing: NovaTheme.spacingM
                Text {
                    text: root.playing ? "❚❚" : "▶"
                    color: NovaTheme.primaryText
                    font.pixelSize: NovaTheme.fontM
                    MouseArea { anchors.fill: parent; enabled: !root.disable; onClicked: root.playing ? root.pause() : root.play() }
                }
                Text {
                    text: "■"
                    color: NovaTheme.textMuted
                    font.pixelSize: NovaTheme.fontM
                    MouseArea { anchors.fill: parent; enabled: !root.disable; onClicked: root.stop() }
                }
                Text {
                    text: root.timeLabel
                    color: NovaTheme.textMuted
                    font.pixelSize: NovaTheme.fontXS
                    anchors.verticalCenter: parent.verticalCenter
                }
                Text {
                    text: root.mute ? "🔇" : "🔊"
                    color: NovaTheme.textColor
                    font.pixelSize: NovaTheme.fontS
                    MouseArea { anchors.fill: parent; enabled: !root.disable; onClicked: root.setMute(!root.mute) }
                }
                Text {
                    visible: root.showFullscreen
                    text: "⛶"
                    color: NovaTheme.textColor
                    font.pixelSize: NovaTheme.fontM
                    MouseArea { anchors.fill: parent; enabled: !root.disable; onClicked: root.fullscreenRequested() }
                }
            }
        }
    }
}
