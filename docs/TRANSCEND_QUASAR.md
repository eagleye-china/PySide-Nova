# 立项章程 · 青出于蓝而胜于蓝（超越 Quasar 生态）

> **立项**：2026-11-30 04:xx，CSA「立项、超越，在超越的方向上坚定不移，青出于蓝而胜于蓝嘛😄」。
> **状态**：已立项 · 方向坚定不移 · **未开工**。本文件是方向性决议的法源，不是交付报告。
> **边界**：本立项零 QML / 零 `api/` / 零版本 / 零发布改动；改源码范围与排期须 CSA 明示，commit / push / tag / PyPI / 站点归 CSA。

## 1. 定位：不同维度超越，不硬拼 Web 组件数量

Quasar 是浏览器里的 Vue 组件库；pyside-nova 是 Qt Quick / PySide6 的桌面原生组件库。
在「组件数量、文档站、生态成熟度、社区规模」这个同维度上，现在没有超越，也不该这么比。
本章程确立的超越，是走 Quasar 受 Web 沙箱约束而走不了的路，并把「可机检治理」做成产品能力。

## 2. 诚实基线（T38 后实测，逐项带法源，禁虚报）

| 指标 | 实测 | 法源 |
|---|---|---|
| 冻结面 | `1.12.0` / 147 类型 / 指纹 `bcfe4b9e5ea3e2c8` | `api/nova-api-1.12.0.json` |
| Usage 单元 | 941 单元 / 1337 示例 / 156 上游条目 | `parity/usage_matrix.json`（`a54d2e83ec731b79`） |
| 名称机检 | COVERED 430 / REVIEW 326 / NO_COUNTERPART 185；适用域覆盖 **56.88%** | 同上 `coverage_of_applicable` |
| 真缺口候选 | **1 单元 / 1 类型**（`NovaBtnDropdown \| Other` 无能力词，如实登记） | `parity/usage_gaps.json`（`2a8dd649f6c47ba8`） |
| T31 五态 | ALIGNED 45 / GAP 856 / MAPPED 814 / N/A 217；1932 逐项、400 未展开、零悬空 100% | `parity/matrix.json`（`14fdbe6517577af9`） |
| 组件级 | 53 条 NO_NOVA_COUNTERPART；L1 13 / L2 110 / L3 13 / L4 20 | `parity/breadth.json`（`1bef08cd9000b631`） |

> **🆕 T49-A 现行映射（2026-11-30 17:xx · CSA「8 项都按小诺建议来，进 A 阶段」+「重锚并逐项公示」，上表原文逐字保留不回改）**：
> 新建 8 个 `Nova.Controls` 类型（147 → **155**）并一次性重签 `1.14.0`（指纹 **`35c0bf7d49e5929a`**，props 2192 / signals 233 / methods 432）后，上表实测值按新类型面重算：
>
> | 指标 | 现行实测 | 与上表差异（**全部为口径前移或缺陷退场，逐项公示**） |
> |---|---|---|
> | 冻结面 | `1.14.0` / 155 类型 / `35c0bf7d49e5929a` | 147 → 155（+8 新建类型）；二次签署（T49-F1 修复） |
> | 名称机检 | COVERED **459** / REVIEW **353** / NO_COUNTERPART **129**；适用域 **56.53%** | 8 类型纳 Usage 域：适用单元 756 → 812、命中 430 → 459，新增单元命中率 51.8% 低于旧均值 → 比值下降、分子上升 |
> | 真缺口候选 | **14 单元 / 5 类型** | 新类型纳域带入 4 个「待核验候选」（RouteTab 8 / LinearProgress 2 / Splitter 2 / Rating 1），主因 `to → route` 等 PLATFORM 改名；按 `gap_review_rules::true_gap_note`，本项设计上即打磨候选、**非确认缺失** |
> | 现行矩阵 | ALIGNED 45 / MAPPED **939** / N/A 237 / GAP **820**；**2041** 逐项、291 未展开、零悬空 100% | T49-F1 退场 1 个「从未可加载」的同名属性位（上游 `selection` 由 `selectionMode` + `selectionChanged` 双面覆盖） |
> | 组件级 | **45** 条 NO_NOVA_COUNTERPART；B0 27 / B1 12 / B2 72 / B3 45 | **53 → 45 为真实收敛**：8 个新建类型精确吸收 8 条上游组件，未展开合计 400 → 291 |
>
> 强调不变：56.53% 仍是**名称机检下界**，不是功能完现率；本章程第 2 节的「必须点破的落差」结论不因 T49 而改变。校准依据 `parity/governance_rules.json::ratchet_policy.calibration_note`（逐项 from→to / cause / verify）。

**必须点破的落差**：`usage_matrix.json` 的官方 note 写明「COVERED = 名称可机检命中，**非像素级复刻**」。
T38 注入的 179 个公共属性 + 58 个 `t38Caps<Type>` 状态镜像，是**可配置 / 可观测的配置位**，
不等于渲染、交互、组合行为已被测试固化。因此 56.88% 是**名称机检下界**，不是功能完现率。
把名称覆盖当作超越证据，属于虚报，本章程明令禁止。

## 3. 三条红线

1. **名称覆盖 ≠ 行为覆盖**：任何对外表述必须同时给出「名称机检率」与「行为级固化口径」，禁止单列漂亮数字。
2. **覆盖率只升不降**：新增能力必须带行为级机检与 `--check` 幂等，否则不计入 COVERED。
3. **史料不圆场 · 账实不符必校准 · 退场不留残影 · 法源链不留悬空**：沿用工作区既有铁律；发布归 CSA。

## 4. 已经具备、且 Quasar 走不了的生态位（现状，非目标）

- **桌面原生层**：Qt Quick 多窗口 / 系统托盘 / 本地文件系统 / 完全离线 / 硬件加速，Web 沙箱无法提供。
- **零依赖同进程**：`NovaMarkdown` 纯 QML 零依赖；`NovaDataGrid` 真虚拟化 + Python 分组代理；CSV / 文件 / AI 报告与 UI 同进程直连，无需前后端分离。
- **AI 原生品类**：`NovaAIReport`、Prescript / Prescient / CARF、`nova-book` 订书单流水线——Quasar 无对应物。
- **元治理层（最被低估）**：把上游 156 组件做成带唯一手写法源、归档基线、四重可复现校验、L0~L6 分层的机检体系；147 零漂移 + 21/21 + 15/15 + Parity 19/19 + Ops 22 项 + 版本烙印 4/4 + 全链 `--check`。**Quasar 上游自己没有这套「资产治理宪法」**——T37 / T38 真正产出的最有价值的东西不是 179 个属性，是这套对标本事。

## 5. 超越方向（按优先级，须 CSA 逐项明示范围后才开工）

1. **P0 · 从名称覆盖到行为覆盖**：给 179 个配置位补真实实现 + 渲染 / 交互级机检，把行为固化率提上来；否则 56.88% 是纸面。
2. **P0 · D1 收口**：适用域内 P0 100% 机检固化（现 12 配对 / 613 项），GAP 856 是保守下界，逐条判定「语义等价 vs 真缺失」。
3. **P1 · 全生态 ≠ 156 条**：把 L0 设计令牌（11 套主题 / 十色相 / 14 套图标）、L5 `NovaUtils`、L6 CLI / 文档 / 测试 / SBOM·CVE 纳入周巡；升 pin 到 observed `2.36.0` 清 D4。
4. **P1 · 放大生态位而非硬拼 Web**：桌面原生、大数据虚拟化、跨语言桥接、AI 原生组件族做成独立品类并输出规范（`prescript/` 已起步）。
5. **P2 · 治理链产品化**：`parity/baseline.json` 棘轮基线（覆盖率只升不降）、站点 parity dashboard、cadence 自动周巡。
6. **P2 · 清偿既有欠账**：九类升格 URI（major）、`NovaLoadingBar` qrc 缺陷、全库 SIGSEGV 根治、升 pin。

## 6. 验收口径与法源链纪律

每个方向落地必须齐备：**唯一手写法源 → 生成器 → 生成物 → 视图 → `--check` 幂等 → 门禁全绿 → 六处账本落账**。
沿用 T38 已验证的做法：数值由矩阵 / 冻结面现读，禁硬编码；历史基线归档到 `parity/archive/`，
计划可逐字段复现；旧指纹 / 旧史料一律不回改、加注现行映射。

## 7. 边界与史料

- 本立项**不动任何 QML / `api/` / 版本号 / 发布**；`1.12.0` 与 `bcfe4b9e5ea3e2c8` 保持现行。
- 同轮 `nova-book` T40（书号日期制归一 + 四封皮轮播）属另一项目，见其 `PROMPT.md`，不并入本立项范围。
- 既有 T37、T38 报告均为史料，按「史料不圆场」保留，不回改。

> **🆕 T47 现行映射（2026-11-30 · CSA 明示放行 T45-B/T46-B 重签，上段原文为 T40 时点史料、逐字保留不回改）**：CSA 明示「T47、T45-B/T46-B 重签放行，CARF→C」，授权本立项在 T47-A 阶段突破上段「不动 QML/api/版本号」边界——执行 additive 公共成员注入（T45 51 项 + T46 15 variant，共 66 项；19 个 NEW_* 无 Qt Quick 对等形态如实 DEFERRED）与 `1.12.0→1.13.0` minor 重签。上段「本立项不动 QML/api/版本号」自 T47 起失效，仅作 T40~T46 时点史料；现行冻结面以 `api/nova-api-1.13.0.json` 与 `governance_rules.json::frozen_anchors` 为准。**发布仍归 CSA，重签不等于发布**。法源链 `parity/t47_inject_rules.json` → `gen_t47_inject.py` → `t47_inject_plan.json` + `reports/T47_INJECT.md` → `check_t47_inject.py` + `test_t47_inject.py`。

> **🆕 T49 现行映射（2026-11-30 · CSA 明示「8 项都按小诺建议来，进 A 阶段」，上两段原文逐字保留不回改）**：CSA 立项 **T49**，范围 = `parity/t47_inject_plan.json::deferred` 中 8 个 `NEW_COMPONENT`（`QKnob`/`QLinearProgress`/`QPageScroller`/`QPageSticky`/`QRating`/`QRouteTab`/`QSlideTransition`/`QSplitter`，对应上一轮清单人工序号 10–17），全部进 `Nova.Controls`（93→101），一次性 `1.13.0→1.14.0` minor 重签。授权本立项在 A 阶段**新建 8 个 QML 类型**，突破上段「本立项不动 QML/api/版本号」边界（同 T47 口径）；构想与逐项映射见 `proposals/SPEC_T49_NEW_COMPONENT_BATCH_CONCEIVE.md`。8 项 CSA 拍板全部按建议执行：版本 `1.14.0` / 全进 Controls / RouteTab `route·exact` 留作匹配字段 + `replace` 落 PLATFORM / SlideTransition 薄壳照做 / Rating 用 `Slider` 角色 / 8 新类型纳入 Usage 域 / 8 项 PLATFORM 收 + 标注 + 状态镜像 / 不搭车其余 11 项。**发布仍归 CSA，重签不等于发布**。

---
*法源：`docs/SESSION_HANDOFF.md` T40 段 · `parity/*.json` · `api/nova-api-1.12.0.json`。零发布。*
