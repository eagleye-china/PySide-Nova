# T49 · 8 个 `NEW_COMPONENT` 批立项构想稿（CARF → C）

> 阶段：**C（Conceive · 构想）**。本文件是 T49 的构想方案，**不是执行记录**。CSA 明示「**立项，全部 8 个都进 A 批，先出构想稿**」——立项与范围已定，CARF 从 C 起步；本稿先把逐组件映射、零空壳引用点、冻结面代价、级联清册、红线冲突、施工顺序与拍板点摊开，经 CSA 确认后进入 A（实现）。
>
> 法源链位置：`docs/TRANSCEND_QUASAR.md`（章程，方向法源）→ `parity/t47_inject_plan.json::deferred`（19 项 DEFERRED 权威清单）→ `parity/t46_belonging.json::rows`（34 条 additive 归属判定）→ `upstream/cache/api-2.35.5/*.json`（8 个上游成员签名）→ **本稿（T49 构想）**。
>
> 零改动声明（C 阶段）：本轮零 QML / 零 `api/` / 零版本号 / 零重签 / 零发布 / 零 `parity` 法源改动；冻结面 **`1.13.0` / 147 类型 / `b50ae6613f707cbb`** 保持现行；四仓 HEAD 未动。

---

## 0. 令与定位

| 项 | 内容 |
|---|---|
| CSA 指令 | 「立项，全部 8 个都进 A 批，先出构想稿」 |
| 拆解 | ① 立项 **T49**（编号不复用，T48 已由 nova-book 第五部书占用）；② 范围 = `deferred[9..16]` 共 **8 个 `NEW_COMPONENT`**（对应上一轮清单编号 10–17）；③ **不内部拆批**，8 个同属 A 批；④ 当前处 **C（Conceive）**，唯一交付 = 本构想稿 |
| 上一轮编号对照 | 上一轮给出的 19 项清单中**人工序号 10–17**（= `deferred` 数组 0-based 下标 **9–16**，机读复核）恰为 `QKnob / QLinearProgress / QPageScroller / QPageSticky / QRating / QRouteTab / QSlideTransition / QSplitter`；本稿逐项复验一致（见 §1.1） |
| 授权边界 | 立项 = 允许进入实现流程，**不等于**本轮执行。新建 8 个类型会动冻结面 **147 → 155**、升 minor 重签，属不可逆动作，须 C→A→R→F 逐阶段确认 |
| 本轮目标 | 产出可复现、可施工的构想方案：成员映射表、零空壳引用点、a11y 定级、冻结面代价、级联清册、红线冲突、施工顺序、验收与回退 |
| 本轮不做 | 不建任何 QML 文件、不动 `qmldir`、不改 `check_a11y` 契约表、不生成 `api/nova-api-1.14.0.json`、不升版本号、不发布 |

---

## 1. 范围界定（现盘机读，非估算）

### 1.1 权威法源复验

`parity/t47_inject_plan.json::deferred` 共 19 项，其中 `proposal_kind = NEW_COMPONENT` 为 **13** 项。本批取其中 **8** 项：

| # | 上游类型 | 层级 / 族 | 上游规模（2.35.5） | T46 判定 |
|---|---|---|---|---|
| 1 | `QKnob` | L2 表单输入 | props 21 / slots 1 / events 3 | `NEW_COMPONENT` |
| 2 | `QLinearProgress` | L2 反馈进度 | props 13 / slots 1 | `NEW_COMPONENT` |
| 3 | `QPageScroller` | L1 布局骨架 | props 6 / slots 1 | `NEW_COMPONENT` |
| 4 | `QPageSticky` | L1 布局骨架 | props 3 / slots 1 | `NEW_COMPONENT` |
| 5 | `QRating` | L2 表单输入 | props 15 / slots 1 / events 1 | `NEW_COMPONENT` |
| 6 | `QRouteTab` | L2 导航 | props 17 / slots 1 / events 1 | `NEW_COMPONENT` |
| 7 | `QSlideTransition` | L2 容器列表 | props 2 / slots 1 / events 2 | `NEW_COMPONENT` |
| 8 | `QSplitter` | L1 布局骨架 | props 13 / slots 4 / events 1 | `NEW_COMPONENT` |
| | **合计** | | **props 90 / slots 11 / events 8** | |

### 1.2 本批不纳入的 11 项（如实登记，零悬空）

同一 19 项里另有 11 项**不在本批**，理由逐条登记：

| 上游 | 判定 | 不纳入理由 |
|---|---|---|
| `QFile` | NEW_COMPONENT | 11-30 14:16 CSA 明示「继续延迟」（需引 `QtQuick.Dialogs`；坑位 70 `QVariantList`；坑位 49 交互难机检）；另 14:xx 已做隔离静态验收并归零残影 |
| `QCircularProgress` | NEW_COMPONENT | 与 `QKnob` 共享弧绘制内核，建议紧随 NovaKnob 之后单独立项（避免同批两次设计同一内核） |
| `QFormChildMixin` | NEW_COMPONENT | 形态为 Vue mixin（仅 methods），非组件；须先定「QML 侧 mixin 等价物」范式 |
| `QUploader` | NEW_COMPONENT | props 29 / unexp 50，依赖 `QFile` 先落地；单独立项 |
| `QUploaderAddTrigger` | NEW_COMPONENT | 上游 `unexpanded = 0`（空 API 触发器），无 API 面可承接 |
| `AddressbarColor` / `AppNetwork` / `AppWakeLock` / `Cookies` | NEW_SERVICE | 4 项属 **Services 层**，与本批 Controls 层不同波次 |
| `DropZone` / `Mutation` | NEW_BEHAVIOR | 2 项属 **Behaviors 层**（L3 指令），与本批不同波次 |

> 边界声明：本批 8 项是「Controls 层、有实 API 面、零新增 import 依赖」的集合，**不是**把 13 个 `NEW_COMPONENT` 一次做完。剩余 5 个 `NEW_COMPONENT` + 4 `NEW_SERVICE` + 2 `NEW_BEHAVIOR` 仍挂 `deferred`，须各自独立立项。

### 1.3 层级归属：全部进 `Nova.Controls`（现盘 93 → 101）

| 判据 | 现盘事实 |
|---|---|
| `LayoutShell` 是什么 | 21 个**组合根**（`NovaDesktop` / `NovaChat` / `NovaAgent` / `NovaIncubator` …），是完整应用壳，不是布局原语（`qmldir` 注释逐字：「组合组件专属模块：20 项组合根容器」） |
| 布局原语在哪 | `NovaRow` / `NovaSpace` / `NovaLayout` / `NovaPage` / `NovaScrollArea` / `NovaSeparator` **全在 `Nova.Controls`**（冻结面 `file` 字段实证） |
| 结论 | 8 个新类型全部落 `Nova.Controls`，**不新建 qmldir、不动 LayoutShell 21 项、不改模块 URI** |

> 语义归属与物理归属分离（沿用铁律「概念域 ≠ 物理目录 ≠ 模块 URI」）：`QSplitter` / `QPageScroller` / `QPageSticky` 在文档层仍登记为「L1 布局骨架」，物理上落 Controls。

---

## 2. 逐组件构想（核心：90 props 的零空壳映射）

> **阅读顺序说明**：本节按**实现复杂度递进**排列（§2.1 容器 → §2.8 交互），与 §1.1 的编号序（10–17）不同。对应关系：§2.1 = #17 `QSplitter`、§2.2 = #11 `QLinearProgress`、§2.3 = #12 `QPageScroller`、§2.4 = #13 `QPageSticky`、§2.5 = #14 `QRating`、§2.6 = #15 `QRouteTab`、§2.7 = #16 `QSlideTransition`、§2.8 = #10 `QKnob`。施工顺序见 §6。

### 2.0 三档标注口径（沿用 T38 已确立分类，禁自创）

每个新增公共属性必须落在以下三档之一，且**必须有真实引用点**（渲染绑定 / 行为分支 / a11y 派生 / 状态镜像）：

| 档 | 含义 | 合规要求 |
|---|---|---|
| `CAPABILITY` | 真实可配置可观测 | 必须被绘制、几何、行为分支或信号真实读取 |
| `DOC_NOTE` | Quasar 文档说明性用法，无对应行为 | 状态位 + 显式注释 + 纳入类型状态镜像 |
| `PLATFORM` | 平台/框架适配位，Qt Quick 无原生对等 | 同上；文档须写明「如实标注、不虚报复刻」 |

**收口红线**：本批 `PLATFORM` 仅允许出现在 CSS class / Vue Router / HTML 属性这类**确实无 QML 对等物**的成员上（合计 8 项，见 §2.6），其余 82 项必须 `CAPABILITY`。任何「声明了但没人读」的属性都视为空壳，A 阶段门禁直接 FAIL。

---

### 2.1 `QSplitter` → **`NovaSplitter`**（13 props / 4 slots / 1 event）

**实现基础（零新增依赖）**：`QtQuick.Controls.SplitView`（PySide6 五套风格均有物理文件 + qmldir 注册，已实证）+ `NovaSeparator`（分离条视觉）+ `NovaResizeObserver`（已有）。

| 上游 prop | Nova 属性 | 档 | 真实引用点 |
|---|---|---|---|
| `model-value` | `modelValue: real` | CAPABILITY | 首面板 `SplitView.preferredWidth` 双向绑定 + `onModelValueChanged` 写回 |
| `reverse` | `reverse: bool` | CAPABILITY | 真→尺寸作用于第二面板（分支切换绑定目标） |
| `unit` | `unit: string` | CAPABILITY | `"px"`（默认）/ `"percent"`（相对父宽换算）；其余值回落 px 并 `console.warn` |
| `emit-immediately` | `emitImmediately: bool` | CAPABILITY | 拖拽中（`handle.moving`）是否立即 `updateModelValue` vs 松手才发 |
| `horizontal` | `horizontal: bool` | CAPABILITY | `SplitView.orientation` 直接切换 |
| `limits` | `limits: var` | CAPABILITY | `[min, max]` 钳制两面板 `minimumWidth/maximumWidth` |
| `disable` | `disable: bool` | CAPABILITY | `handle.enabled = false` + 拖拽区 `MouseArea.enabled` |
| `before-class` | `beforeClass: string` | **PLATFORM** | CSS class 无 QML 对等；状态镜像如实读取、不参与渲染 |
| `after-class` | `afterClass: string` | **PLATFORM** | 同上 |
| `separator-class` | `separatorClass: string` | **PLATFORM** | 同上 |
| `separator-style` | `separatorStyle: var` | CAPABILITY | `{ thickness, color, hoverColor }` → 真实驱动分离条 `Rectangle` 几何与配色 |
| `separator-aria-label` | `separatorAriaLabel: string` | CAPABILITY | 写入分离条 `Accessible.name`（空则回落 `a11yLabel`） |
| `dark` | `dark: bool` | CAPABILITY | 分离条配色明暗分支（默认取 `NovaTheme.isDark`） |

**slots 4 的 QML 映射（诚实标注差异）**：

| 上游 slot | QML 形态 | 说明 |
|---|---|---|
| `default` | —— | QML `SplitView` 的默认子项即面板，无「unslotted」概念，不设 |
| `before` | `default property alias before: beforeHost.data` | 第一面板（左/上） |
| `after` | `property alias after: afterHost.data` | 第二面板（右/下） |
| `separator` | `property alias separatorContent: handleHost.data` | 分离条内自定义内容 |

**events**：`update:model-value` → `signal updateModelValue(real size)`（受控契约，坑位 22：组件不写外部 model，只 emit）；增强 `signal resized(real size)`（拖拽结束一次性）。

**a11y**：`interactive` / `role: Splitter`（Qt 确有 `Accessible.Splitter`，已实证）/ `name: a11yLabel` / `activeFocusOnTab` + 方向键调整（±8px，Shift ±32px）/ `NovaFocusRing`。

**如实标注的映射差异**：Quasar `model-value` 是「首面板尺寸」的 CSS 单位值、`unit` 可换；QML `SplitView` 原生是像素 `preferredWidth`。Nova 保留 `unit: "percent"` 支持但**换算在 Nova 内部完成**，不与 Quasar 的 CSS 计算语义等价——文档必须写明。

---

### 2.2 `QLinearProgress` → **`NovaLinearProgress`**（13 props / 1 slot）

**实现基础（零新增依赖）**：`NovaSlider` 的轨道绘制范式 + `NovaAjaxBar` 的进度语义先行经验；不直接用 `QtQuick.Controls.ProgressBar`（其模板绑定 style，与 Nova 主题令牌冲突）。

| 上游 prop | Nova 属性 | 档 | 真实引用点 |
|---|---|---|---|
| `size` | `size: real`（默认 4） | CAPABILITY | 条厚度，真实几何（`Math.max(0, …)` 钳制，沿用 NovaSeparator 的 Robustness 范式） |
| `value` | `modelValue: real`（0–1） | CAPABILITY | 填充 `Rectangle` 宽度 = `width * clamp(value)` |
| `buffer` | `buffer: real`（0–1） | CAPABILITY | 第二层缓冲条真实绘制（`trackColor` 半透明） |
| `color` | `tint: color` | CAPABILITY | 填充色（默认 `NovaTheme.primary`） |
| `track-color` | `trackColor: color` | CAPABILITY | 轨道色（默认 `NovaTheme.outline`） |
| `dark` | `dark: bool` | CAPABILITY | 轨道色明暗分支 |
| `reverse` | `reverse: bool` | CAPABILITY | 填充从右/下起算 |
| `stripe` | `stripe: bool` | CAPABILITY | 斜纹 `Canvas` 绘制（零依赖，`onPaint` 画 45° 条纹） |
| `indeterminate` | `indeterminate: bool` | CAPABILITY | 无限循环动画段（`SequentialAnimation` 驱动一个游走块） |
| `query` | `query: bool` | CAPABILITY | 往返动画（与 indeterminate 互斥，`query` 优先） |
| `rounded` | `rounded: bool` | CAPABILITY | 端头圆角 `radius = size / 2` |
| `instant-feedback` | `instantFeedback: bool` | CAPABILITY | `Behavior on width { enabled: !instantFeedback }` |
| `animation-speed` | `animationSpeed: int`（默认 300） | CAPABILITY | 上述 `Behavior` 的 `duration` |

**a11y**：`semantic` / `role: ProgressBar` / `name: a11yLabel`（空则由宿主 i18n 提供，矩阵备注写明）/ 不设键盘入口（只读语义元素）。

**互斥规则**：`indeterminate` 与 `query` 同时为真时按 `query` 渲染并在 `console.warn` 提示——文档写明，避免「两个动画打架」。

---

### 2.3 `QPageScroller` → **`NovaPageScroller`**（6 props / 1 slot）

**实现基础（零新增依赖）**：`NovaScrollObserver`（已有 `verticalPosition` / `atTop` / `atBottom` / `scrollRoot` 解析）+ 宿主 `Flickable.contentY` 动画。

| 上游 prop | Nova 属性 | 档 | 真实引用点 |
|---|---|---|---|
| `position` | `position: string`（默认 `"bottom-right"`） | CAPABILITY | 6 向枚举（`top/bottom/left/right` + 4 角）解析为锚点计算，真实定位 |
| `offset` | `offset: var`（`[x, y]`） | CAPABILITY | 叠加到锚点坐标，真实参与 `x/y` 计算 |
| `expand` | `expand: bool` | CAPABILITY | 真→按钮铺满宽度（`width: parent.width`）；假→`implicitWidth` 收缩 |
| `scroll-offset` | `scrollOffset: real`（默认 0） | CAPABILITY | 滚动阈值：`verticalPosition > scrollOffset` 才显示（`reverse` 时取反向） |
| `reverse` | `reverse: bool` | CAPABILITY | 真→滚到顶时显示（配 `target: "top"`） |
| `duration` | `duration: int`（默认 300） | CAPABILITY | 滚回顶/底的 `NumberAnimation` 时长 |

**滚动目标解析顺序（照抄 NovaScrollObserver 已有范式，不另造）**：显式 `scrollRoot` → 最近可滚动祖先（`Flickable`/`ListView`/`GridView`）→ 窗口视口。**禁止**自建定时器（沿用 `NovaIntersectionPool` 唯一驱动源）。

**a11y**：`interactive` / `role: Button` / `name: a11yLabel`（空则回落「回到顶部 / 到底部」i18n 键）/ `activeFocusOnTab` + `Return`/`Space` 触发 / `NovaFocusRing`。

---

### 2.4 `QPageSticky` → **`NovaPageSticky`**（3 props / 1 slot）

**实现基础（零新增依赖）**：`NovaPage` 的页面象限 + `absolute` 定位。本批最薄一个（3 props，无状态、无事件）。

| 上游 prop | Nova 属性 | 档 | 真实引用点 |
|---|---|---|---|
| `position` | `position: string`（默认 `"bottom-right"`） | CAPABILITY | 6 向枚举 → `anchors` 计算 |
| `offset` | `offset: var`（`[x, y]`） | CAPABILITY | 叠加到锚点 `margins` / 坐标 |
| `expand` | `expand: bool` | CAPABILITY | 真→横向铺满；假→内容收缩 |

**a11y**：`decorative`（纯定位容器，禁挂 `Accessible.*`，源码须带 `a11y: decorative` 标记）。语义由内部内容自担。

---

### 2.5 `QRating` → **`NovaRating`**（15 props / 1 slot / 1 event）

**实现基础（零新增依赖）**：`NovaIcon`（已有图标解析 + 单色化 + 尺寸）作为星形渲染单元；`NovaSlider` 的量化取值范式复用（半星 = `step 0.5`）。

| 上游 prop | Nova 属性 | 档 | 真实引用点 |
|---|---|---|---|
| `name` | `name: string` | CAPABILITY | 表单标识：写入 `objectName` 派生 + a11y 定位钩子 |
| `size` | `size: real`（默认 24） | CAPABILITY | 每个 `NovaIcon.size` |
| `model-value` | `modelValue: real` | CAPABILITY | 选中数（支持 `step: 0.5` 半星），点击/键盘写回 |
| `max` | `max: int`（默认 5） | CAPABILITY | `Repeater.model = max`，决定图标个数 |
| `icon` | `icon: string` | CAPABILITY | 未选中 `NovaIcon.icon` |
| `icon-selected` | `iconSelected: string` | CAPABILITY | 选中态图标名 |
| `icon-half` | `iconHalf: string` | CAPABILITY | 半星态图标名 |
| `icon-aria-label` | `iconAriaLabels: var` | CAPABILITY | 每颗星 `Accessible.name` 数组（`String` 时全量套用） |
| `color` | `tint: color` | CAPABILITY | 未选中色 |
| `color-selected` | `selectedColor: color` | CAPABILITY | 选中色（默认 `NovaTheme.primary`） |
| `color-half` | `halfColor: color` | CAPABILITY | 半星色 |
| `no-dimming` | `noDimming: bool` | CAPABILITY | 未选中星不降透明度（`opacity` 分支） |
| `no-reset` | `noReset: bool` | CAPABILITY | 再点当前值不清零（`_setValue` 分支） |
| `readonly` | `readonly: bool` | CAPABILITY | 禁点击/键盘改值（只读展示） |
| `disable` | `disable: bool` | CAPABILITY | `enabled: false` + 视觉降透明度 |

**event**：`update:model-value` → `signal valueChanged(real value)`（受控契约）。
**slot**：`tip-[name]`（逐星提示）→ `property var tips`（键为星序号，值弹出 `NovaTooltip`）。

**a11y**：`interactive` / `role: Slider` / `name: a11yLabel`；`Accessible.readOnly: readonly`；键盘 `←/→` ±0.5、`Home/End` 至 0/max；`NovaFocusRing`。

> **如实标注**：Qt `Accessible.Role` **无 `Rating`**（已实证 78 个角色名）。选 `Slider` 而非 `Grouping`，因评分本质是「单值连续可调」，`Slider` 的屏读语义（当前值/范围/只读）最贴近；此选择须在 `docs/A11Y_MATRIX.md` 备注列写明理由。

---

### 2.6 `QRouteTab` → **`NovaRouteTab`**（17 props / 1 slot / 1 event）

**实现基础（零新增依赖）**：`NovaTab`（已有 `name/label/icon/alert/alertIcon/noCaps/disable` + `tabsRef` 受控契约）+ `NovaRipple`（已有）。

| 上游 prop | Nova 属性 | 档 | 真实引用点 |
|---|---|---|---|
| `to` | `route: string` | CAPABILITY | 路由目标；参与 `isActive` 判定 |
| `exact` | `exact: bool` | CAPABILITY | `isActive` 匹配模式：真→全等、假→前缀 |
| `replace` | `replace: bool` | **PLATFORM** | QML 无 history 栈；状态位 + 镜像 |
| `active-class` | `activeClass: string` | **PLATFORM** | CSS class 无对等 |
| `exact-active-class` | `exactActiveClass: string` | **PLATFORM** | 同上 |
| `href` | `href: string` | CAPABILITY | 真外链：`Qt.openUrlExternally(href)` |
| `target` | `target: string` | **PLATFORM** | HTML `target` 窗口概念，QML 无 |
| `disable` | `disable: bool` | CAPABILITY | 继承 NovaTab 语义 |
| `icon` | `icon: string` | CAPABILITY | `NovaIcon` |
| `label` | `label: string` | CAPABILITY | 文本 |
| `alert` | `alert: var` | CAPABILITY | `true`→红点 / 字符串→徽标（NovaTab 已有） |
| `alert-icon` | `alertIcon: string` | CAPABILITY | 浮动图标 |
| `name` | `name: string` | CAPABILITY | 面板寻址名 |
| `no-caps` | `noCaps: bool` | CAPABILITY | 文本不做全大写变换 |
| `content-class` | `contentClass: string` | **PLATFORM** | CSS class 无对等 |
| `ripple` | `ripple: bool` | CAPABILITY | `NovaRipple` 开关 |
| `tabindex` | `tabIndex: int` | CAPABILITY | 焦点顺序（`activeFocusOnTab` + 顺序参与 `KeyNavigation`） |

**event**：`click` → `signal clicked()`（同 NovaTab）。
**slot**：`default` → `default property alias content`（同 NovaTab）。

**a11y**：`interactive` / `role: PageTab` / `name: a11yLabel → label` / `Keys.onReturn/Enter/Space` 触发（同 NovaTab 范式）。

> **如实标注（本批最大降级面）**：`to/exact` 是 Vue Router 语义，QML 无 router。Nova 的做法是**保留为纯匹配字段**——`readonly property bool isActive: route !== "" ? (exact ? route === activeRoute : activeRoute.startsWith(route)) : false`，`activeRoute` 由宿主注入。文档必须写明「**这不是路由器，是标签的激活匹配**」，禁止任何「已支持路由」的表述。

---

### 2.7 `QSlideTransition` → **`NovaSlideTransition`**（2 props / 1 slot / 2 events）

**实现基础（零新增依赖）**：`NovaTransition`（已有 191 行，含 `slide-*` 预设、`enter-from`/`leave-to` 不对称动画、`reducedMotion` 归零）。本件是**极薄预设壳**——不重写动画内核。

| 上游 prop | Nova 属性 | 档 | 真实引用点 |
|---|---|---|---|
| `appear` | `appear: bool` | CAPABILITY | 真→`Component.onCompleted` 即播进场（等价 NovaTransition `animateOnStart`）；假→首帧直落终态 |
| `duration` | `duration: int`（默认 `NovaMotion.transitionDuration`） | CAPABILITY | 透传 NovaTransition `duration` |

**事件**：`show` / `hide` → 直接复用 NovaTransition 已有 `entered()` / `exited()`（**零新增信号**，两事件如实映射到既有信号）。
**固定预设**：`readonly property string name: "slide-right"`（不可改，保持单一职责；需要其它方向请直接用 NovaTransition）。

> **如实标注**：Quasar 的 `QSlideTransition` 是「横向滑动」专用组件；NovaTransition 已覆盖该能力域。本件价值在于**给 Quasar 用户一个同名可直接替换的入口**，而非新增动画能力。若 CSA 认为「薄壳不值得占一个冻结面类型」，可降级为「文档指向 NovaTransition」——这是 §5 的决策点之一。

---

### 2.8 `QKnob` → **`NovaKnob`**（21 props / 1 slot / 3 events）

**实现基础（零新增依赖）**：`NovaSlider` 的**数值管道整体复用**——`_quantize` / `posToValue` / `setValue` / `stepBy` / `innerMin`·`innerMax` 钳制逻辑已存在（316 行），NovaKnob 只把线性映射换成角度映射（`atan2`）。弧绘制用 `Canvas`。

| 上游 prop | Nova 属性 | 档 | 真实引用点 |
|---|---|---|---|
| `name` | `name: string` | CAPABILITY | 表单标识 |
| `size` | `size: real`（默认 200） | CAPABILITY | 直径，驱动 Canvas 尺寸 |
| `model-value` | `modelValue: real` | CAPABILITY | 值（复用 NovaSlider 量化管道） |
| `min` / `max` | `min` / `max: real` | CAPABILITY | 值域 |
| `inner-min` / `inner-max` | `innerMin` / `innerMax: real` | CAPABILITY | 内圈可调区间（NovaSlider 已有同义） |
| `step` | `step: real` | CAPABILITY | 量化步长 |
| `reverse` | `reverse: bool` | CAPABILITY | 反向（角度取反） |
| `color` | `tint: color` | CAPABILITY | 进度弧色 |
| `tabindex` | `tabIndex: int` | CAPABILITY | 焦点顺序 |
| `disable` | `disable: bool` | CAPABILITY | 禁交互 |
| `readonly` | `readonly: bool` | CAPABILITY | 只读展示 |
| `instant-feedback` | `instantFeedback: bool` | CAPABILITY | 无补间动画 |
| `center-color` | `centerColor: color` | CAPABILITY | 中心圆填充 |
| `track-color` | `trackColor: color` | CAPABILITY | 底轨道弧色 |
| `font-size` | `fontSize: real` | CAPABILITY | 中心值文本字号 |
| `rounded` | `rounded: bool` | CAPABILITY | 弧端圆头（`lineCap = "round"`） |
| `thickness` | `thickness: real`（0–1） | CAPABILITY | 弧厚比例（`lineWidth = diameter * thickness`） |
| `angle` | `angle: real` | CAPABILITY | 起始角偏移（度） |
| `show-value` | `showValue: bool` | CAPABILITY | 中心文本显隐 |
| **21 项** | | | **全 CAPABILITY，零 PLATFORM** |

**events 3**：`update:model-value` → `valueChanged(real)`；`change` → `changed()`（松手/键盘释放提交）；`drag-value` → `dragging(real value)`（拖拽过程中的实时值）。
**slot**：`default` → 中心区自定义内容（`default property alias centerContent`）；`showValue` 为真且无自定义内容时显示默认值文本。

**a11y**：`interactive` / `role: Dial`（Qt 确有 `Accessible.Dial`，已实证）/ `name: a11yLabel` / `Accessible.readOnly: readonly` / 键盘 `↑/→` +step、`↓/←` -step、`Home/End` 至 min/max / `NovaFocusRing`。

> **如实标注（坑位 49 重点）**：拖拽角度计算依赖 `atan2` + 实时鼠标坐标，**离屏无法机检**。验收口径只能是「静态 3/3 + 数值管道单测（直接调 `setValue`/`stepBy`，不模拟鼠标）+ 子集 pytest」；不得宣称「拖拽交互已全绿」。

---

### 2.9 映射汇总（现盘推演，A 阶段以生成器实测为准）

| 组件 | 上游 props | 映射后 public props | 其中 PLATFORM | 新增 a11yLabel | 状态镜像 | 合计新增 props（估） |
|---|---|---|---|---|---|---|
| NovaSplitter | 13 | 13 | 3 | 1 | 1 | 15 |
| NovaLinearProgress | 13 | 13 | 0 | 1 | 1 | 15 |
| NovaPageScroller | 6 | 6 | 0 | 1 | 1 | 8 |
| NovaPageSticky | 3 | 3 | 0 | 0 | 1 | 4 |
| NovaRating | 15 | 15 | 0 | 1 | 1 | 17 |
| NovaRouteTab | 17 | 17 | 5 | 1 | 1 | 19 |
| NovaSlideTransition | 2 | 2 | 0 | 0 | 1 | 3 |
| NovaKnob | 21 | 21 | 0 | 1 | 1 | 23 |
| **合计** | **90** | **90** | **8** | **6** | **8** | **≈104** |

**冻结面推演（估算，**禁当结论**）**：

- 类型 **147 → 155**（`Nova.Controls` **93 → 101**）
- props **2063 → 约 2167**（+104，以 `gen_api_freeze` 实测为准）
- a11y：`interactive` **33 → 38**（+Splitter/PageScroller/Rating/RouteTab/Knob）、`semantic` **29 → 30**（+LinearProgress）、`decorative` **85 → 87**（+PageSticky/SlideTransition）；38+30+87 = 155 ✓
- 版本 **1.13.0 → 1.14.0**（add minor）；指纹 `b50ae6613f707cbb` → 新（A 阶段重签生成）

---

## 3. 冻结面代价与级联清册（现盘核验）

### 3.1 新增一个类型必须过的 9 道关（逐关现盘实证）

| # | 关卡 | 现盘状态 | 本批增量 |
|---|---|---|---|
| 1 | QML 源文件 + 零空壳 | `src/pyside_nova/qml/Nova/Controls/` 93 个 | +8 个 `.qml` |
| 2 | `qmldir` 登记 | Controls 93 行 | +8 行（**只动 Controls，其余 4 个 qmldir 零改动**） |
| 3 | `check_a11y.py::CONTROLS` 契约表 | 逐类型三元组（分类/角色/名称来源） | +8 条；`--matrix` 重生成 `docs/A11Y_MATRIX.md` |
| 4 | `gen_component_list.py` | → `docs/COMPONENT_LIST.md` | 重跑（+8 行） |
| 5 | `gen_apidocs.py` | → `docs/ai/api/<Module>.<Type>.json` + `index.json` + `nova-data.js` | 重跑（+8 份 JSON） |
| 6 | `gen_api_freeze.py` | `api/nova-api-1.13.0.json`（147 类型 / `b50ae6613f707cbb`） | 出 `api/nova-api-1.14.0.json` + `docs/API_FREEZE.md` 重签 |
| 7 | `check_qmllint.py` | 预算 **571 warning / 594**（只降不升） | 8 个新文件须 0 error；warning 类别零新增 |
| 8 | `check_api_freeze.py` / `check_version_imprint.py` / `check_coverage_ratchet.py` | exact 锚向 | 重签后确定性 FAIL → 按 `calibration_rule` 登记后校准 |
| 9 | 静态 3/3 + 子集 pytest | 坑位 49 | 新增组件各配单测；**禁以全库 pytest 作为验收** |

### 3.2 必须重跑的生成器（8 个，全部现盘存在）

`gen_component_list` / `gen_apidocs` / `gen_api_freeze` / `gen_parity_matrix` / `gen_parity_breadth` / `gen_d1_adjudication` / `gen_behavior_matrix` / `gen_governance_baseline`
（`gen_usage_matrix` / `gen_usage_gaps` 是否重跑取决于是否把 8 个新类型纳入 Usage 域——建议**纳入**，否则 147→155 后 usage 覆盖率分母失真，见 §5 决策点 6。）

### 3.3 手写版本链（7 处现盘存在，同 T47 校准口径）

`src/pyside_nova/__about__.py`（版本唯一源）/ `CHANGELOG.md` / `README.md` / `README_zh.md` / `docs/assets/brand/pyside-nova-logo-sealed.svg`（刻版本，升版必同步）/ `docs/assets/js/nova-data.js` / `docs/API_FREEZE.md`。

> 沿用 T47-A 已登记的账实校准：`pyside-nova-logo.svg` 现盘**不存在**，以现盘四件徽标为准，A 阶段不得凭空新建同名文件凑数。

### 3.4 6 份 exact 签名锚 + frozen 锚

`governance_rules.json::frozen_anchors` = `1.13.0` / `147` / `b50ae6613f707cbb`；`signature_anchors` 6 份（`usage_matrix` / `matrix` / `behavior_matrix` / `d1_adjudication` / `usage_gaps` / `breadth`）全为 exact 向。升版后必然 FAIL，须按 `ratchet_policy.calibration_rule` 登记 calibration 注记 + 归档新基线，旧基线 exact 不回改。

---

## 4. 核心红线冲突（C 阶段必须摊开）

### 冲突一 · 章程 §7 与「新建类型」正面冲突【最高优先级】

`docs/TRANSCEND_QUASAR.md §7` 明定「本立项不动任何 QML / `api/` / 版本号 / 发布」。T47 已在其后追加「T47 重签授权」现行映射注记（史料不回改）。T49 同样须**追加**「T49 新建 8 类型授权」注记，不得回改 §7 原文。此项是进入 A 阶段的**前置条件**。

### 冲突二 · 「add minor」的正当性边界

T47 是「既有 147 类型加成员」（additive）；T49 是**新增类型**（147 → 155）。两者都是 add minor 的正当范围（`semver`：向后兼容的功能新增 → minor），但章程与 `SPEC_FREEZE.md` 是否允许「批量新增 8 个类型」而无逐项设计文档？本稿即为该文档。须 CSA 确认「一次 minor 8 个类型」可接受，而非要求每个类型单独升 minor（那会变成 8 次重签）。

### 冲突三 · 坑位 49 的验收限制（本批受影响最大）

`QKnob`（拖拽角度）、`QRating`（点击/半星拖拽）、`QSplitter`（手柄拖拽）、`NovaPageScroller`（滚动行为）四件都是**交互密集**组件。全库 pytest / `test_a11y.py` 单跑 SIGSEGV（Qt 6.12）的坑位 49 未解，验收只能是：
- 静态 3/3（语法 + qmllint + api 冻结）
- 数值/几何管道单测（直接调函数，不模拟鼠标）
- 子集 pytest（T41/T45/T46/T47 同口径）
- 离屏实例化 + `grabWindow()` 单帧渲染断言（`QT_QPA_FONTDIR` 必须设）

**禁止**用「全库 pytest 绿」作为验收条件，也禁止在报告里写「交互已全面验证」。

### 冲突四 · 零空壳与 8 项 `PLATFORM` 的张力

90 props 里有 8 项是 CSS class / Vue Router / HTML target，QML 无对等物。若直接不收，则与上游签名差 8 项（对标率下降）；若收而不用，就是空壳。本稿解法：**收 + `PLATFORM` 标注 + 状态镜像真实读取**（沿用 T38 已确立的三档分类与 T47 的 `t47CapsXxx` 镜像范式）。须 CSA 确认该口径延续。

### 冲突五 · `NovaRouteTab` 的路由语义不能假装

`to/exact/replace` 是 Vue Router 专属。Nova 保留 `route/exact` 作**匹配字段**（真实参与 `isActive`），`replace` 落 `PLATFORM`。文档必须写明「不是路由器」。若 CSA 希望**完全不收**路由三项，则 NovaRouteTab 退化为「带外链的 NovaTab」，价值缩水——这是 §5 决策点 3。

### 冲突六 · `NovaSlideTransition` 是否值得占一个类型

`NovaTransition` 已覆盖 `slide-*` 预设。`NovaSlideTransition` 只有 2 props，是纯薄壳。占冻结面一个类型换「Quasar 同名可直接替换」——须 CSA 判断是否值得（§5 决策点 4）。若不做，本批变为 7 个、冻结面 147 → 154。

---

## 5. 需要 CSA 拍板的事项

| # | 决策点 | 选项 | 小诺建议 |
|---|---|---|---|
| 1 | 版本目标 | `1.14.0`（add minor） | **`1.14.0`**，`api/nova-api-1.14.0.json` 现盘不存在、未占用 |
| 2 | 层级归属 | A. 全进 `Nova.Controls`（93→101） / B. 三个 L1 骨架进 LayoutShell | **A**：LayoutShell 是 21 个组合根，布局原语（Row/Page/ScrollArea）全在 Controls，混层会破坏分类一致性 |
| 3 | `NovaRouteTab` 路由三项 | A. `route/exact` 保留为匹配字段 + `replace` 落 PLATFORM / B. 三项全 PLATFORM / C. 完全不收（退化为带外链 NovaTab） | **A**：`isActive` 真实消费 `route/exact`，是能力不是占位；`replace` 无 history 栈只能 PLATFORM |
| 4 | `NovaSlideTransition` 是否做 | A. 做（+1 类型，薄壳）/ B. 不做（文档指向 NovaTransition，本批 7 个） | **A**：CSA 已定「8 个全进 A 批」；且同名可替换对迁移用户有实际价值。若改 B 则冻结面 147→154 |
| 5 | `NovaRating` 的 a11y role | A. `Slider` / B. `Grouping` / C. `RadioButton` | **A**：Qt 无 `Rating` 角色；评分是单值连续可调，`Slider` 屏读语义最贴近（须在矩阵备注写明理由） |
| 6 | 8 个新类型是否纳入 Usage 域 | A. 纳入（重跑 `gen_usage_matrix`/`gen_usage_gaps`） / B. 不纳入（usage 分母保持 147） | **A**：否则 155 类型 vs 147 usage 分母，覆盖率指标失真；纳入后 T31 五态需重算（工作量最大变量） |
| 7 | 8 项 `PLATFORM` 口径 | A. 收 + 标注 + 状态镜像（沿用 T38 三档） / B. 不收（签名差 8 项） | **A**，与 T38/T47 口径一致，不新造分类 |
| 8 | 是否顺带处理其它 11 项 `deferred` | A. 不搭车 / B. 顺带做 `QCircularProgress`（与 Knob 共内核） | **A**：本批已 8 个、冻结面已 147→155；搭车会让重签面失控。`QCircularProgress` 紧随单独立项 |

---

## 6. 建议施工图（A / R / F 草案，待 CSA 逐阶段放行）

> CSA 已定「8 个全进 A 批」——不拆批，但**内部仍须有施工顺序**（依赖与风险排序），否则 8 个同时开工无法定位回归。

### A 阶段（Achieve · 实现）

**A-0 前置（不可跳）**
1. 章程 §7 追加「T49 新建 8 类型授权」现行映射注记（史料不回改）；
2. `.workbuddy/archive/T49-qml-pre-new/` 建备份点（Controls 93 个 QML + 5 个 qmldir + `api/nova-api-1.13.0.json`）；
3. 确认 `1.14.0` 未被占用；登记 calibration 计划。

**A-1 四组顺序施工（组内可并行，组间串行）**

| 组 | 组件 | 依赖（全部已存在，零新增 import） | 理由 |
|---|---|---|---|
| Ⅰ 薄件 | `NovaSlideTransition` → `NovaPageSticky` → `NovaLinearProgress` | NovaTransition / NovaPage / NovaSlider 范式 | 2–13 props、无状态机，先跑通「新增类型全链路」（qmldir → a11y → apidocs → freeze）建立样板 |
| Ⅱ 定位 | `NovaPageScroller` | NovaScrollObserver + NovaIntersectionPool | 依赖滚动宿主解析，比 Ⅰ 多一层交互 |
| Ⅲ 容器 | `NovaSplitter` | SplitView（Qt 原生）+ NovaSeparator + NovaResizeObserver | 4 slots 的 QML 映射是本批唯一「非 1:1」结构，须单独打磨 |
| Ⅳ 交互 | `NovaRating` → `NovaRouteTab` → `NovaKnob` | NovaIcon / NovaTab / NovaSlider 数值管道 | 交互与 a11y 键盘路径最重；`NovaKnob` 最后（Canvas 弧 + 角度映射风险最高） |

**A-2 每组件必须交付的八件**
1. `.qml` 源（零空壳：每个 public prop 有真实引用点）；
2. `qmldir` 1 行登记；
3. `check_a11y.py::CONTROLS` 1 条契约；
4. 单测（数值/几何管道，不模拟鼠标）；
5. 三态图（normal/hover/disabled，离屏 `grabWindow()`）；
6. 映射表（上游 prop → Nova 属性 → 档位），逐项零悬空；
7. 文档段落（`docs/ai/pages/` 由生成器产出，手写段只补「映射差异 + 降级说明」）；
8. 如实标注的降级清单（本批 8 项 PLATFORM + NovaRouteTab 路由声明）。

**A-3 一次性重签**
8 个全部落地后**只重签一次**：`gen_component_list` → `gen_apidocs` → `gen_api_freeze`（出 `1.14.0`）→ `check_a11y --matrix` → 8 个 `gen_*` 重跑 → `gen_governance_baseline` 归档新基线。**中途不升版**，避免多次重签与基线漂移（T47 教训）。

### R 阶段（Refine · 打磨）
- qmllint 0 error，warning 类别零新增（571/594 预算只降不升）；
- 新增 ruff 全净（存量 15 条挂账不修）；
- 8 个组件的 reduced-motion 分支验证（`NovaMotion.reducedMotion`）；
- 三态图 + 明暗双主题截图；
- `mkdocs strict` EXIT=0。

### F 阶段（Freeze · 封版）
- 静态 3/3 + 子集 pytest + 8 个生成器 `--check` 全 0；
- 十门禁全绿（新冻结面口径）；
- 六处账本落账 + 投影指纹重生成；
- 四仓 HEAD 与发布边界归 CSA（**重签 ≠ 发布**）。

---

## 7. 验收口径与回退方案

**验收口径（本批）**

| 项 | 标准 | 禁止 |
|---|---|---|
| 静态 | 3/3（语法 + qmllint 0 error + api 冻结零漂移） | —— |
| 冻结面 | `1.14.0` / 155 / 新指纹，`check_api_freeze` 相对新基线零漂移 | 与 `1.13.0` 旧基线直接比对 |
| 零空壳 | 90 上游映射 props 全部有真实引用点；8 项 PLATFORM 全部进状态镜像 | 「声明了但没人读」 |
| a11y | 8 条契约齐备；`interactive` 5 件有 role+name+键盘+焦点环 | 用「不报错」代替「有键盘路径」 |
| 交互 | 数值/几何管道单测 + 离屏单帧渲染 | **全库 pytest 绿灯**（坑位 49） |
| 文档 | 8 份 `docs/ai/api/*.json` + `COMPONENT_LIST.md` + `A11Y_MATRIX.md` 同步 | 手改生成物 |

**回退方案**
- A-0 建 `T49-qml-pre-new/` 全量备份（Controls 93 QML + 5 qmldir + `nova-api-1.13.0.json`）；
- `api/nova-api-1.13.0.json` 与 `b50ae6613f707cbb` 保留为史料，不删除；
- 6 份旧签名锚与旧归档基线 exact 不回改；
- 任一组验收 FAIL → 回退到该组起点（删该组 8 个 QML 中的该组文件 + qmldir 行 + a11y 条 + 还原备份），**不半途升版**；
- 若 8 个全部落地后重签 FAIL 且短期不可修 → 整批回退，冻结面回 `1.13.0`，本批转 `deferred` 重新设计。

---

## 8. C 阶段结论

1. **授权已登记**：CSA 立项 T49，范围 = 8 个 `NEW_COMPONENT`（`deferred` 下标 10–17），全部进 A 批，不内部拆批。
2. **范围已界定**：8 项上游共 **90 props / 11 slots / 8 events**；映射后 public props 约 **104**（含 6 个 `a11yLabel` + 8 个状态镜像），其中 **8 项 PLATFORM**（CSS class 3 + Vue Router 3 + HTML target 1 + `replace` 1）。
3. **零新依赖已验证**：8 个全部可由**既有实现**承接（`SplitView` / `NovaTransition` / `NovaScrollObserver` / `NovaTab` / `NovaSlider` 数值管道 / `NovaIcon` / `NovaSeparator` / `NovaResizeObserver` / `NovaPage`），无一个需要新增 `import` 模块。
4. **冻结面代价已量化**：147 → 155（Controls 93 → 101）、版本 `1.13.0 → 1.14.0`、9 道关 + 8 个生成器 + 7 处版本链 + 6 份 exact 锚。
5. **六类红线冲突已摊开**：章程 §7、批量 minor 正当性、坑位 49 验收限制、零空壳与 PLATFORM 张力、路由语义不可假装、`NovaSlideTransition` 薄壳价值——均有处置路径。
6. **施工顺序已备**：A-0 前置 → Ⅰ/Ⅱ/Ⅲ/Ⅳ 四组串行（组内并行）→ 一次性重签 → R → F，每阶段须 CSA 确认。
7. **本批关键诚实边界（须在封版时保留）**：
   - `NovaSplitter` 的 `modelValue` 是像素语义，与 Quasar CSS 单位不等价；
   - `NovaRouteTab` **不是路由器**，`route/exact` 只是标签激活匹配；
   - `NovaRating` 用 `Slider` 角色（Qt 无 `Rating`）；
   - `NovaKnob` / `NovaRating` / `NovaSplitter` / `NovaPageScroller` 的拖拽交互**离屏不可机检**；
   - `NovaSlideTransition` 是 NovaTransition 的薄壳，不新增动画能力。
8. **冻结面零漂移（本轮）**：`1.13.0` / 147 / `b50ae6613f707cbb` 保持现行；零 QML / 零 `api/` / 零版本号 / 零 `parity` 改动；四仓 HEAD 未动。

**待 CSA 明示**：是否按第 5 节建议（尤其决策点 3 路由口径、4 薄壳取舍、6 Usage 纳入）进入 A 阶段。C 阶段到此为止，不越界进入实现。
