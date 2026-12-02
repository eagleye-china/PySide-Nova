# 组合覆盖范式 · Overlay 与 Activity（对标 Quasar 官方应用扩展）

> **性质**：手写范式文档（`docs/prescript/` 非法源、非生成物）· 组合组件宪法的补充范式章节
> **来源**：《pyside-nova 对标 Quasar 官方应用扩展（9 项）· 企业级旗舰版封版方案 v1.1.0》§4.1 / §4.2
> **适用版本**：pyside-nova 1.18.0 · 冻结面 175 类型
> **判定**：🔵 **组合覆盖** —— qoverlay / qactivity 两项**无需新造公共类型**，底层实体均已封版，
>   本页只固化「现有实体如何拼装成对等价能力」的组合范式与工业 HMI 增强语义。
> **关系声明**：Inspired by Quasar · 功能对标、自研实现，非 fork / port（见 [QUASAR_ACKNOWLEDGEMENT.md](../../QUASAR_ACKNOWLEDGEMENT.md)）。

---

## 1. qoverlay → `NovaOverlayHost` + `NovaModal`（组合覆盖）

### 1.1 上游能力与 Nova 对位

| 上游 `@quasar/qoverlay` | Nova 实体 | 物理域 | 状态 |
| :--- | :--- | :--- | :--- |
| 全屏叠加层（fullscreen overlay） | `NovaOverlayHost`（singleton） | Services | 已封版 |
| 组件作用域叠加层（component-scoped） | `NovaModal` + `NovaPopupProxy` | Composite/LayoutShell · Controls | 已封版 |
| 加载遮罩 | `NovaLoadingOverlay`（internal）/ `NovaLoading`（singleton） | Services | 已封版 |

### 1.2 组合范式

```qml
import Nova.Services
import Nova.Composite.LayoutShell

// ① 全屏叠加：交给全局宿主 NovaOverlayHost 挂载（跨页面、跨组件）
//    宿主侧以 NovaOverlayHost 的意图 API 注入，组件不自行 new Window
NovaOverlayHost { /* 宿主单例，业务只调用其 open/close 意图 */ }

// ② 组件级叠加：NovaModal 锚定 + NovaPopupProxy 定位到触发组件
NovaModal {
    // 内容槽注入；焦点由内部交互件承担（decorative 壳不挂 Accessible）
    NovaPopupProxy { /* 锚定目标组件，组件作用域遮罩 */ }
}
```

**分工铁律**：全屏 → `NovaOverlayHost`（全局唯一宿主）；组件级 → `NovaModal` + `NovaPopupProxy`。
不得为叠加层另造 `NovaOverlay.qml`——「库组件优先零手搓」，造重复实体违反组合宪法。

### 1.3 工业 HMI 增强（断线冻结语义）

PLC 断线时，全屏叠加层覆盖「数据冻结」遮罩且**不可关闭**，并写审计留痕：
- 遮罩关闭意图由宿主拦截（`closeRequested` 在 `frozen` 态下拒绝）；
- `frozen` 状态与断线信号同源，遮罩文本、时间戳、审计 ID 由业务槽注入；
- 恢复连线后遮罩按意图撤除，绝不自动消失导致误读实时数据。

> 此语义属**业务注入**，不进 `NovaOverlayHost` 公共面（壳不含脑、只发意图）。

---

## 2. qactivity → `NovaTimeline` + `NovaList`（组合覆盖）

### 2.1 上游能力与 Nova 对位

| 上游 `@quasar/qactivity` | Nova 实体 | 物理域 | 状态 |
| :--- | :--- | :--- | :--- |
| 紧凑活动列表（compact activity lists） | `NovaList` + `NovaTimelineEntry` | Controls | 已封版 |
| 时间线（timelines） | `NovaTimeline` | Controls | 已封版 |
| 活动流语义（Agent/Copilot/Chat） | `NovaAgent` / `NovaCopilot` / `NovaChat` | Composite/LayoutShell | 已封版 |

### 2.2 组合范式

```qml
import Nova.Controls

// ① 活动列表：NovaList 逐项挂 NovaTimelineEntry（紧凑流）
NovaList {
    // delegate: NovaTimelineEntry { timestamp / actor / summary }
}

// ② 时间线：NovaTimeline 按时间轴组织 NovaTimelineEntry（含分组/断点）
NovaTimeline {
    // 条目自带时间戳与分级，语义由条目承担
}
```

**组合宪法对位**（[COMPOSITION_CONSTITUTION.md](../../prescript/COMPOSITION_CONSTITUTION.md)）：活动流是
「内容由槽位注入、壳只托管布局与意图」的范例——`NovaTimeline`/`NovaList` 不预设告警、
角色、写操作语义；`severity`、执行人、时间戳本地化全部由业务 delegate 注入。

### 2.3 工业 HMI 增强（告警事件流分级）

- 告警事件按 `severity` 三级（严重 / 重要 / 提示）着色，走 `NovaTheme.negative/warning/info` 令牌；
- 时间戳本地化由 `NovaI18n` 承载，组件不硬编码时区；
- 交接班 / 点检活动流复用同一范式，不新增「Activity」公共类型。

---

## 3. 与 9 项清单的记账关系

| # | 扩展 | 判定 | 本页职责 |
| :- | :--- | :--- | :--- |
| 1 | `@quasar/qoverlay` | 🔵 组合覆盖 | §1 固化组合范式 + 断线冻结语义（零新类型） |
| 2 | `@quasar/qactivity` | 🔵 组合覆盖 | §2 固化活动流范式 + 分级语义（零新类型） |

其余 7 项（qflashcard / qscroller / qwindow / qiconpicker / qmediaplayer / qcalendar /
qpdfviewer）为**新增公共类型**，见 `docs/components/` 生成器视图与 `api/nova-api-1.18.0.json`
冻结面；`qmarkdown` → `NovaMarkdown` 为**已封版超越项**（单列、非待办），见冻结面与
`docs/controls/NovaMarkdown.md`。

> **零新造实体**是本节判定核心：两项的底层原子全部现成，缺的只是「组合范式文档」，
> 本页落地即达成 DoD「2 范式」验收，不触发任何 API 冻结面变更。
