# NovaKiosk · 组合根容器

> **模块** `Nova.Composite.LayoutShell` · **分类** 未分类 · **pyside-nova 1.16.0** · API 冻结指纹 `d7a35b44aabff803` · **23/23 天花板销号** · a11y `decorative`
> 本页由 `scripts/gen_apidocs.py` 从冻结事实源自动生成，**禁止手工编辑**；重跑生成器即可同步。

## 概览

NovaKiosk 通用 Kiosk 一体机壳：品牌区 + 角色栏 + 页面舞台 + 告警区 + 状态栏 + 人工闸门 + 浮层 组合态（宪法第 9 章 CC-1~CC-8）：根内 _ 私有 readonly 声明唯一组合上下文，全槽共享； 相邻边界只有一条 NovaSeparator；身份装饰一律抽象几何（递进角色楔 / 三态联锁点 / 告警刻线 / 页轨刻度 / 方章折角 / 单色系发丝），不仿交互控件、不同屏撞色；折叠锚链恒定。

- **源码**：`Nova/Composite/LayoutShell/NovaKiosk.qml`

## Props

| 属性 | 类型 | 默认值 |
|---|---|---|
| `alarmCollapsed` | `bool` | `false` |
| `alarmSize` | `real` | `300` |
| `bordered` | `bool` | `true` |
| `brandHeight` | `real` | `64` |
| `breakpoint` | `int` | `1100` |
| `defaultPage` | `string` | `"overview"` |
| `kioskMode` | `string` | `"kiosk"` |
| `belowBreakpoint` *(只读)* | `bool` | `width > 0 && width < root.breakpoint` |
| `roleList` | `var` | `["operator", "supervisor", "maintainer"]` |
| `safeArea` | `int` | `0` |
| `showAlarm` | `bool` | `true` |
| `showBrand` | `bool` | `true` |
| `showRoleBar` | `bool` | `true` |
| `showStatus` | `bool` | `true` |
| `statusHeight` | `real` | `56` |

## Slots

| 槽位 | 类型 | 说明 |
|---|---|---|
| `alarmSlot` | `alias` | 业务内容注入槽；顶层须 `anchors.fill: parent`（CC-6） |
| `brandSlot` | `alias` | 业务内容注入槽；顶层须 `anchors.fill: parent`（CC-6） |
| `gateSlot` | `alias` | 业务内容注入槽；顶层须 `anchors.fill: parent`（CC-6） |
| `overlaySlot` | `alias` | 业务内容注入槽；顶层须 `anchors.fill: parent`（CC-6） |
| `pageSlot` | `alias` | 业务内容注入槽；顶层须 `anchors.fill: parent`（CC-6） |
| `roleBarSlot` | `alias` | 业务内容注入槽；顶层须 `anchors.fill: parent`（CC-6） |
| `statusSlot` | `alias` | 业务内容注入槽；顶层须 `anchors.fill: parent`（CC-6） |

## Events / Signals

| 信号 | 参数 | 语义 |
|---|---|---|
| `ackRequested` | `string alarmId` | 组件只 emit，不自写宿主状态 |
| `commandIntent` | `string id, string action, bool confirmed` | 组件只 emit，不自写宿主状态 |
| `freezeRequested` | — | 组件只 emit，不自写宿主状态 |
| `pageRequested` | `string page` | 组件只 emit，不自写宿主状态 |
| `roleRequested` | `string role` | 组件只 emit，不自写宿主状态 |

## Methods

| 方法 | 参数 | 语义 |
|---|---|---|
| `emitCommand` | `id, action, confirmed` | 命令式调用 |
| `requestAck` | `alarmId` | 命令式调用 |
| `requestFreeze` | — | 命令式调用 |
| `requestPage` | `page` | 命令式调用 |
| `requestRole` | `role` | 命令式调用 |

## 最小示例

```qml
import QtQuick
import Nova.Composite.LayoutShell

NovaKiosk {
    anchors.fill: parent

    alarmSlot: Item {
        anchors.fill: parent
        // 业务内容：注入顶层须铺满（CC-6）
    }
}
```

## 三态装配图

（未找到对应装配图）

## 相关

- [23 项组合根容器总览](index.md)
- [69 张三态装配图索引](showcase.md)
- [CARF-R 23/23 销号台账](../prescript/AUDIT_CEILING.md)
- [组件清单（157 项）](../COMPONENT_LIST.md)
- [API 冻结清单](../API_FREEZE.md)
