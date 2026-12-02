# NovaWindow · 组合根容器

> **模块** `Nova.Composite.LayoutShell` · **分类** 未分类 · **pyside-nova 1.18.0** · API 冻结指纹 `86e9e6c9ec4a09c0` · **25/25 天花板销号** · a11y `decorative`
> 本页由 `scripts/gen_apidocs.py` 从冻结事实源自动生成，**禁止手工编辑**；重跑生成器即可同步。

## 概览

NovaWindow —— 浮动/可移动/可缩放的内嵌伪窗口面板（对标 Quasar QWindow 官方应用扩展） 上游：Floating, movable and resizable window panels。 ⚠️ EGLFS 硬约束：Kiosk 主力图形栈同一时间仅支持一个全屏窗口，故本组件实现为 QML Item「面板」 而非真多 Window；拖拽标题栏 + 八向缩放手柄 + 置顶层级全部在单窗口内完成，文档明示差异。

- **源码**：`Nova/Composite/LayoutShell/NovaWindow.qml`

## Props

| 属性 | 类型 | 默认值 |
|---|---|---|
| `closable` | `bool` | `true` |
| `disable` | `bool` | `false` |
| `geometry` | `rect` | `Qt.rect(0, 0, 480, 320)` |
| `minHeight` | `real` | `120` |
| `minWidth` | `real` | `160` |
| `movable` | `bool` | `true` |
| `resizable` | `bool` | `true` |
| `t49CapsNovaWindow` *(只读)* | `var` | `({` |
| `title` | `string` | `""` |

## Slots

（无 alias 槽位）

## Events / Signals

| 信号 | 参数 | 语义 |
|---|---|---|
| `activated` | — | 组件只 emit，不自写宿主状态 |
| `closeRequested` | — | 组件只 emit，不自写宿主状态 |
| `geometryChangeIntent` | `rect g` | 组件只 emit，不自写宿主状态 |

## Methods

| 方法 | 参数 | 语义 |
|---|---|---|
| `close` | — | 命令式调用 |
| `moveTo` | `x, y` | 命令式调用 |
| `resizeTo` | `w, h` | 命令式调用 |

## 最小示例

```qml
import QtQuick
import Nova.Composite.LayoutShell

NovaWindow {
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
