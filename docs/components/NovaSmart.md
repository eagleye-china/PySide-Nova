# NovaSmart · 组合根容器

> **模块** `Nova.Composite.LayoutShell` · **分类** 未分类 · **pyside-nova 1.17.0** · API 冻结指纹 `4c72a4ba13283ed3` · **23/23 天花板销号** · a11y `decorative`
> 本页由 `scripts/gen_apidocs.py` 从冻结事实源自动生成，**禁止手工编辑**；重跑生成器即可同步。

## 概览

NovaSmart 卓越智慧工厂 · 认知底座舞台壳：愿景区 + 全局视界带 + 能力域导航 + 主舞台 + 证据带 + 基座带 + 人在回路闸门 法源《智慧工厂：从自动化孤岛到自主运行》（小诺著 · 旗舰版 v1.0.0）：卷首六条主线 / 五个问题 / 闭环主线 （感知—诊断—预测—决策—受控执行）/ L1–L5 成熟度 / 自主运行与人机共生 / 可证伪·可降级·可审计。 壳只托管中性几何与意图转发：七槽内容、能力域、视图、指标、证据、状态、闸门判定全由宿主注入；

- **源码**：`Nova/Composite/LayoutShell/NovaSmart.qml`

## Props

| 属性 | 类型 | 默认值 |
|---|---|---|
| `bordered` | `bool` | `true` |
| `brandHeight` | `real` | `64` |
| `breakpoint` | `int` | `1180` |
| `defaultLane` | `string` | `"overview"` |
| `detailWidth` | `real` | `320` |
| `domains` | `var` | `[]` |
| `horizonCollapsed` | `bool` | `false` |
| `horizonHeight` | `real` | `88` |
| `layoutMode` | `string` | `"balanced"` |
| `navWidth` | `real` | `200` |
| `belowBreakpoint` *(只读)* | `bool` | `width > 0 && width < root.breakpoint` |
| `safeArea` | `int` | `0` |
| `showBrand` | `bool` | `true` |
| `showDetail` | `bool` | `true` |
| `showHorizon` | `bool` | `true` |
| `showNav` | `bool` | `true` |
| `showStatus` | `bool` | `true` |
| `signatureDark` | `bool` | `true` |
| `statusHeight` | `real` | `56` |

## Slots

| 槽位 | 类型 | 说明 |
|---|---|---|
| `brandSlot` | `alias` | 业务内容注入槽；顶层须 `anchors.fill: parent`（CC-6） |
| `detailSlot` | `alias` | 业务内容注入槽；顶层须 `anchors.fill: parent`（CC-6） |
| `gateSlot` | `alias` | 业务内容注入槽；顶层须 `anchors.fill: parent`（CC-6） |
| `horizonSlot` | `alias` | 业务内容注入槽；顶层须 `anchors.fill: parent`（CC-6） |
| `navSlot` | `alias` | 业务内容注入槽；顶层须 `anchors.fill: parent`（CC-6） |
| `stageSlot` | `alias` | 业务内容注入槽；顶层须 `anchors.fill: parent`（CC-6） |
| `statusSlot` | `alias` | 业务内容注入槽；顶层须 `anchors.fill: parent`（CC-6） |

## Events / Signals

| 信号 | 参数 | 语义 |
|---|---|---|
| `actionIntent` | `string key, string kind, bool confirmed` | 组件只 emit，不自写宿主状态 |
| `exportRequested` | `string scope` | 组件只 emit，不自写宿主状态 |
| `laneRequested` | `string lane` | 组件只 emit，不自写宿主状态 |
| `reviewRequested` | `string key` | 组件只 emit，不自写宿主状态 |
| `suspendRequested` | — | 组件只 emit，不自写宿主状态 |
| `viewRequested` | `string view` | 组件只 emit，不自写宿主状态 |

## Methods

| 方法 | 参数 | 语义 |
|---|---|---|
| `emitAction` | `key, kind, confirmed` | 命令式调用 |
| `requestExport` | `scope` | 命令式调用 |
| `requestLane` | `lane` | 命令式调用 |
| `requestReview` | `key` | 命令式调用 |
| `requestSuspend` | — | 命令式调用 |
| `requestView` | `view` | 命令式调用 |

## 最小示例

```qml
import QtQuick
import Nova.Composite.LayoutShell

NovaSmart {
    anchors.fill: parent

    brandSlot: Item {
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
- [组件清单（168 项）](../COMPONENT_LIST.md)
- [API 冻结清单](../API_FREEZE.md)
