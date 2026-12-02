# PySide-Nova 对标 Quasar 官方应用扩展（9 项）· 企业级旗舰版封版方案

> **版本**：v1.1.0　**状态**：封版评审稿（清单口径修订版，替代 v1.0.0）  
> **对标对象**：Quasar **官方应用扩展（Official App Extensions，`@quasar/*`）** 待补齐 **9 项**  
> **本地基线**：`project_structure.txt` 中 `src/pyside_nova/qml/Nova/` 五域实体（Controls / Behaviors / Services / Composite・LayoutShell / Design）  
> **一句话**：9 项待补齐 + 1 项已封版超越——`qmarkdown` 因 NovaMarkdown 已 API 冻结、文档测试齐备且反向超越上游，从待办清单移出；本版只对真正需要投入的 9 项负责。

---

## 0. 文档信息

| 项    | 内容                                                                                                                     |
| :--- | :--------------------------------------------------------------------------------------------------------------------- |
| 版本沿革 | v1.0.0（10 项全量对标）→ **v1.1.0（9 项待补齐 + 1 项单列超越）**                                                                         |
| 修订依据 | 用户提供 `src/pyside_nova/qml/Nova/Controls/NovaMarkdown.qml` 完整源码，证明该项已封版                                                 |
| 对标来源 | 用户两张截图：quasar.dev v2.36.0 红框 9 项 + 中文镜像站 v2.18.2 红框 `@quasar/qpdfviewer`                                               |
| 收录待办 | **9 项**（qoverlay / qactivity / qflashcard / qscroller / qwindow / qiconpicker / qmediaplayer / qcalendar / qpdfviewer） |
| 单列项  | **NovaMarkdown**（对标 qmarkdown）——已封版超越，不计入待办，保留于对标基线                                                                    |
| 关联文档 | 《pyside-nova 缺失组件清单 vs Quasar 2.36.0》（核心 89 项线）；本文件为**应用扩展补充线**                                                        |
| 判定口径 | 功能对标 + 自研实现；已封版实体（API 冻结 + 文档/示例/测试齐备）不进入待办清单                                                                          |

---

## 1. 版本变更说明（v1.0.0 → v1.1.0）

### 1.1 裁决：qmarkdown 移出待办清单

| 项            | v1.0.0                        | **v1.1.0**                   | 变更理由                     |
| :----------- | :---------------------------- | :--------------------------- | :----------------------- |
| 清单总数         | 10 项待办                        | **9 项待办 + 1 项单列**            | NovaMarkdown 已完成封版，无待办工作 |
| qmarkdown 定位 | 🟢 完整覆盖（占 1 个清单名额，行动="保持"）    | **已封版超越项（第 2 章单列）**          | 行动为零，留在补齐路线图会稀释真正待投入项    |
| 统计口径         | 10 项中覆 1 / 组合 2 / 部分 6 / 缺失 1 | **9 项待办中组合 2 / 部分 6 / 缺失 1** | 分母改为待办项                  |

### 1.2 为什么不直接删除、而是单列

- **口径完整性**：上游官方扩展目录确为 10 项，直接删会让"对标覆盖 10/10"的叙事缺一块，PARITY 统计对不上；
- **叙事价值**：NovaMarkdown 是全库**唯一"反向超越上游"**&#x7684;组件，是白皮书最有力的证据，删掉是自断弹药；
- **结论**：从"待办清单"移出，从"对标基线"保留——两个维度分开记账，互不干扰。

---

## 2. 单列：NovaMarkdown · 已封版超越项（非待办）

> **对标 qmarkdown**：在 Quasar 应用中渲染并定制 Markdown 内容。  
> **状态**：✅ 已封版 · API 1.5.0 指纹零漂移 · 无待办工作。

### 2.1 封版证据链（源自用户提供的完整源码）

| 维度         | 代码证据                                                                                                                      | 判定           |
| :--------- | :------------------------------------------------------------------------------------------------------------------------ | :----------- |
| **API 冻结** | `pragma ComponentBehavior: Bound`；注释明示"公共面恒定 **10 props / 3 signals / 3 methods，API 1.5.0 指纹零漂移**"                        | 冻结态，非开发中     |
| **能力完整**   | GFM 表格 Grid 自绘 / 锚点去重 + O(1) 索引 / TOC 侧栏可滚动 / hr·tasklist·独占图独立分块 / 围栏代码 / 图片自适应 / 空态"绝不白屏"                               | 覆盖上游全部能力并扩展  |
| **安全加固**   | `_safeUrl()` 拦截 `javascript:` / `vbscript:` / `data:` / `file:` 四类危险协议，配 `linkBlocked` 信号交由宿主处置                           | 上游未见的工业级防护   |
| **无障碍合规**  | `Accessible.role: Accessible.StaticText` + `a11yLabel` 覆盖（WCAG 2.1 AA · 0.16.0）                                           | 合规已落地        |
| **工程打磨**   | 注释记录"坑位 65 首尾留白""坑位 70 QVariantList 绑定环""候选稿 v0.17.0 对角线格子缺陷""11-29 单元格垂直居中""Binding loop 规避"                             | 多轮真机踩坑填平，成熟态 |
| **配套资产**   | `docs/controls/NovaMarkdown.md`、`examples/controls/markdown_demo/`、`tests/test_nova_markdown.py`、`tests/test_sanitize.py` | 文档/示例/测试齐备   |
| **令牌化**    | 全面使用 `NovaTheme.*`（surface / outline / textColor / primaryText / radius / font），内部状态一律 `_` 前缀                             | 符合企业工程契约     |

### 2.2 超越点（上游 → Nova）

| 上游 qmarkdown   | NovaMarkdown 增强                                  |
| :------------- | :----------------------------------------------- |
| 通用 Markdown 渲染 | Qt 原生 `Text.MarkdownText` + **Theme Token** 主题注入 |
| 基础链接           | **四协议黑名单** + `linkBlocked` 信号 + 锚点 O(1) 跳转       |
| 普通 TOC         | 可滚动大纲侧栏 + 层级缩进 + 锚点去重                            |
| 表格渲染           | ColumnLayout+RowLayout 自绘，行高自适应、垂直居中、对齐令牌化       |
| —              | 空态、离屏渲染验证、a11y 语义角色                              |

### 2.3 行动

**保持**。纳入 PARITY 计分的"超越项"展示与白皮书案例；如后续上游 qmarkdown 有新特性，走版本漂移检查，不在本版内追改。

---

## 3. 九项全景对标矩阵（待补齐清单）

| #  | Quasar 应用扩展            | 上游核心能力              | pyside-nova 现状                                                              | Nova 对标实体                             | 判定 | 优先级    |
| :- | :--------------------- | :------------------ | :-------------------------------------------------------------------------- | :------------------------------------ | :- | :----- |
| 1  | `@quasar/qoverlay`     | 全屏 / 组件级叠加层         | `NovaOverlayHost`（Services）+ `NovaModal`（LayoutShell）+ `NovaLoadingOverlay` | **NovaOverlayHost + NovaModal**（组合覆盖） | 🔵 | P1     |
| 2  | `@quasar/qactivity`    | 活动列表与时间线            | `NovaTimeline` + `NovaTimelineEntry` + `NovaList` + `NovaAgent/Copilot`     | **NovaTimeline**（组合覆盖）                | 🔵 | P2     |
| 3  | `@quasar/qflashcard`   | CSS 过渡闪卡揭示          | `NovaExpansionItem` + `NovaSlideTransition` + `NovaMorph`（Behaviors）        | **NovaFlashcard**（待封装）                | 🟡 | P2     |
| 4  | `@quasar/qscroller`    | 字符串/时间/日期/日期时间/范围滚轮 | `NovaDate` + `NovaTime` + `NovaRange` + `NovaSlider` + `NovaVirtualScroll`  | **NovaScroller**（待封装）                 | 🟡 | P2     |
| 5  | `@quasar/qwindow`      | 浮动、可移动、可缩放窗口面板      | `NovaModal` + `NovaDialogShell` + `NovaDrawerPanel` + `NovaDesktop`         | **NovaWindow**（待封装，受 EGLFS 单窗口约束）     | 🟡 | P1     |
| 6  | `@quasar/qiconpicker`  | 图标选择器               | `NovaIcon` + `NovaIconSet` + `IconSets.js` + 图标工具链                          | **NovaIconPicker**（待封装）               | 🟡 | P1     |
| 7  | `@quasar/qmediaplayer` | HTML5 音视频播放控制       | `NovaVideo` 有；缺 `NovaAudio` 与统一播放控制层                                        | **NovaMediaPlayer + NovaAudio**（待补）   | 🟡 | P1     |
| 8  | `@quasar/qcalendar`    | 日历/调度器/议程/资源/任务视图   | `NovaDate` + `NovaTime` 有；缺日历网格与事件视图                                        | **NovaCalendar**（待补）                  | 🟡 | **P0** |
| 9  | `@quasar/qpdfviewer`   | PDF 文档查看            | **无任何 PDF 实体**                                                              | **NovaPdfViewer**（从零立项）               | 🔴 | **P0** |

### 3.1 统计摘要（分母 = 9 项待办）

| 判定        | 数量    | 占比       | 项目                                                              |
| :-------- | :---- | :------- | :-------------------------------------------------------------- |
| 🔵 组合覆盖   | 2     | 22.2%    | qoverlay、qactivity                                              |
| 🟡 部分覆盖   | 6     | 66.7%    | qflashcard、qscroller、qwindow、qiconpicker、qmediaplayer、qcalendar |
| 🔴 真缺失    | 1     | 11.1%    | qpdfviewer                                                      |
| **待办合计**  | **9** | **100%** | —                                                               |
| （单列）已封版超越 | 1     | 不计入      | qmarkdown → NovaMarkdown（见第 2 章）                                |

> 💡 **结论**：9 项待办中 **8 项无需从零造**（2 项组合即得、6 项补齐封装），仅 **qpdfviewer 需从零立项**。补齐成本可控，商业叙事价值高。

---

## 4. 逐项企业级规格（9 项）

### 4.1 NovaOverlayHost + NovaModal（对标 qoverlay）🔵 P1

| 维度        | 内容                                                                                                        |
| :-------- | :-------------------------------------------------------------------------------------------------------- |
| 上游能力      | 全屏叠加层与组件作用域叠加层                                                                                            |
| Nova 现状   | `Services/NovaOverlayHost.qml`（全局叠加宿主）+ `Composite/NovaModal.qml`（模态壳）+ `Services/NovaLoadingOverlay.qml` |
| 对接方案      | 全屏叠加 → `NovaOverlayHost` 挂载；组件级叠加 → `NovaModal` + `NovaPopupProxy` 锚定                                     |
| 工业 HMI 增强 | 叠加层支持**断线冻结语义**：PLC 断线时覆盖"数据冻结"遮罩且不可关闭，审计留痕                                                               |
| 行动        | 补 `GUIDE_OVERLAY.md` 组合范式文档，无需新造实体                                                                        |

### 4.2 NovaTimeline（对标 qactivity）🔵 P2

| 维度        | 内容                                                                                                                                   |
| :-------- | :----------------------------------------------------------------------------------------------------------------------------------- |
| 上游能力      | 紧凑活动列表与时间线                                                                                                                           |
| Nova 现状   | `Controls/NovaTimeline.qml` + `NovaTimelineEntry.qml` + `NovaList.qml`；Composite 层 `NovaAgent` / `NovaCopilot` / `NovaChat` 已具备活动流语义 |
| 对接方案      | 活动列表 = `NovaList` + `NovaTimelineEntry`；时间线 = `NovaTimeline`                                                                         |
| 工业 HMI 增强 | 告警事件流分级（严重/重要/提示）、`severity` 角色着色、时间戳本地化                                                                                             |
| 行动        | 固化"活动流"范式文档，纳入 `COMPOSITION_CONSTITUTION.md`                                                                                         |

### 4.3 NovaFlashcard（对标 qflashcard）🟡 P2

| 维度        | 内容                                                                                               |
| :-------- | :----------------------------------------------------------------------------------------------- |
| 上游能力      | CSS 过渡闪卡，用于揭示附加内容                                                                                |
| Nova 现状   | `NovaExpansionItem` + `NovaSlideTransition` + `NovaMorph` / `NovaMorphPool`（Behaviors）           |
| 封装方案      | Behaviors 域新增 `NovaFlashcard.qml`：正/背委托 + 翻转/展开过渡 + `revealed` 状态                                |
| API 草案    | `property Item frontDelegate / backDelegate`；`property bool revealed`；`signal revealRequested()` |
| 工业 HMI 增强 | 操作培训/点检引导卡：翻转需二次确认，防误触揭示步骤                                                                       |
| 工作量       | 低（1~2 人日）                                                                                        |

### 4.4 NovaScroller（对标 qscroller）🟡 P2

| 维度        | 内容                                                                                                           |
| :-------- | :----------------------------------------------------------------------------------------------------------- |
| 上游能力      | 字符串、时间、日期、日期时间、范围滚轮选择器                                                                                       |
| Nova 现状   | `NovaDate` + `NovaTime` + `NovaRange` + `NovaSlider` + `NovaVirtualScroll` 可复用                               |
| 封装方案      | Controls 域新增 `NovaScroller.qml`：基于 `PathView` 轮盘，按 `contentType` 切换 String/Time/Date/DateTime/Range          |
| API 草案    | `property int contentType`；`property var model`；`property int currentIndex`；`signal valueChanged(var value)` |
| 工业 HMI 增强 | 触控热区 ≥48dp、惯性阻尼、班次时间快速定位                                                                                     |
| 与核心清单关系   | `NovaScroller(contentType: DateTime)` 吸收核心清单 `NovaDateTime` 需求，建议合并立项                                        |

### 4.5 NovaWindow（对标 qwindow）🟡 P1

| 维度      | 内容                                                                                                                                              |
| :------ | :---------------------------------------------------------------------------------------------------------------------------------------------- |
| 上游能力    | 浮动、可移动、可调整大小的窗口面板                                                                                                                               |
| Nova 现状 | `NovaModal` + `NovaDialogShell` + `NovaDrawerPanel` + `NovaDesktop`（LayoutShell）                                                                |
| 封装方案    | Composite 域新增 `NovaWindow.qml`：**内嵌伪窗口面板**（拖拽标题栏 + 八向缩放手柄 + 置顶层级），不依赖多 `Window`                                                                 |
| ⚠️ 硬约束  | Kiosk 主力图形栈为 **EGLFS，同一时间仅支持一个全屏窗口**；`NovaWindow` 必须实现为 QML 项的"面板"而非真多窗口，文档中明示差异                                                                |
| API 草案  | `property string title`；`property bool movable / resizable`；`property rect geometry`；`signal geometryChanged(rect g)`；`signal closeRequested()` |
| 依赖      | 复用 `NovaResizeObserver` + `NovaOverlayHost`                                                                                                     |

### 4.6 NovaIconPicker（对标 qiconpicker）🟡 P1

| 维度        | 内容                                                                                                                       |
| :-------- | :----------------------------------------------------------------------------------------------------------------------- |
| 上游能力      | 图标选择器                                                                                                                    |
| Nova 现状   | `Controls/NovaIcon.qml` + `Design/NovaIconSet.qml` + `IconSets.js`；工具链 `fetch_icons.py` / `gen_iconsets.py`              |
| 封装方案      | Controls 域新增 `NovaIconPicker.qml`：搜索框 + 分类网格 + 选中回调，数据源接 `IconSets.js`                                                   |
| API 草案    | `property string iconSet`；`property string selectedIcon`；`property string searchText`；`signal iconSelected(string name)` |
| 工业 HMI 增强 | 组态编辑器场景：按语义分类（告警/设备/工艺）过滤                                                                                                |
| 工作量       | 低（1~2 人日）                                                                                                                |

### 4.7 NovaMediaPlayer + NovaAudio（对标 qmediaplayer）🟡 P1

| 维度        | 内容                                                                                     |
| :-------- | :------------------------------------------------------------------------------------- |
| 上游能力      | HTML5 音视频播放控制                                                                          |
| Nova 现状   | `Controls/NovaVideo.qml` 已有；**缺 `NovaAudio`**（核心清单缺失项 #11）；缺统一播放控制层                    |
| 封装方案      | Controls 域新增 `NovaAudio.qml` + Composite 域 `NovaMediaPlayer.qml`（播放/暂停/进度/音量/全屏控制条）    |
| 技术底座      | `PySide6.QtMultimedia`（QMediaPlayer + QAudioOutput + VideoOutput），与 `NovaVideo` 共用解码管线 |
| 工业 HMI 增强 | **声光报警的"声音"载体**：告警触发提示音，支持优先级队列、静音策略、断线本地音源兜底                                          |
| 依赖        | 与核心清单 P1 项 `NovaAudio` 合并立项                                                            |

### 4.8 NovaCalendar（对标 qcalendar）🟡 P0

| 维度        | 内容                                                                                                                                    |
| :-------- | :------------------------------------------------------------------------------------------------------------------------------------ |
| 上游能力      | 可配置日历、调度器、议程、资源与任务视图                                                                                                                  |
| Nova 现状   | `NovaDate` + `NovaTime` 有；缺月/周视图网格、事件标记、调度器                                                                                           |
| 封装方案      | Controls 域新增 `NovaCalendar.qml`：月视图网格 + 事件委托 + 视图模式（月/周/日/议程）+ 资源维度                                                                   |
| API 草案    | `property int viewMode`；`property date selectedDate`；`property var events`；`signal dateSelected(date d)`；`signal eventClicked(var e)` |
| 工业 HMI 增强 | **设备维护排班 / 点检计划 / 交接班记录**视图，事件带 `severity` 与执行人                                                                                       |
| 工作量       | 中（3~5 人日）                                                                                                                             |

### 4.9 NovaPdfViewer（对标 qpdfviewer）🔴 P0

| 维度        | 内容                                                                                                                                                               |
| :-------- | :--------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 上游能力      | 在应用中查看 PDF 文档                                                                                                                                                    |
| Nova 现状   | **无任何 PDF 实体**（`project_structure.txt` 全库检索无 Pdf）                                                                                                                |
| 立项方案      | Controls 域新增 `NovaPdfViewer.qml`，基于 **`PySide6.QtPdf`（QPdfDocument + QPdfView）** 自研封装                                                                            |
| API 草案    | `property url source`；`property int pageCount`；`property int currentPage`；`property real zoom`；`signal pageChanged(int p)`；`function open(url)` / `search(text)` |
| 工业 HMI 增强 | **设备手册/工艺规程/SOP 查阅刚需**：离线本地 PDF、页缓存预加载、触控缩放、与 `NovaKiosk` 全屏集成                                                                                                   |
| ⚠️ 安全     | PDF 内嵌 JavaScript 必须禁用；外链点击白名单校验；来源文件走沙箱校验（呼应 NovaMarkdown 的 sanitize 策略）                                                                                        |
| 工作量       | 中（3~5 人日），可独立并行开发                                                                                                                                                |

---

## 5. 覆盖度分级

```
🔵 组合覆盖（2）  ██  NovaOverlayHost / NovaTimeline ── 现有实体拼装即等价
🟡 部分覆盖（6）  ██████ Flashcard / Scroller / Window / IconPicker / MediaPlayer / Calendar
🔴 真缺失（1）    █    NovaPdfViewer ── 从零立项，QtPdf 自研
────────────────────────────────────────────
（单列）已封版超越（1） █ NovaMarkdown ── 不计入待办，PARITY 超越项
```

> 📌 6 项"部分覆盖"的共同特征：**底层原子都在，缺的是一层产品化封装**。不动核心架构、不触发 API 冻结重签连锁，属低风险高回报增量。

---

## 6. 补齐优先级与落地路线

### 6.1 优先级裁决

| 优先级       | 项目                                                                            | 理由                                         |
| :-------- | :---------------------------------------------------------------------------- | :----------------------------------------- |
| **P0 刚需** | `NovaPdfViewer`、`NovaCalendar`                                                | 设备手册/SOP 查阅、维护排班与交接班——产线操作台高频必备，商业 demo 门面 |
| **P1 重要** | `NovaMediaPlayer`（含 NovaAudio）、`NovaIconPicker`、`NovaWindow`、`NovaOverlay` 范式 | 声光报警、组态编辑器、多面板工作台、断线冻结遮罩——工业交互完整性          |
| **P2 增强** | `NovaFlashcard`、`NovaScroller`、`NovaActivity` 范式                              | 培训引导、滚轮输入、活动流——体验层，可后置                     |


### 6.2 落地顺序（五步走）

1. **第一步 · 独立并行**：`NovaPdfViewer`（无依赖，QtPdf 成熟，最快形成可演示成果）
2. **第二步 · 合并立项**：`NovaCalendar` + `NovaScroller`（吸收核心清单 `NovaDateTime`）
3. **第三步 · 合并立项**：`NovaMediaPlayer` + `NovaAudio`（吸收核心清单 `NovaAudio`，服务声光报警）
4. **第四步 · 低耗封装**：`NovaIconPicker` + `NovaFlashcard`
5. **第五步 · 约束验证**：`NovaWindow`（EGLFS 约束验证）+ `NovaOverlay` / `NovaActivity` 范式文档固化

### 6.3 与核心清单的合并视角

| 核心清单缺失项                      | 本扩展线承接项                               | 合并结论         |
| :--------------------------- | :------------------------------------ | :----------- |
| `QDateTime`（核心 P0）           | `NovaScroller(contentType: DateTime)` | 两单合并，避免重复造轮子 |
| `QAudio`（核心 P1）              | `NovaMediaPlayer + NovaAudio`         | 两单合并，一次补齐音视频 |
| `QCircularProgress`（核心 P0）   | 无对应扩展                                 | 独立保留，最高性价比单项 |
| `QUploader` / `QFile`（核心 P1） | 无对应扩展                                 | 独立保留         |

> 两线合并后，待补齐总数从表面 20 项（核心 11 + 扩展 9）收敛为 **18 个独立工程项**（2 项合并消解）；真正从零造仅 **2 项**（`NovaCircularProgress` + `NovaPdfViewer`）。

---

## 7. 企业级工程契约

### 7.1 命名与域归属

| 规则   | 内容                                                                                                                                                                             |
| :--- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 前缀   | 统一 `Nova` 前缀                                                                                                                                                                   |
| 域归属  | 原子控件 → Controls；交互行为 → Behaviors；全局能力 → Services；复合面板 → Composite/LayoutShell                                                                                                  |
| 本次归属 | NovaPdfViewer / NovaCalendar / NovaScroller / NovaIconPicker / NovaAudio / NovaFlashcard → Controls；NovaMediaPlayer / NovaWindow → Composite；Overlay 范式 → Services + Composite |

### 7.2 API 冻结纪律

- 新增实体合入前过 `scripts/gen_api_freeze.py` 生成签名、`scripts/check_api_freeze.py` 校验；
- 属 API 扩容而非破坏性变更，走 minor 版本，不触发重签；
- 每个新实体须有 `docs/ai/api/Nova.<Domain>.<Entity>.json` 元数据。
- **NovaMarkdown 示范**：公共面锁定 10 props / 3 signals / 3 methods，新增内部状态一律 `_` 前缀，API 指纹零漂移——后续组件照此办理。

### 7.3 主题令牌与无障碍

- 颜色/字号/间距/圆角走 Theme Token，禁止硬编码；
- 新增控件过 `scripts/check_a11y.py`：触控热区 ≥48dp、`severity` 角色可访问、`NovaFocusRing` 键盘可达；
- PDF/日历/图标网格须提供 `Accessible.name` 与 `Accessible.role`。

### 7.4 性能与安全预算

| 项  | 约束                                                               |
| :- | :--------------------------------------------------------------- |
| 内存 | 单组件常驻增量 ≤8MB；PDF 页缓存上限可配置                                        |
| 解码 | 音视频共用 QtMultimedia 管线，禁止多路重复解码                                   |
| 安全 | PDF 禁 JS / 外链白名单；文件导入走校验沙箱（沿用 NovaMarkdown 的 `linkBlocked` 处置范式） |

---

## 8. 版权与合规

| 红线          | 要求                                                                      |
| :---------- | :---------------------------------------------------------------------- |
| 功能对标 ≠ 代码复制 | 上游 App Extension 多为宽松许可（以各包实际 LICENSE 为准），Nova 一律**自研实现**，不移植 Vue/JS 源码 |
| 署名          | `QUASAR_ACKNOWLEDGEMENT.md` 增补"设计灵感来源"条目；NovaMarkdown 已列为超越项案例          |
| 商业边界        | 对标实体属 Apache-2.0 开源层；基于它们封装的工业 HMI 模板可作付费增值层，与开源库物理隔离                   |
| Qt 授权       | `QtPdf` / `QtMultimedia` 商业分发遵守 LGPLv3 例外，见商业化总纲"红线一"                   |

> ⚠️ 不得对外宣称"包含 Quasar 扩展"或"兼容 Quasar 商业授权"——Nova 是独立实现，仅能力对标。

---

## 9. 风险登记

| ID | 风险                         | 等级 | 缓解措施                               |
| :- | :------------------------- | :- | :--------------------------------- |
| R1 | qpdfviewer 来源为旧版镜像（2.18.2） | 低  | 能力定义跨版本稳定，以 2.36.0 主口径收录，漂移走上游检查   |
| R2 | EGLFS 单窗口约束与 qwindow 语义冲突  | 中  | 实现为"内嵌伪窗口面板"，文档明示差异                |
| R3 | PDF 内嵌脚本 / 外链注入            | 中  | 禁用 JS、外链白名单、文件沙箱校验                 |
| R4 | 音视频解码内存与授权                 | 中  | 复用单管线 + 缓存上限；LGPL 合规打包             |
| R5 | 与核心清单重复立项                  | 低  | 已合并 QDateTime / QAudio，见 6.3       |
| R6 | 上游扩展目录后续变动                 | 低  | `check_upstream_drift.py` 纳管，下一版跟进 |
| R7 | 清单口径反复（10→9）引发下游文档不同步      | 低  | 本版显式声明替代关系，v1.0.0 归档不再引用           |

---

## 10. 验收清单（Definition of Done）

每个新增待办组件须同时满足：

- [ ] `src/pyside_nova/qml/Nova/<Domain>/NovaXxx.qml` 落地，`qmldir` 已登记
- [ ] `docs/ai/api/Nova.<Domain>.NovaXxx.json` 元数据生成
- [ ] `docs/controls/NovaXxx.md` + 至少一个示例
- [ ] `tests/test_nova_xxx.py` 单测 + 离屏渲染验证通过
- [ ] `pyside6-qmllint` EXIT=0；`check_a11y.py` 通过
- [ ] API 冻结签名入库（参照 NovaMarkdown：公共面锁定、内部 `_` 前缀）
- [ ] Theme Token 无硬编码
- [ ] 工业 HMI 增强项（severity / 断线冻结 / 触控热区）落地
- [ ] `QUASAR_ACKNOWLEDGEMENT.md` 署名更新

**整体验收**：9 项待办全部完成（2 范式 + 6 封装 + 1 新建）+ NovaMarkdown 超额项保持，PARITY 计分更新，白皮书扩展章节可发布。

---

## 11. 术语表

| 术语            | 释义                                                                  |
| :------------ | :------------------------------------------------------------------ |
| App Extension | Quasar 独立分发的增强包（`@quasar/*`），区别于核心内置组件                              |
| 功能对标          | 能力等价、自研实现，不复制上游源码                                                   |
| 已封版超越项        | Nova 已完成且 API 冻结、能力超越上游，不计入待办                                       |
| 五域            | Controls / Behaviors / Services / Composite(Layshell) / Design 实体分类 |
| EGLFS         | Qt 嵌入式图形栈，单全屏窗口约束                                                   |
| Theme Token   | 主题令牌，统一颜色/字号/间距的设计变量                                                |
| severity      | 告警分级角色，驱动着色与交互                                                      |
| 断线冻结          | PLC 断线时冻结数据并覆盖遮罩的工业安全语义                                             |

---

## 附录 A：十项上游能力速查（含单列项）

| #  | 扩展包                  | 英文描述（截图原文）                                                            | 中文释义                | 本版状态         |
| :- | :------------------- | :-------------------------------------------------------------------- | :------------------ | :----------- |
| 1  | @quasar/qmediaplayer | Refined HTML5 audio and video controls                                | 精致的 HTML5 音视频控制     | 待办 #7        |
| 2  | @quasar/qflashcard   | CSS transition flashcards for revealing additional content            | 揭示附加内容的 CSS 过渡闪卡    | 待办 #3        |
| 3  | @quasar/qoverlay     | Fullscreen and component-scoped overlays                              | 全屏与组件级叠加层           | 待办 #1        |
| 4  | @quasar/qactivity    | Compact activity lists and timelines                                  | 紧凑活动列表与时间线          | 待办 #2        |
| 5  | @quasar/qmarkdown    | Render and customize Markdown content                                 | 渲染并定制 Markdown 内容   | **单列·已封版超越** |
| 6  | @quasar/qpdfviewer   | 在你的 Quasar 应用中查看 PDF 文档                                               | PDF 文档查看器           | 待办 #9        |
| 7  | @quasar/qcalendar    | Configurable calendars, schedulers, agendas, resources and task views | 可配置日历/调度/议程/资源/任务视图 | 待办 #8        |
| 8  | @quasar/qscroller    | String, time, date, date-time and range scrollers                     | 字符串/时间/日期/日期时间/范围滚轮 | 待办 #4        |
| 9  | @quasar/qwindow      | Floating, movable and resizable window panels                         | 浮动/可移动/可缩放窗口面板      | 待办 #5        |
| 10 | @quasar/qiconpicker  | An icon picker                                                        | 图标选择器               | 待办 #6        |

---

## 附录 B：两条对标线的合并总账（v1.1.0 重算）

| 对标线             | 目录项    | 已覆盖/等价 | 其他形态  | 单列超越            | 待办     | 从零造           |
| :-------------- | :----- | :----- | :---- | :-------------- | :----- | :------------ |
| 核心内置组件（v2.36.0） | 89     | 74     | 4     | —               | 11     | 11            |
| 官方应用扩展（本版）      | 10     | 2（组合）  | —     | 1（NovaMarkdown） | 9      | 1（qpdfviewer） |
| **合计**          | **99** | **76** | **4** | **1**           | **20** | **12**        |

- **已覆盖或等价**：76 + 4（其他形态）+ 1（单列超越）= **81 项（81.8%）**
- **待办**：核心 11 + 扩展 9 = 20 项，经合并消解 2 项 → **18 个独立工程项**
- **真正从零造**：12 项（核心 11 + qpdfviewer 1），其中核心 4 项有上游元数据可复用

> 🎯 **战略结论**：99 项对标对象中已覆盖/等价 81 项（81.8%），待办 20 项收敛为 18 个工程项，真正从零造 12 项且多数可依托 Qt 官方模块或 Nova 现有基础设施。`qmarkdown` 移出待办后，清单聚焦度提升——**这是 pyside-nova 冲击"Quasar 生态最完整 Qt 实现"的最后一公里**。

---

> **封版落款**：v1.1.0 · 2026-12-02 · 状态：封版评审稿（替代 v1.0.0）  
> 本版与《pyside-nova 缺失组件清单 vs Quasar 2.36.0》配套使用；v1.0.0（10 项版）归档，不再作为执行依据。
