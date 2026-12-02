# NovaMediaPlayer · 组合根容器

> **模块** `Nova.Composite.LayoutShell` · **分类** 未分类 · **pyside-nova 1.18.0** · API 冻结指纹 `86e9e6c9ec4a09c0` · **25/25 天花板销号** · a11y `decorative`
> 本页由 `scripts/gen_apidocs.py` 从冻结事实源自动生成，**禁止手工编辑**；重跑生成器即可同步。

## 概览

NovaMediaPlayer —— 统一音视频播放控制层（对标 Quasar QMediaPlayer 官方应用扩展） 上游：Refined HTML5 audio and video controls；Nova 以统一控制条组合，复用现盘 NovaVideo/NovaAudio 语义 （T84 已补齐），共用 QtMultimedia 解码管线，不重复造播放实体、不实例化 MediaPlayer（坑位 49）。 工业 HMI 增强：声光报警的"声音"载体，支持优先级队列 / 静音策略 / 断线本地音源兜底（全部意图化）。

- **源码**：`Nova/Composite/LayoutShell/NovaMediaPlayer.qml`

## Props

| 属性 | 类型 | 默认值 |
|---|---|---|
| `alarmPriority` | `int` | `0` |
| `disable` | `bool` | `false` |
| `duration` | `real` | `0` |
| `mute` | `bool` | `false` |
| `offlineFallback` | `bool` | `false` |
| `playing` | `bool` | `false` |
| `position` | `real` | `0` |
| `hasSource` *(只读)* | `bool` | `root.src.toString() !== ""` |
| `t49CapsNovaMediaPlayer` *(只读)* | `var` | `({` |
| `timeLabel` *(只读)* | `string` | `root._fmt(root._clampedPosition * root.duration) + " / " + root._fmt(root.duration)` |
| `showFullscreen` | `bool` | `true` |
| `src` | `url` | `""` |
| `title` | `string` | `""` |
| `volume` | `real` | `1.0` |

## Slots

（无 alias 槽位）

## Events / Signals

| 信号 | 参数 | 语义 |
|---|---|---|
| `alarmRaised` | `int priority` | 组件只 emit，不自写宿主状态 |
| `fullscreenRequested` | — | 组件只 emit，不自写宿主状态 |
| `muteIntent` | `bool m` | 组件只 emit，不自写宿主状态 |
| `pauseRequested` | — | 组件只 emit，不自写宿主状态 |
| `playRequested` | — | 组件只 emit，不自写宿主状态 |
| `seekIntent` | `real ratio` | 组件只 emit，不自写宿主状态 |
| `stopRequested` | — | 组件只 emit，不自写宿主状态 |
| `volumeIntent` | `real v` | 组件只 emit，不自写宿主状态 |

## Methods

| 方法 | 参数 | 语义 |
|---|---|---|
| `pause` | — | 命令式调用 |
| `play` | — | 命令式调用 |
| `raiseAlarm` | — | 命令式调用 |
| `seek` | `ratio` | 命令式调用 |
| `setMute` | `m` | 命令式调用 |
| `setVolume` | `v` | 命令式调用 |
| `stop` | — | 命令式调用 |

## 最小示例

```qml
import QtQuick
import Nova.Composite.LayoutShell

NovaMediaPlayer {
    anchors.fill: parent
}
```

## 三态装配图

（未找到对应装配图）

## 相关

- [25 项组合根容器总览](index.md)
- [75 张三态装配图索引](showcase.md)
- [CARF-R 25/25 销号台账](../prescript/AUDIT_CEILING.md)
- [组件清单（175 项）](../COMPONENT_LIST.md)
- [API 冻结清单](../API_FREEZE.md)
