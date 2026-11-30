# T47 · T45-B / T46-B additive 级联重签构想稿（CARF → C）

> 阶段：**C（Conceive · 构想）**。本文件是 T47 的构想方案，**不是执行记录**。CSA 明示「T47、T45-B/T46-B 重签放行，CARF→C」——放行的是重签这一不可逆动作的**授权**，CARF→C 要求先把方案想清楚、把级联与红线冲突摊开、把施工图与拍板点列全，经 CSA 逐阶段确认后再进入 A（实现）/ R（打磨）/ F（封版）。
>
> 法源链位置：`docs/TRANSCEND_QUASAR.md`（章程，方向法源）→ `proposals/SPEC_TRANSCEND_QUASAR_PLAN.md`（超越计划）→ `parity/t45_member_rules.json::resign_chain` + `parity/t46_belonging_rules.json::resign_chain`（重签授权链）→ **本稿（T47 构想）**。逐项结论与指标一律现读现盘，本稿不写死结论、不覆盖既有法源。
>
> 零改动声明（C 阶段）：本轮零 QML / 零 `api/` / 零版本号 / 零重签 / 零发布 / 零 `parity` 法源改动；冻结面 `1.12.0` / 147 类型 / `bcfe4b9e5ea3e2c8` 保持现行；四仓 HEAD 未动。

---

## 0. 令与定位

| 项 | 内容 |
|---|---|
| CSA 指令 | 「T47、T45-B/T46-B 重签放行，CARF→C」 |
| 拆解 | ① 立项 **T47**（编号不复用）；② 对 `t45_member_rules.json` / `t46_belonging_rules.json` 的 `resign_gate = PENDING_CSA` **明示放行**；③ 按 **CARF** 方法论推进，当前处于 **C（Conceive）** |
| 授权边界 | 放行 = 允许进入重签流程，**不等于**本轮执行重签。重签为不可逆动作（升 minor / 改冻结面 / 全库级联），须先在章程登记口径变更、经 C→A→R→F 逐阶段确认 |
| 本轮目标 | 产出可复现的重签构想方案：范围界定、红线冲突、级联清册、施工图、拍板点、验收与回退口径 |
| 本轮不做 | 不注入任何 QML 成员、不新增类型、不升 `1.13.0`、不重算冻结面、不改 exact 锚基线、不发布 |

---

## 1. 重签对象与范围界定（现盘机读，非估算）

### 1.1 T45-B —— 补成员重签（源：`parity/t45_members.json`，160 行逐项）

现盘 `rows` 160 项、`requires_additive` 分布经机读复验：`True 51 / False 109`。

| verdict | 计数 | requires_additive | 在 T47 中的处置 |
|---|---|---|---|
| `NEEDS_DESIGN` | **51** | true | **进入 additive 重签**，但须逐个设计真实实现 + pytest 断言（`WIRABLE_ADDITIVE = 0`，现盘无一可直接零空壳接线） |
| `ALIAS_CANDIDATE` | 23 | false | 走 `scope.json::alias_map` **零重签收口**，状态 `proposed_not_applied`；是否顺带收口须 CSA 拍板 |
| `VUE_PARADIGM_MISMATCH` | 66 | false | 范式差异、非功能缺失，**不可补**，如实登记 |
| `CROSS_FACET_CONFLICT` | 12 | false | 6 组 events↔methods 同名，QML 不允许共存，**硬不可补** |
| `QML_BUILTIN_CONFLICT` | 8 | false | `height`×1 / `focus`×7，撞 root 类型内建，**硬不可补** |

**T45-B 的实际 additive 面 = 51 项 `NEEDS_DESIGN`**，不是 160 项。其余 109 项要么零重签收口（23）、要么不可补（86）。禁止把 160 说成「要补 160 个成员」。

### 1.2 T46-B —— 组件级提案重签（源：`parity/t46_belonging.json`，53 行逐项）

现盘 `rows` 53 项、`requires_additive` 分布经机读复验：`True 34 / False 19`。

| proposal_kind | 计数 | 落地形态 |
|---|---|---|
| `ADD_VARIANT` | **15** | 扩 `NovaSpinner._variants` + `onPaint` 分支（15 个未实现 shape）；源码实扫现为 8 变体，22 上游命中 7、未实现 15 |
| `NEW_COMPONENT` | **13** | 新增 Controls/LayoutShell 类型；含 `QFormChildMixin`（仅 methods 的 Vue mixin）、`QUploaderAddTrigger`（空 API 触发器）、`QPageContainer`（仅 slots 容器壳）——须如实标注形态，非完整组件 |
| `NEW_SERVICE` | **4** | 新增 Services 层服务单例 |
| `NEW_BEHAVIOR` | **2** | 新增 Behaviors 层行为类型 |
| `N/A` | 19 | 语义承接 / variant 承接 / internal 元数据，**不新增** |

**T46-B 的实际 additive 面 = 34 条**，全部 `requires_additive = true`、`proposed_not_applied`。

### 1.3 合计

重签覆盖 **51（T45-B）+ 34（T46-B）= 85 项 additive 变更**。这是自 1.0.0 以来规模最大的一次冻结面变动（T38 为 179 能力属性 + 58 状态镜像，但其为一次性整批注入、无逐项设计约束）。

---

## 2. 核心红线冲突（C 阶段必须摊开，不可回避）

### 冲突一 · 章程 §7 与重签正面冲突【最高优先级】

章程 `docs/TRANSCEND_QUASAR.md §7` 逐字明定：

> 本立项**不动任何 QML / `api/` / 版本号 / 发布**；`1.12.0` 与 `bcfe4b9e5ea3e2c8` 保持现行。

`resign_chain.charter_boundary` 已预设解法：「T45-B / T46-B 若执行须在该章程登记口径变更与 CSA 授权，法源链不留悬空」。按铁律「史料不圆场」——**不能回改 §7 原文**，只能在其后追加「现行映射」注记，声明 T47 起冻结面升版授权。此项为进入 A 阶段的**前置条件**。

### 冲突二 · `NEEDS_DESIGN 51` 的「逐个设计」约束

T45 法源明定：`WIRABLE_ADDITIVE = 0`，即现盘**没有任何**可直接零空壳接线的候选。51 项每项都要：真实状态读取 / 渲染配置语义（或 emit 点 / 函数体 / Loader 位）+ 行为级机检（pytest 子进程单引擎探针，避开坑位 42/48/49）+ `hit_rule.camel/norm` 精确命名。这不是一次批量注入能完成的，是 **51 次独立设计与验收**。

### 冲突三 · exact 锚全数 FAIL

`governance_rules.json::frozen_anchors`（`freeze_file` / `version` / `types` / `fingerprint`）+ 6 份 `signature_anchors`（usage_matrix / matrix / behavior_matrix / d1_adjudication / usage_gaps / breadth）全部为 `exact` 方向——升版后**必然 FAIL**。按 `ratchet_policy.calibration_rule`：不得直接改基线，须在提案 / SESSION_HANDOFF 登记 calibration 注记、经 CSA 明示后以独立议题更新归档基线。棘轮 80/80 同步重算。

### 冲突四 · `ALIAS_CANDIDATE 23` 的归属

23 项可走 `alias_map` **零重签收口**，但 `parity/scope.json` 在 T45/T46 的 `zero_writeback` 清单内。是否纳入 T47 一并收口（改 scope.json + 重算 parity），还是维持 `proposed_not_applied` 不动——须 CSA 拍板。纳入则扩大级联面，不纳入则维持现状。

### 冲突五 · 坑位 49 限制验收口径

全库 pytest / `test_a11y.py` 单跑 SIGSEGV（Qt 6.12），dynamic 的 `perf` / `visual` 同为坑位 49。重签后验收口径只能是**静态 3/3 + 子集 pytest + 专项 `--check`**，无法用全库绿灯证明无回归——此诚实边界须在封版时保留。

---

## 3. 级联清册（现盘逐项核验结果）

### 3.1 15 个必须重跑的生成器

现盘核验：**15/15 全部存在**（`gen_api_freeze` / `gen_apidocs` / `gen_component_list` / `gen_parity_matrix` / `gen_usage_matrix` / `gen_usage_gaps` / `gen_parity_breadth` / `gen_d1_adjudication` / `gen_behavior_matrix` / `gen_governance_baseline` / `gen_usage_polish` / `gen_prompt` / `gen_upstream_baseline` / `gen_upstream_manifest` / `gen_parity_cadence`）。

> 账实差异 A：`gen_apidocs` / `gen_icons` / `gen_iconsets` / `gen_sbom` 为无 `--check` 的一次性工具脚本，本就不在周巡 G 档清单；15 个「必须重跑」与「有 `--check` 的生成器」非同一集合，施工图须区分「重跑」与「幂等自检」。

### 3.2 8 处手写版本链

现盘核验：**7/8 存在，1 处不符**。

| 文件 | 现盘 |
|---|---|
| `src/pyside_nova/__about__.py` | ✅ `__version__ = "1.12.0"`（版本唯一源，hatchling 动态读取） |
| `CHANGELOG.md` | ✅ 189,231 B |
| `README.md` / `README_zh.md` | ✅ |
| `docs/assets/brand/pyside-nova-logo-sealed.svg` | ✅ 6,128 B（刻包版本，升版必同步） |
| `docs/assets/brand/pyside-nova-logo.svg` | ❌ **不存在** |
| `docs/assets/js/nova-data.js` | ✅ 55,743 B |
| `docs/API_FREEZE.md` | ✅ 16,102 B |

> **账实差异 B（须校准）**：`resign_chain.handwritten_version_chain` 列出 `docs/assets/brand/pyside-nova-logo.svg`，但现盘**无此文件**；brand 目录实盘为 `pyside-nova-icon.svg` / `pyside-nova-logo-sealed.svg` / `-sealed-gold.svg` / `-sealed-mono.svg`。判定：该路径为法源残留的过时条目，施工图应改为现盘四件徽标；此差异须在 A 阶段校准，不得凭空新建同名文件凑数。

### 3.3 6 份 exact 锚 + frozen 锚

见「冲突三」。现盘 `frozen_anchors.versions = 1.12.0` / `types = 147` / `fingerprint = bcfe4b9e5ea3e2c8`；`signature_anchors` 6 份逐项现读复验。

### 3.4 4 份归档基线（首轮写入后不回改）

现盘核验：`governance-baseline-t44.json` / `d1-adjudication-baseline-t43.json` / `behavior-baseline-t42.json` / `behavior-baseline-t41.json` 全部存在。T45（`t45-members-baseline-t45.json`）与 T46（`t46-belonging-baseline-t46.json`）基线亦已归档。T47 新增基线须按 `calibration_rule` 另立，旧基线 exact 不回改。

### 3.5 门禁重校准（8 个）

现盘核验：`check_api_freeze` / `check_parity` / `check_parity_ops` / `check_version_imprint` / `check_coverage_ratchet` / `check_behavior_binding` / `check_d1_adjudication` / `check_all` **8/8 全部存在**。其中 `check_version_imprint`（版本烙印 4/4）与 `check_coverage_ratchet`（棘轮 80/80）为升版后确定性会 FAIL 的两道，须随 calibration 重算。

### 3.6 G 档周巡扩档（独立议题，T46 已登记）

`parity/governance_rules.json::cadence_plan.steps[G]` 仍为「14 个生成器」硬清单，T45/T46 新增生成器未登记。T47 重签会再增生成器/门禁，G 档与动态门禁清单的账实差异进一步扩大。须 CSA 明示是否扩为动态现读（本轮零回写不动 T44 法源）。

---

## 4. 建议施工图（A/R/F 阶段草案，待 CSA 逐阶段放行）

> 以下为**构想**，非执行。每阶段完成后须 CSA 确认方可进入下一阶段。

### A 阶段（Achieve · 实现）—— 建议分两批，避免一次性 85 项

**A-0 前置**：章程 §7 追加「T47 重签授权」现行映射注记（不回改原文）；登记 calibration 注记；确认升级目标 `1.13.0`（现盘未占用，`api/nova-api-1.13.0.json` 不存在）。

**A-1 T45-B 批次（51 项 `NEEDS_DESIGN`）**：
1. 逐项设计 51 个成员的真实实现（按 facet：props→状态/渲染绑定；events→emit 点；methods→函数体；slots→Loader/delegate 位）；
2. 每项配 pytest 断言（子进程单引擎探针）；
3. 注入块按 T45 法源 `injection_contract` 标记幂等替换，回滚用 `.workbuddy/archive/T45-qml-pre-inject/` 备份；
4. 冻结面重签 → `nova-api-1.13.0.json`，指纹重算。

**A-2 T46-B 批次（34 条提案）**：
1. `ADD_VARIANT 15`：扩 `_variants` + `onPaint` 分支，逐 shape 配渲染断言；
2. `NEW_COMPONENT 13` / `NEW_SERVICE 4` / `NEW_BEHAVIOR 2`：新增 QML 类型 + qmldir 登记 + a11y 契约；
3. 形态如实标注（mixin / trigger / 容器壳不伪装成完整组件）；
4. 二次重签（若 A-1 已升 1.13.0，则 A-2 合并入同一次冻结面重算，避免重复升版）。

> 建议：**A-1 与 A-2 合并为一次 `1.12.0 → 1.13.0` 重签**，减少 exact 锚与基线的校准次数；51 + 34 项一次性注入、一次性重算冻结面、一次性校准基线。

### R 阶段（Refine · 打磨）

- qmllint 0 error、warning 类别不新增（571 / 594 预算）；
- 新增 ruff 全净（存量 15 条挂账不修，CSA 拍板）；
- 逐组件 Demo / Gallery 三态图按需补齐；
- `mkdocs strict` EXIT=0；
- 可逆对照实验确证 dynamic 坑位 49 与重签无关（沿用 T42~T46 做法）。

### F 阶段（Freeze · 封版）

- 15 生成器 `--check` 全 0、static 3/3、门禁全绿（新冻结面口径）；
- 六处账本落账、投影指纹重生成；
- 四仓 HEAD 与发布边界归 CSA（重签 ≠ 发布）。

---

## 5. 需要 CSA 拍板的事项（C 阶段输出的核心决策点）

| # | 决策点 | 选项 | 小诺建议 |
|---|---|---|---|
| 1 | 章程 §7 口径变更登记方式 | A. 追加现行映射注记（史料不回改） / B. 回改原文 | **A**，符合「史料不圆场」 |
| 2 | 51 + 34 是否一次重签 | A. 合并一次 `1.13.0` / B. 分两次升版 | **A**，减少校准次数与基线漂移 |
| 3 | 版本目标 | `1.13.0`（additive minor） | **1.13.0**，现盘未占用 |
| 4 | `ALIAS_CANDIDATE 23` 是否收口 | A. 纳入 T47 改 scope.json / B. 维持 `proposed_not_applied` | **B**，与零回写边界一致；如需收口另立议题 |
| 5 | exact 锚与 4 基线的 calibration | 按 `calibration_rule` 登记注记后更新 | **照办**，须 CSA 明示后执行 |
| 6 | G 档扩档 | A. 扩为动态现读 / B. 维持 14 硬清单 | **A**（独立议题），否则 T47 门禁登记持续悬空 |
| 7 | 51 项 `NEEDS_DESIGN` 的取舍 | A. 全做 51 项 / B. 先做有明确渲染语义的子集 | 建议先由 CSA 圈定范围——这是工作量与风险的最大变量 |
| 8 | 版本链账实差异 B（不存在的 `pyside-nova-logo.svg`） | A. 改用现盘四件徽标 / B. 新建同名文件 | **A**，不凭空造文件凑数 |

---

## 6. 验收口径与回退方案

**验收口径**：静态 3/3 + 子集 pytest + 专项 `--check` 全绿；API 冻结按新版本 `1.13.0` 校验零漂移（相对新基线）；qmllint 0 error；mkdocs strict EXIT=0；新增 ruff 全净。**禁止**用全库 pytest 绿灯作为验收条件（坑位 49）。

**回退方案**：
- QML 注入前 `.workbuddy/archive/T47-qml-pre-inject/` 全量备份（沿用 T45 `injection_contract` 幂等标记）；
- `api/nova-api-1.12.0.json` 与旧指纹保留为史料，不删除；
- exact 锚旧值、4 份旧归档基线 exact 不回改；
- 若任一批次验收 FAIL，回退到批次起点（备份还原 + 冻结面回 `1.12.0`），不半途升版。

---

## 7. C 阶段结论

1. **授权已登记**：CSA 对 `resign_chain` 明示放行，T47 立项；`resign_gate` 在账本层面由 `PENDING_CSA` 转为「已放行、待 A 阶段执行」。
2. **范围已界定**：additive 面 = 51（T45-B）+ 34（T46-B）= 85 项；109 项 T45 非 additive（23 零签收口 + 86 不可补）、19 项 T46 N/A 不新增。
3. **冲突已摊开**：章程 §7 冲突、`NEEDS_DESIGN` 逐个设计约束、exact 锚全 FAIL、23 项别名归属、坑位 49 验收限制——五类冲突均有处置路径。
4. **账实差异已登记**：版本链不存在文件（差异 B）、生成器集合混同（差异 A）、G 档扩档（独立议题）——三项须在 A 阶段校准。
5. **施工图已备**：A（分 51/34 两批、建议合并一次升版）/ R / F 三阶段草案，每阶段须 CSA 确认。
6. **冻结面零漂移**：本轮 `1.12.0` / 147 / `bcfe4b9e5ea3e2c8` 保持现行，零 QML / 零 `api/` / 零版本号 / 零重签 / 零发布，四仓 HEAD 未动。

**待 CSA 明示**：是否按第 5 节建议进入 A 阶段，并对 8 项决策点（尤其第 7 项 51 项范围）给出拍板。C 阶段到此为止，不越界进入实现。
