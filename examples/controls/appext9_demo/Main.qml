// examples/controls/appext9_demo/Main.qml
// Quasar 官方应用扩展 9 项对标 · 7 个新增公共类型的意图化接线示例（1.18.0）
// 全部取自 Nova 库组件（零手搓），颜色走 NovaTheme 令牌；只发意图、业务由宿主接线。
pragma ComponentBehavior: Bound

import QtQuick
import QtQuick.Controls
import Nova.Services
import Nova.Controls
import Nova.Composite.LayoutShell

ApplicationWindow {
    id: win
    width: 1180
    height: 760
    visible: true
    title: "Nova · Quasar 官方应用扩展对标 9 项 Demo"

    // 主机侧记录意图（示例：不写盘、不抢服务）
    property string lastIntent: ""

    Column {
        anchors.fill: parent
        anchors.margins: 16
        spacing: 12

        Text {
            text: "意图记录：" + (win.lastIntent !== "" ? win.lastIntent : "（点击任一组件）")
            color: NovaTheme.textColor
            font.pixelSize: NovaTheme.fontS
        }

        Row {
            width: parent.width
            height: 300
            spacing: 16

            // ③ Flashcard：二次确认揭示
            NovaFlashcard {
                width: 240; height: 180
                requireConfirm: true
                frontDelegate: Component {
                    Rectangle { color: NovaTheme.surfaceAlt
                        Text { anchors.centerIn: parent; text: "点检步骤（正面）"; color: NovaTheme.textColor } }
                }
                backDelegate: Component {
                    Rectangle { color: NovaTheme.surface
                        Text { anchors.centerIn: parent; text: "步骤细节（背面）"; color: NovaTheme.primaryText } }
                }
                onRevealRequested: win.lastIntent = "flashcard.revealRequested（宿主二次确认）"
            }

            // ④ Scroller：班次时间滚轮
            NovaScroller {
                width: 160; height: 240
                model: ["00:00", "08:00", "12:00", "16:00", "20:00", "24:00"]
                onValueChangedByUser: function(v) { win.lastIntent = "scroller.value=" + v }
            }

            // ⑥ IconPicker：语义分类过滤
            NovaIconPicker {
                width: 280; height: 240
                category: "field"
                onIconSelected: function(name) { win.lastIntent = "iconPicker.selected=" + name }
            }
        }

        Row {
            width: parent.width
            height: 380
            spacing: 16

            // ⑧ Calendar：维护排班
            NovaCalendar {
                width: 380; height: 340
                events: [
                    { "date": "2026/12/2", "title": "点检 A 线", "severity": "major", "owner": "班组甲" }
                ]
                onDateSelected: function(d) { win.lastIntent = "calendar.date=" + d }
                onEventClicked: function(e) { win.lastIntent = "calendar.event=" + e.title }
            }

            // ⑨ PdfViewer：SOP 离线查阅（source 为空走空态，绝不白屏）
            NovaPdfViewer {
                width: 300; height: 340
                onSourceRejected: function(u) { win.lastIntent = "pdf.sourceRejected=" + u }
            }

            Column {
                width: 400
                height: 340
                spacing: 12

                // ⑤ Window：EGLFS 伪窗口面板
                NovaWindow {
                    width: 380; height: 160
                    title: "设备面板（可拖拽/缩放）"
                    Text { text: "内容槽注入"; color: NovaTheme.textColor }
                    onGeometryChangeIntent: function(g) { win.lastIntent = "window.geometry=" + g.width + "x" + g.height }
                    onCloseRequested: win.lastIntent = "window.closeRequested"
                }

                // ⑦ MediaPlayer：声光报警统一控制条
                NovaMediaPlayer {
                    width: 380
                    title: "告警音源（意图化）"
                    alarmPriority: 2
                    onPlayRequested: win.lastIntent = "media.playRequested"
                    onAlarmRaised: function(p) { win.lastIntent = "media.alarmRaised=" + p }
                }
            }
        }
    }
}
