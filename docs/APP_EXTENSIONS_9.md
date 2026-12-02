# Quasar 官方应用扩展对标 · 9 项落地（1.18.0）

> **性质**：手写使用文档（`docs/` 非生成物）· 逐组件页由 `gen_apidocs.py` 产出（`docs/components/`）
> **法源**：《pyside-nova 对标 Quasar 官方应用扩展（9 项）· 企业级旗舰版封版方案 v1.1.0》
> **冻结面**：`api/nova-api-1.18.0.json` · 175 公共类型（168 → 175，+7）
> **关系声明**：Inspired by Quasar · 功能对标、自研实现，非 fork / port（见 [QUASAR_ACKNOWLEDGEMENT.md](QUASAR_ACKNOWLEDGEMENT.md) §9）
> **状态**：9 项待办全部完现 = 2 组合范式 + 6 自研封装 + 1 新建；`qmarkdown → NovaMarkdown` 为已封版超越项（单列）

---

## 1. 九项总账

| # | 上游扩展 | Nova 实体 | 模块 URI | a11y | 形态 |
| :- | :--- | :--- | :--- | :--- | :--- |
| 1 | `@quasar/qoverlay` | `NovaOverlayHost` + `NovaModal` | Services + LayoutShell | — | 🔵 组合范式（[GUIDE_OVERLAY](prescript/GUIDE_OVERLAY.md) §1） |
| 2 | `@quasar/qactivity` | `NovaTimeline` + `NovaList` | Controls | — | 🔵 组合范式（[GUIDE_OVERLAY](prescript/GUIDE_OVERLAY.md) §2） |
| 3 | `@quasar/qflashcard` | `NovaFlashcard` | `Nova.Controls` | interactive | 🟡 自研封装 |
| 4 | `@quasar/qscroller` | `NovaScroller` | `Nova.Controls` | interactive | 🟡 自研封装 |
| 5 | `@quasar/qwindow` | `NovaWindow` | `Nova.Composite.LayoutShell` | decorative | 🟡 自研封装 |
| 6 | `@quasar/qiconpicker` | `NovaIconPicker` | `Nova.Controls` | interactive | 🟡 自研封装 |
| 7 | `@quasar/qmediaplayer` | `NovaMediaPlayer` | `Nova.Composite.LayoutShell` | decorative | 🟡 自研封装 |
| 8 | `@quasar/qcalendar` | `NovaCalendar` | `Nova.Controls` | interactive | 🟡 自研封装（P0） |
| 9 | `@quasar/qpdfviewer` | `NovaPdfViewer` | `Nova.Controls` | semantic | 🔴 自研新建（P0 · QtQuick.Pdf） |

> **域归属校准**：方案 §7.1 写「Composite」，现盘 `Composite/qmldir` 为空、组合根实际导出于
> `Composite/LayoutShell/qmldir`（T29-B 物理拍平）；`NovaWindow` / `NovaMediaPlayer` 落在
> `Composite/LayoutShell/` 物理目录、与 13 壳同模块 URI，零架构改动。
> 方案 §7.2「minor 不触发重签」与现盘铁律冲突：additive 公共类型必升 minor 重签，本轮按铁律执行。

---

## 2. 逐组件契约与工业 HMI 增强

### 2.1 NovaFlashcard（QFlashcard）
- **公共面**：`frontDelegate` / `backDelegate`（Component）、`revealed`、`requireConfirm`、`disable`、
  `duration`、`perspective`；信号 `revealRequested()` / `revealedChangedByUser(bool)`。
- **意图化**：壳不内置确认逻辑；`requireConfirm:true` 时只发 `revealRequested`，宿主完成二次确认后
  自行置 `revealed`。用于点检/培训引导卡「防误触揭示关键步骤」。
- **a11y**：Button 角色 + `a11yLabel` + `activeFocusOnTab` + `Keys.onReturn/Space` + `NovaFocusRing`。

### 2.2 NovaScroller（QScroller）
- **公共面**：`contentType`（String/Time/Date/DateTime/Range 五枚举）、`model`、`currentIndex`、
  `visibleCount`、`itemHeight`、`wrap`、`step`；信号 `valueChangedByUser` / `indexChangedByUser`。
- **工业 HMI**：`itemHeight` 钳制 ≥48dp 触控热区、`flickDeceleration` 惯性阻尼、`alignToStep()`
  班次时间快速定位。基于 `PathView` 轮盘，复用现盘 `NovaDate`/`NovaTime`/`NovaRange` 数据语义。
- **a11y**：EditableText 角色 + 键盘上下左右步进 + 焦点环。

### 2.3 NovaWindow（QWindow）
- **公共面**：`title`、`movable`、`resizable`、`geometry`(rect)、`closable`、`minWidth`/`minHeight`；
  信号 `geometryChangeIntent(rect)` / `closeRequested()` / `activated()`。
- ⚠️ **EGLFS 硬约束**：Kiosk 主力图形栈同一时间仅支持一个全屏窗口，本组件是 QML `Item`「内嵌伪窗口
  面板」而非真多 `Window`；拖拽标题栏 + SE 缩放手柄 + 置顶层级全在单窗口内完成，几何钳制
  `Math.max(min*, …)`。八向手柄只实现 SE 一路（其余方向由宿主扩展），壳只发意图、不直接改窗口。
- **坑位 86 校准**：方案原 `signal geometryChanged(rect)` 与 `property rect geometry` 自动派生的
  `geometryChanged` 撞名会使整类型不可加载 → 改名 `geometryChangeIntent`。
- **a11y**：decorative 骨架，语义由注入 `content` 槽位承担。

### 2.4 NovaIconPicker（QIconPicker）
- **公共面**：`iconSet`、`selectedIcon`、`searchText`、`category`、`columns`、`cellSize`、
  `iconPaths`（数据源注入）；信号 `iconSelected(string)`。
- **数据源**：`iconPaths` 由宿主从 `Nova.Design/IconSets.js` 的 `paths()` 喂全量语义键；
  未注入时内置 20 个常用键兜底（绝不白屏）。壳不含脑、不跨目录 import JS，避免 lint `[import]` 欠债。
- **工业 HMI**：`category` 按语义分类（告警/设备/工艺）过滤，供组态编辑器选图标。

### 2.5 NovaMediaPlayer（QMediaPlayer）
- **公共面**：`src`、`title`、`playing`、`volume`、`position`、`duration`、`mute`、
  `alarmPriority`、`offlineFallback`；信号 `playRequested` / `pauseRequested` / `stopRequested` /
  `seekIntent` / `volumeIntent` / `muteIntent` / `fullscreenRequested` / `alarmRaised(int)`。
- **意图化**：统一播放控制条**复用现盘 `NovaVideo`/`NovaAudio` 语义**（T84 已补齐），
  共用 `QtMultimedia` 解码管线；壳**不实例化 MediaPlayer**（避坑位 49 音频服务初始化崩溃），
  真实解码与优先级队列由宿主接线。
- **工业 HMI**：声光报警的「声音」载体，`alarmPriority` 0/1/2 三级、`offlineFallback` 断线本地
  音源兜底位、`alarmRaised` 交宿主排队。所有 `volume`/`position`/`mute` 信号避开属性自动派生撞名。

### 2.6 NovaCalendar（QCalendar · P0）
- **公共面**：`viewMode`（月/周/日/议程四枚举）、`selectedDate`、`events`、`resources`、
  `firstDayOfWeek`、`showEventDots`；信号 `dateSelected(date)` / `eventClicked(var)` /
  `viewModeChangedByUser(int)`。
- **实现**：42 格（6 周）月视图网格 + 事件委托 + severity 着色（走 `NovaTheme.negative/warning/info/positive`）；
  事件点颜色由 `_dotsFor()` 预解析为数组，规避嵌套 delegate 的 `modelData` 作用域坑。
- **工业 HMI**：设备维护排班 / 点检计划 / 交接班记录，事件带 `severity` 与执行人，由业务 delegate 注入。

### 2.7 NovaPdfViewer（QPdfViewer · P0 · 从零新建）
- **公共面**：`source`(url)、`currentPage`、`zoom`、`pageCount`(只读)、`status`(只读)、
  `allowRemote`、`urlWhitelist`；`open(url)` / `search(text)` / `goToPage(p)` / `nextPage()` /
  `prevPage()` / `setZoom(z)`；信号 `pageChangedByUser` / `zoomChangedByUser` / `linkBlocked(url)` /
  `sourceRejected(url)` / `searchRequested(string)`。
- **底座**：`QtQuick.Pdf` 的 `PdfDocument` + `PdfPageView`（PySide6 6.12 实测可解析、可离屏实例化）。
- ⚠️ **安全**：PDF 内嵌 JavaScript 由 QtPdf 天然不执行；`_isAllowedSource()` 默认只放行
  `file:` / `qrc:` / 本地路径，远程需 `allowRemote` + 命中 `urlWhitelist`；外链点击一律 `linkBlocked`
  交宿主白名单处置（呼应 `NovaMarkdown` 的 `_safeUrl` / `linkBlocked` 范式）。
- **工业 HMI**：设备手册 / 工艺规程 / SOP 离线查阅，空态/错误态「绝不白屏」，可与 `NovaKiosk` 全屏集成。

---

## 3. 意图化架构一致性（宪法 §9 CC-1~CC-8）

7 个新增公共类型全部遵循：
- 壳只 emit 意图（`*Requested` / `*Intent`），不写盘、不抢 Qt 服务、不预设业务语义；
- 内部状态一律 `_` 前缀私有；几何/数值 `Math.max(24|48, Math.min(...))` 钳制；
- 颜色/字号/间距/圆角全走 `NovaTheme` 令牌，零硬编码色值；
- 公共信号名一律避开 property 自动派生的 `xxxChanged`（坑位 86）；
- 新增公共类型三处登记齐备：QML 文件 + 对应 qmldir 导出行 + `check_a11y.py` 契约表。

## 4. 验收（Definition of Done）

- [x] 7 个 QML 落地 + qmldir 登记 + a11y 契约表登记（175/175 合规）
- [x] `docs/ai/api/Nova.*.json` 元数据（生成器链产出，7 份新增）
- [x] `docs/components/*.md` 逐组件页 + 本手写聚合文档 + `examples/controls/appext9_demo/` 示例
- [x] `tests/test_appext9.py` 单测 + 离屏实例化 7/7 OK
- [x] `pyside6-qmllint` 0 error（7 新文件零诊断，全库 unqualified 550→530 下降）
- [x] API 冻结签名入库（`api/nova-api-1.18.0.json` + 治理基线 exact 锚重锚）
- [x] Theme Token 无硬编码
- [x] 工业 HMI 增强项（severity / 断线冻结 / 触控热区 / 二次确认 / 声光报警 / 排班 / SOP 安全）落地
- [x] `QUASAR_ACKNOWLEDGEMENT.md` §9 署名更新
- [x] 2 组合范式（`GUIDE_OVERLAY.md` §1/§2）+ NovaMarkdown 超越项保持

> **发布边界**：工程动作（additive 冻结面重签 / 治理基线 exact 锚重锚 / 生成器链 / git 入库）
> 属完现内在闭环；**对外升版发布（PyPI / tag）与「封版」状态声明挂账，须 CSA 拍板**，
> 延续「升版先挂账」指令。零虚报。
