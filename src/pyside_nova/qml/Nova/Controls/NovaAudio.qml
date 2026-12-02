// src/pyside_nova/qml/Nova/Controls/NovaAudio.qml
// NovaAudio —— 音频播放（对标 Quasar QAudio）：QtMultimedia Audio 的意图化轻量包装。
// 工业 HMI 声光报警的“声音”承载（清单 §1 #11）：src 驱动、play/stop 意图、loop/volume 配置。
// 惰性创建对齐 NovaVideo：src 为空不实例化 Audio（无音频服务环境初始化会挂死/崩溃，坑位 49），
//   sourceComponent 默认 null，宿主需要真实播放时按需注入；本组件自身只发意图、不抢音频服务。
// 契约统一：disable / a11yLabel；a11y semantic 容器，控制语义由宿主注入的按钮承担。
pragma ComponentBehavior: Bound

import QtQuick
import QtMultimedia
import Nova.Services

Item {
    id: root

    property string a11yLabel: ""
    Accessible.role: Accessible.Grouping
    Accessible.name: root.a11yLabel !== "" ? root.a11yLabel : "NovaAudio"

    objectName: root.name !== "" ? "nova-audio-" + root.name : ""

    // ── 上游映射（QAudio / 工业声光报警扩展）──────────────────────
    property string name: ""                       // · 表单标识
    property url src: ""                           // src · CAPABILITY · 音频源
    property real volume: 1.0                      // volume · CAPABILITY · 0.0–1.0
    property bool loop: false                      // loop · CAPABILITY · 循环播放（报警持续音）
    property bool autoPlay: false                  // auto-play · CAPABILITY
    property bool mute: false                      // mute · CAPABILITY
    property bool disable: false                   // disable · CAPABILITY
    readonly property bool playing: root._playing  // 只读：播放态（由意图驱动）
    readonly property bool hasSource: root.src.toString() !== ""

    // 坑位 86：src/volume 为属性，其 srcChanged/volumeChanged 由 QML 自动派生，禁再显式声明同名 signal。
    signal playRequested()                         // play · 意图：请求播放（宿主接线）
    signal pauseRequested()                        // pause · 意图
    signal stopRequested()                         // stop · 意图
    signal volumeIntent(real volume)               // 音量意图（避开 volumeChanged 自动派生撞名）

    property bool _playing: false
    property real _volumeClamped: Math.max(0, Math.min(1, Number(root.volume)))

    // T49 状态镜像
    readonly property var t49CapsNovaAudio: ({
        "name": root.name,
        "src": root.src,
        "volume": root.volume,
        "loop": root.loop,
        "autoPlay": root.autoPlay,
        "mute": root.mute,
        "disable": root.disable,
        "playing": root.playing,
        "hasSource": root.hasSource
    })

    onVolumeChanged: root.volumeIntent(root.volume)

    // ── 意图通道（只发意图，不直控音频服务）────────────────────────
    function play() {
        if (root.disable || !root.hasSource)
            return false
        root._playing = true
        root.playRequested()
        return true
    }
    function pause() {
        if (!root._playing)
            return false
        root._playing = false
        root.pauseRequested()
        return true
    }
    function stop() {
        root._playing = false
        root.stopRequested()
        return true
    }

    // autoPlay：源就绪且可用时请求一次播放
    onHasSourceChanged: {
        if (root.hasSource && root.autoPlay && !root.disable)
            root.play()
    }

    // ── 惰性播放器槽（默认不实例化；宿主按需注入 sourceComponent）──
    Loader {
        id: audioSlot
        anchors.fill: parent
        active: false
        sourceComponent: null
    }

    // 无源占位提示（令牌取色，零外部资源）
    Rectangle {
        anchors.fill: parent
        color: NovaTheme.surfaceAlt
        visible: !root.hasSource
        Text {
            anchors.centerIn: parent
            text: "设置 src 播放音频（声光报警）"
            color: NovaTheme.textMuted
            font.pixelSize: NovaTheme.fontS
        }
    }

    implicitWidth: 240
    implicitHeight: 48
}
