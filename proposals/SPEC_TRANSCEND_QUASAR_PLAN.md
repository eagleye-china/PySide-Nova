# 超越 Quasar · 改法方案（提案稿）

> **提案稿 · 编制 2026-11-30 05:06 · 状态：待 CSA 拍板范围与排期**
> 定位：把 `docs/TRANSCEND_QUASAR.md` 的六条方向，翻译成「唯一手写法源 → 生成器 → 生成物 → 视图 → `--check` → 门禁 → 六处账本」的可执行改法。
> **本轮只出方案**：零 QML / 零 `api/` / 零版本 / 零重签 / 零发布；不改章程（方向法源），与章程冲突时以章程为准。
> 关系声明：Inspired by Quasar (MIT)，Public API metadata + release notes only，无源码复用 / 无 fork/port 血缘，见 `docs/QUASAR_ACKNOWLEDGEMENT.md`。

---

## 0. 结论先行

**不该继续堆能力位，该把「名称机检」升级成「行为固化」双指标**——而且大部分出口已经现成，不必另造轮子。

| 问题 | 回答 | 依据 |
|---|---|---|
| 超越下一步做什么 | 从 56.88% 名称机检，走到可机检的**行为固化率**；两者并列对外，永不单列漂亮数字 | 章程 §2 落差 + §3 红线① |
| 179 个能力位都要实现吗 | **不是**。只有 `CAPABILITY 102` 该接真实行为；`INTEGRATION 20` 接宿主组合、`PLATFORM 13` / `DOC_NOTE 44` 保持标注位且**不计入行为分母** | `usage_polish_rules.json::honesty_boundary` 第 2~4 条 |
| 行为率用什么机检 | 按章程 §3 红线①**独立设立** `behavior_frozen`（能力位维度）；API 成员维度沿用既有 `matrix.json::coverage.test_frozen`（现 2.62%）。**三指标并列、各自带口径、禁止混算** | `gen_parity_matrix.py::bound_tests()` / `scan_test_ids()` |
| 会不会一开工就重签 | **不会**。只改 QML 实现体、不新增公共成员 → `fingerprint()` 含 `types[].file` 不含文件体 → 147 零漂移、零升版 | 工作区冻结面铁律 |
| 最小验证切片 | `NovaInput` 的 5 个 Design 配置位（filled / outlined / standout / borderless / squareBorders）端到端样板 | 纯 CAPABILITY、视觉语义明确、可挂既有视觉回归 |

**可行性判定：高。** 所需五个组件里四个已在盘且门禁全绿（`tests/*.py` 20+ 测试、`check_visual.py` 视觉基线、`scope.json::test_bindings`、`gen_parity_matrix.py::test_frozen`）；只缺一层「能力位 ↔ 行为断言」的法源与生成器。

---

## 1. 诚实基线（逐条带法源，禁虚报）

| 指标 | 实测 | 法源 |
|---|---|---|
| 冻结面 | `1.12.0` / 147 类型 / `bcfe4b9e5ea3e2c8` | `api/nova-api-1.12.0.json` |
| Usage 名称机检 | COVERED 430 / REVIEW 326 / NO_COUNTERPART 185；**56.88%**（941 单元守恒） | `parity/usage_matrix.json`（`a54d2e83ec731b79`） |
| 真缺口 | 1 单元 / 1 类型（`NovaBtnDropdown \| Other`，无能力词如实登记） | `parity/usage_gaps.json`（`2a8dd649f6c47ba8`） |
| T38 能力位 | 58 类型 / 179 注入属性：`CAPABILITY 102 · INTEGRATION 20 · PLATFORM 13 · DOC_NOTE 44` | `parity/usage_polish_plan.json`（`5bf47a54fdad2434`） |
| 五态 | ALIGNED 45 / GAP 856 / MAPPED 814 / N/A 217；零悬空 100% | `parity/matrix.json`（`14fdbe6517577af9`） |
| **机检固化（API 成员维度）** | `test_frozen` **2.62%**（P0 集 8.04%）；`explainable` 55.69% / `literal` 2.62% | 同上 `summary.coverage` / `summary.p0.coverage` |
| P0 欠账 | 12 配对 / 613 项 / **265 GAP**（`reason_code` 全为 `NO_MEMBER`） | 同上 `p0_gaps` |

**落差实证（不是推断）**：`src/pyside_nova/qml/Nova/Controls/NovaInput.qml` 第 14~48 行——`filledMode` / `outlinedMode` / `standoutMode` / `borderlessMode` / `squareBorders` 均为 `property bool ...: false`，`t38CapsNovaInput` 只是只读汇总每个位；**没有任何渲染 / 交互接线**。即「可配置、可观测，不可见」。`usage_matrix.json` 的官方 note 已写明这是名称机检命中、非像素级复刻。

**可直接复用的基础设施（不重复造轮子）**：
- `gen_parity_matrix.py::bound_tests()` → `scope.json::test_bindings[nova][facet][name]` → `test_ids`；`scan_test_ids()` 校验 `tests/*.py` 里 `def test_*` 真实存在，悬空直接 `raise ValueError`（法源链自带闭环）。绑定成立的项判 `ALIGNED` → `test_frozen` 上升。
- `check_visual.py` 视觉回归：明/暗 × 5 断点 × 24 页，单通道差 >8、占比 >0.2% 判失败；`--update` 重建 `tests/baselines/visual/`。
- `check_all.py` 8 道门禁 / `static`·`dynamic`·`supply`·`all` 四档；新增门建议挂 `dynamic`，不动 static 3/3 口径。
- 坑位纪律：42 pytest 常驻单引擎、49 全库 pytest SIGSEGV（口径 = 静态 + 子集）、`check_visual.py` 独立进程创建组件确定性 SIGSEGV → **行为机检必须走 pytest 承载 + 子集运行**，不进全库默认。

> **口径辨析（本方案的关键分界）**：`test_frozen` 的分母是上游 156 条 × facet 成员项（1932 展开项），属 **API 成员维度**；T38 的 179 位来自 **Usage 用法单元**维度。两者命名空间不同，禁止把能力位塞进 `test_bindings` 充数，也禁止用 `test_frozen` 冒充行为固化率。

---

## 2. 改法总纲：一条判据、两条轨道、三个不变量

### 2.1 「行为固化」五要件（缺一不可，机检判定）

一个能力位计入行为覆盖，必须同时满足：

1. **真实生效**：QML 内该位接到渲染 / 交互 / 状态逻辑，而非仅声明与镜像；
2. **行为断言**：存在对应的 `def test_*`，验证「置位 → 可观测结果」（属性翻转 + 视觉 / 交互差异之一）；
3. **测试真实存在**：`scan_test_ids()` 可扫到，绑定不悬空；
4. **幂等可复跑**：`--check` 通过，视觉基线可复现；
5. **计入独立指标**：写进 `behavior_matrix`，**不回写** `usage_matrix.json` 的 COVERED。

### 2.2 两条轨道（并列、不互相驱动）

| 轨道 | 对象 | 唯一手写法源 | 生成器 → 生成物 → 视图 | 出口指标 | 终点 |
|---|---|---|---|---|---|
| **A · 能力位行为化** | T38 的 179 位，分层后 `CAPABILITY 102` 进场 | `parity/behavior_binding_rules.json`（新建） | `scripts/gen_behavior_matrix.py`（新建） → `parity/behavior_matrix.json` + `reports/BEHAVIOR_MATRIX.md` | **`behavior_frozen`**（新，章程 §3 红线① 要求） | 102/102 行为固化或如实标为例外 |
| **B · D1 收口** | `matrix.json` 265 个 P0 `NO_MEMBER` | `parity/scope.json`（既有手写法源，逐条判定增补 `alias_map` / `test_bindings`） | 既有 `scripts/gen_parity_matrix.py` → `parity/matrix.json` + `docs/PARITY_MATRIX.md` | **`test_frozen`**（既有，2.62% → P0 100%） | 适用域内 P0 100% 机检固化 |

- A 轨不碰 `gen_parity_matrix.py`、不碰 `scope.json`，避免不必要的生成器改动；B 轨完全复用既有链。
- 交集（部分能力位同时落在 P0 API 成员上）逐条登记、双指标各记一次、**不重复计数**。
- 三个指标并列对外：**名称机检 56.88%** / **行为固化 X%（能力位维度）** / **机检固化 Y%（API 成员维度）**，各自带口径说明。

### 2.3 三个不变量

- **名称机检 56.88% 不动**：改实现体不改属性名，`usage_matrix.json` 判定不变；该值作为历史基线入棘轮。
- **覆盖率只升不降**：章程 §3 红线②，见 §5 棘轮机检。
- **零重签约束**：行为化以「接线既有能力位」为界，不新增公共成员；若确需新增信号 / 方法 / 属性 → 按宪法 additive 升 minor 重签（独立议题、CSA 明示），不搭车。

---

## 3. 第一步（MVP）逐文件改法

以 `NovaInput` 的 5 个 Design 位为样板，一次跑通全链，再决定要不要铺开。

| # | 层 | 文件 | 改法 |
|---|---|---|---|
| 1 | 唯一手写法源 | `parity/behavior_binding_rules.json`（新建） | 定义 `disposition` 白名单（CAPABILITY 进场 / INTEGRATION 宿主接线 / PLATFORM·DOC_NOTE 标注且不计分母）、五要件判定、例外登记格式、`honesty_boundary`、命名与红线 |
| 2 | 生成器 | `scripts/gen_behavior_matrix.py`（新建） | 读 `usage_polish_plan.json` + 法源 + `tests/*.py` 实扫 → `parity/behavior_matrix.json` + `reports/BEHAVIOR_MATRIX.md`；`--check` 四重校验（法源签名 / plan 签名 `5bf47a54fdad2434` / QML 接线存在 / test 真实存在） |
| 3 | QML 接线 | `NovaInput.qml` 等（改实现体，**零新增公共成员**） | 5 个 bool 接到 background 描边 / 填充 / 圆角；`t38CapsNovaInput` 保持只读镜像不变；注入块边界不回改 |
| 4 | 行为机检 | `tests/test_usage_behavior.py`（新建） | 5 个 `test_*`，pytest 承载；属性翻转 + 视觉 / 交互断言；**子集运行**，不进全库默认（坑位 49） |
| 5 | 视觉基线 | `tests/baselines/visual/`（按需 `--update`） | 优先复用现有画廊页 + 参数化变体，不新增 24 页基线 |
| 6 | 门禁 | `scripts/check_behavior_binding.py`（新建） | 挂 `check_all.py --tier dynamic`（static 3/3 口径不动）；校验悬空、倒退、虚报、三指标并列 |
| 7 | 账本 | 六处 | 生成源 `SESSION_HANDOFF.md` → `gen_prompt.py` 重生成 `PROMPT.md` → 根 `PROMPT.md` / `NOVA_WORKSPACE.md` / `MEMORY.md` / 当日日志 |

**MVP 验收（如实，不虚报）**：`behavior_matrix` 中 5/5 `behavior_frozen`；若 5 个位与 P0 API 成员有交集，`test_frozen` 出现对应增量，否则如实登记零增量；147 类型 / `bcfe4b9e5ea3e2c8` 零漂移；全 `--check` + static 3/3 + dynamic 子集全绿；零发布。

---

## 4. 分期与排期建议（待 CSA 拍板）

| 阶段 | 范围 | 交付 | 升版 / 重签 | 建议编号 |
|---|---|---|---|---|
| S0 | 改法方案（本轮） | 本提案 | 否 | **不占 T 编号** |
| S1 | MVP 样板 `NovaInput` 5 位 | 全链法源 + 生成器 + 5 测试 + 首个真实行为率 | 否（零新增公共成员） | T41 |
| S2 | `CAPABILITY 102` 分批铺开（每批 10~15 类型） | 逐批 qmllint + 视觉基线 + `--check` | 否（同上） | T42~ |
| S3 | D1 收口：265 `NO_MEMBER` 逐条判定 | `parity/d1_adjudication.json` + 视图；P0 `test_frozen` 100% | 视判定结果，若需补实现则触发 additive → 独立议题 | T4x |
| S4 | 治理产品化：棘轮基线 + parity dashboard + cadence 周巡 | `parity/baseline.json` + `check_coverage_ratchet.py` 纳入门禁 | 否 | T4x |
| 独立议题 | 九类升格 URI（major）/ 全库 SIGSEGV 根治 / 升 pin 到 observed `2.36.0` / `NovaLoadingBar` qrc 缺陷 | 各自专项 | 是（major / pin） | CSA 单列 |

> 排期只给顺序与依赖，不给工期估算；S1 未通过全链验证前不启动 S2。

---

## 5. 验收口径与三条红线机检

| 红线 | 机检落地 |
|---|---|
| ① 名称覆盖 ≠ 行为覆盖 | `reports/BEHAVIOR_MATRIX.md` 头部强制并列三指标（名称机检 / 行为固化 / 机检固化）及各自定义；`check_behavior_binding.py` 发现单独出现名称率即 FAIL |
| ② 覆盖率只升不降 | `parity/baseline.json` 棘轮基线 + `check_coverage_ratchet.py`：任何生成器重跑后的 `test_frozen` / `behavior_frozen` 低于归档基线即 FAIL；历史基线归档 `parity/archive/`（沿用 T38 做法） |
| ③ 史料不圆场 / 账实校准 / 零残影 / 法源链不悬空 | 生成物禁手改、签名锁定、四重 `--check`；旧指纹 `9966483dda5a53c4` 与 T37/T38 视图一律不回改、加注现行映射；发布归 CSA |

**每个方向落地必须齐备**：唯一手写法源 → 生成器 → 生成物 → 视图 → `--check` 幂等 → 门禁全绿 → 六处账本落账（章程 §6）。数值一律从矩阵 / 冻结面现读，禁硬编码。

---

## 6. 边界与明确不改清单

- **本轮（提案）**：零 QML / 零 `api/` / 零版本号 / 零重签 / 零发布；`1.12.0` 与 `bcfe4b9e5ea3e2c8` 保持现行；四仓 HEAD 未动。
- **下一阶段（拍板后）**：只改 QML 实现体 + 新增 `tests/` / `parity/` / `scripts/` / `reports/`；**不新增公共成员**即零重签；如触发 additive 则单独请示。
- 不改：`usage_matrix.json` 的判定口径与 56.88% 名称率、`api/nova-api-1.12.0.json`、T37/T38 史料、既有 24 页视觉基线（优先参数化复用）、`nova-book` 项目（T40 属另一主线）。
- 不虚报：`PLATFORM 13` / `DOC_NOTE 44` / `INTEGRATION 20` 保持标注位，**不硬做成行为、不计入行为分母**；`TRUE_GAP_CANDIDATE` 的 1 个未落地项如实登记，不补编能力词。
- mkdocs：视图放 `reports/`，不进 `docs/`，nav 外 INFO 页数保持 4 页，账本门禁口径不变。

---

## 7. 待 CSA 拍板的四个决策点

| # | 决策点 | 建议（可改） |
|---|---|---|
| D1 | MVP 样板选哪个组件族 | `NovaInput` 的 5 个 Design 位（纯 CAPABILITY、视觉语义明确、可挂既有视觉回归） |
| D2 | `CAPABILITY 102` 是否全量铺开 | 分批（每批 10~15 类型），逐批门禁，避免一次性大面积 QML 改动 |
| D3 | 行为机检承载 | pytest 子集 + 既有视觉基线；**不新建 GUI / 不引入新依赖**（避开坑位 42/49） |
| D4 | 排期与编号 | S1 通过后才启 S2；本提案不占 T 编号，首个执行批次占 T41 |

---

## 8. 法源与账本

- 方向法源：`docs/TRANSCEND_QUASAR.md`（本提案不修改）。
- 数据法源：`api/nova-api-1.12.0.json` · `parity/usage_polish_plan.json`（`5bf47a54fdad2434`）· `parity/usage_matrix.json`（`a54d2e83ec731b79`）· `parity/usage_gaps.json`（`2a8dd649f6c47ba8`）· `parity/matrix.json`（`14fdbe6517577af9`）· `parity/usage_polish_rules.json` · `parity/scope.json`。
- 代码法源：`scripts/gen_parity_matrix.py::bound_tests / scan_test_ids` · `scripts/check_visual.py` · `scripts/check_all.py::TIER_KEYS` · `src/pyside_nova/qml/Nova/Controls/NovaInput.qml` T38 注入块。
- 账本：`SESSION_HANDOFF.md` T40 段 → `PROMPT.md` → 根 `PROMPT.md` / `NOVA_WORKSPACE.md` / `MEMORY.md` / `.workbuddy/memory/2026-11-30.md`。
- **状态**：待 CSA 拍板范围与排期；活跃主线仍为「超越 Quasar（已立项、方案已出、未开工）」· 待办池 0 项 · 下一个 T41 · 零发布。

---

*提案稿，未经拍板不执行；与章程冲突以章程为准。*

---

## 9. 状态校准（2026-11-30 05:33 · T41 后；上文为 05:06 编制时史料，不回改）

- **D1 已拍板**：CSA「D1 就按 NovaInput 那 5 个 Design 位来」→ **S1-MVP 已完现（T41）**，见 `docs/SESSION_HANDOFF.md` T41 段、`reports/BEHAVIOR_MATRIX.md`、`parity/behavior_matrix.json`（签名 `7b64c2a166d9ecda…`）。
- **D2 仍未拍板**：`CAPABILITY 102` 全量铺开属 S2，未启动；§7 中该决策点继续有效，S1 全链通过后才启 S2。
- **D3 / D4 按建议值执行于 S1**：pytest 子集（子进程单引擎探针）+ 既有视觉基线、零新依赖；S1 占 T41，首个执行批次编号已兑现。
- 三指标实绩：名称机检 56.88%（不动）/ 行为固化 **5/5 = 100%**（进场 5 位 MVP 切片分母，全局 102 未完现）/ 机检固化 2.62%（零增量）。`filledMode` 与默认态重合无像素差，按 `STATE_INVARIANT` 如实登记，严格视觉差异口径 4/5。
- 上文「状态：待 CSA 拍板范围与排期」「未经拍板不执行」等表述为编制时状态，按「史料不圆场」逐字保留、不回改；现行状态以 `SESSION_HANDOFF.md` T41 段为准。

---

## 10. 状态校准（2026-11-30 06:10 · T42 / S2-FULL 后；§9 及上文为更早期时点史料，逐字不回改）

- **D2 已拍板**：CSA「S1 完成后，完现 S2，一气呵成🤝」= CAPABILITY 102 全量铺开、**取消 §4 的分批建议**（每批 10~15 类型），一次做完；占 **T42**，见 `docs/SESSION_HANDOFF.md` T42 段。
- **S2 完现的诚实形态 = §2.2 A 轨终点原文「102/102 行为固化或如实标为例外」**：全量 102 位逐位可机检判定（可解释 100%、零悬空）+ 可固化域 6/6 真实固化 + 96 位带 reason_code/evidence 如实例外。
- **实证推翻 §1 的乐观假设**：§1 推断「CAPABILITY 102 该接真实行为」，但全量属性池实扫表明只有 **6 位**能零新增公共成员地接到既有可写属性（S1 五位 + `loadingState→loading`），其余 96 位在组件里根本没有对应既有渲染/状态属性——这些 T38 位多由 Quasar 用法标题生成，不是布尔开关。据此**不硬做成假行为凑 102/102**（红线① 禁虚报），改为逐位判定 + 例外如实登记。
- **四指标并列（§2.3 的「三指标」随 S2 扩展为四指标）**：名称机检 56.88% / 行为固化全局 6/102=5.88% / 行为固化适用域 6/6=100% / 全量可解释 102/102=100%，另列机检固化 2.62%；口径不同禁止混算、禁止单列漂亮数字。
- **§5 红线②「覆盖率只升不降」按集合单调实现**：S1 的 5 位 FROZEN 集合 ⊆ S2 的 6 位；数值口径由切片 5 切全局 102 属口径变更、如实校准，不构成倒退。
- **§4 分期余项状态**：S3（D1 收口 265 `NO_MEMBER`）**未启动**；S4（治理产品化）未启动；独立议题（major 升 URI / SIGSEGV 根治 / 升 pin / qrc 缺陷）不变。为 96 位 `NO_RENDER_TARGET` 新增渲染实现会触发 additive 重签，属独立议题、须 CSA 明示。
- §9「D2 仍未拍板」「现行状态以 T41 段为准」等表述为 05:33 时点状态，按「史料不圆场」逐字保留、不回改；**现行状态以 `SESSION_HANDOFF.md` T42 段为准**。

---

## 11. 状态校准（2026-11-30 07:01 · T43 / S3 D1 收口后；§10 及上文为更早期时点史料，逐字不回改）

- **S3 已开工并完现**：CSA「S3 先做，把 265 个 NO_MEMBER 收口」= §2.2 B 轨 / §4 S3 正式执行，占 **T43**；对象 `parity/matrix.json::p0_gaps` 265 个 P0 `NO_MEMBER`（签名 `14fdbe6517577af9…`）。见 `docs/SESSION_HANDOFF.md` T43 段。
- **§2.2 B / §4 S3 原终点「P0 机检固化 100%」经实证不成立**：`gen_parity_matrix.py::nova_member_sets` 只取配对类型自身成员、未展开 QML 基类链，致 64 项误判（`NovaInput` / `NovaSelect` 继承 `NovaField` 的属性真机可读）。全量逐条判定结果：`SEMANTIC_EQUIVALENT 64`（`BASE_CHAIN_MEMBER`）/ `FRAMEWORK_EXEMPT 41`（`QML_NO_DOM_CSS 4 · VUE_ONLY 33 · WEB_PLATFORM 4`）/ `TRUE_GAP 160`（`NO_MEMBER`）。让真缺失 ALIGNED 须新增公共成员 + 真实测试 → additive 重签（独立议题、须 CSA 明示）。据此**不把 160 项硬做成 ALIGNED 凑 P0 100%**（与 §2.2 A 轨终点「102/102 行为固化或如实标为例外」同构）。
- **S3 完现的诚实形态**：**全量 265 项逐条可机检判定（可解释 100%、零悬空）+ 三类 verdict 带 `reason_code` / evidence 如实登记**；`parity/d1_adjudication_rules.json`（唯一手写法源，schema `nova-d1-adjudication/1`）→ `scripts/gen_d1_adjudication.py`（`--dry-run / --apply / --check` 五重）→ `parity/d1_adjudication.json`（`01795ec353dbd985…`）+ `reports/D1_ADJUDICATION.md`（362 行全量零节选）+ `parity/archive/d1-adjudication-baseline-t43.json` → `scripts/check_d1_adjudication.py`（21 项挂 dynamic）→ `tests/test_d1_adjudication.py`（6 tests）。
- **零回写边界**：不修改 `scope.json` / `matrix.json` / `gen_parity_matrix.py` / `PARITY_MATRIX.md` / `breadth.json`（否则 1932 项重算 + 签名漂移 + 连锁 9 处下游、动摇 T31/T37/T38 基线）；由生成器产出 `scope_patch_proposal`，状态 `proposed_not_applied`（64 项继承修正候选 + 41 项 `na_patterns` 精确候选）。
- **§2.3 指标随 S3 扩展为五指标并列**：**D1 收口可解释 265/265 = 100%**（新增）/ 名称机检 56.88% / 行为固化全局 6/102=5.88%（适用域 6/6=100%、全量可解释 102/102=100%）/ 机检固化 2.62% / P0 机检固化 8.04%；后四者零增量如实登记、`test_frozen_delta = 0`。口径不同禁止混算、禁止单列漂亮数字。
- **门禁与零发布**：13 个 `gen_*.py --check` 全 0 · static 3/3 · qmllint 571 warning / 0 error · API/Parity/ParityOps/烙印全 0 · mkdocs strict EXIT=0 · `check_d1_adjudication` 21/21 · pytest 6 passed · 新增 ruff 全净；dynamic perf / visual 为既有坑位 49（可逆对照实验确证与 `d1` 门无关）。`1.12.0` / 147 / `bcfe4b9e5ea3e2c8` 零漂移、零 QML / 零 `api/` / 零重签 / 零发布、四仓 HEAD 未动；投影指纹 `ace8cf1de7a8`。
- **§4 分期余项状态**：S1（T41）+ S2（T42）+ **S3（T43）已完现**；S4（治理产品化）未启动。为 160 项 `TRUE_GAP` 补公共成员、为 96 位 `NO_RENDER_TARGET` 新增渲染实现均会触发 additive 重签，属独立议题、须 CSA 明示。独立议题（major 升 URI / SIGSEGV 根治 / 升 pin / qrc 缺陷）不变。
- §10「S3 未启动」「现行状态以 T42 段为准」等表述为 06:10 时点状态，按「史料不圆场」逐字保留、不回改；**现行状态以 `SESSION_HANDOFF.md` T43 段为准**。

---

## 12. 状态校准（2026-11-30 08:07 · T44 / S4 治理链产品化后；§11 及上文为更早期时点史料，逐字不回改）

- **S4 已开工并完现**：CSA「S4 先做，把治理产品化补上」= 章程 §5 P2 / §4 S4（棘轮基线 + parity dashboard + cadence 周巡）/ §5 红线②（`check_coverage_ratchet.py` 纳入门禁）正式执行，占 **T44**；见 `docs/SESSION_HANDOFF.md` T44 段。**S1（T41）+ S2（T42）+ S3（T43）+ S4（T44）至此全部完现**。
- **§4 S4 交付已落地（原表「`parity/baseline.json` + `check_coverage_ratchet.py` 纳入门禁」兑现并扩展）**：唯一手写法源 `parity/governance_rules.json`（schema `nova-governance-rules/1`，19 数值 + 1 集合指标逐项 source/path/direction/dimension、3 冻结面 + 6 签名 exact、4 份 history_refs、cadence 清单、诚实边界、法源内禁写指标数值）→ `scripts/gen_governance_baseline.py`（`--dry-run / --apply / --check` 五重）→ `parity/baseline.json`（签名 `fb7aa53a0a4c6855…`）+ `parity/archive/governance-baseline-t44.json`（**首轮写入后不回改的棘轮基线本体**）+ `reports/GOVERNANCE_DASHBOARD.md`（全指标并列）+ `reports/parity_dashboard.html`（**站点 parity dashboard**，零外部依赖单页、放 `reports/` 不进 mkdocs nav）→ `scripts/check_coverage_ratchet.py`（**80 项**，挂 `check_all.py --tier dynamic`，static 3/3 不动）→ `tests/test_governance_baseline.py`（9 tests）→ `scripts/run_governance_cadence.py`（**cadence 自动周巡**的一键离线编排）+ `reports/CADENCE_REPORT.md` / `cadence_report.json`。
- **§5 红线②「覆盖率只升不降」机检落地**：**双层棘轮**——archive 基线本体固定不回改，`baseline.json` 每次从现盘 JSON path 重算 current；门禁**独立现读**现盘矩阵、不信任快照 current。29 项 = 19 数值 + 1 集合 + 3 冻结面 + 6 签名，**29/29 PASS**；门禁 80/80。四方向 `monotone_non_decreasing` / `monotone_non_increasing` / `exact` / `set_monotonic`；口径变更须登记 calibration 并经 CSA 明示，禁止为凑绿改方向 / 删指标。
- **§4 S4「cadence 周巡」的诚实形态（尊重 `upstream/cadence.json`）**：D3 法源明定「本轮不创建任何定时自动化任务 / 不挂 static / 周期自动化属 P3 须 CSA 单独授权」，故周巡做成**可一键执行的产品、不是调度器**：不建 automation、不写 crontab / 系统定时任务、不改 cadence 法源、不升 pin、不联网、不发布。实跑 **rc=0 · 10/10 档 · 23 条命令 · 11.96s**；已知欠账 `D4`（observed 2.36.0 / pinned 2.35.5）· `TRUE_GAP_160` · `NO_RENDER_TARGET_91` 登记 `DEFERRED`，不计 FAIL、不自动清偿。
- **§2.3 指标口径不变、S4 零增量**：五指标（名称机检 56.88% / 行为固化全局 6/102=5.88%·适用域 6/6=100%·全量可解释 102/102=100% / 机检固化 2.62% / P0 机检固化 8.04% / D1 可解释 265/265=100%）**全部零增量如实登记**；S4 是治理产品化、**不是覆盖率提升**，基线取首轮现读值，禁止把棘轮 29/29 冒充行为覆盖提升。红线① 名称覆盖 ≠ 行为覆盖继续生效。
- **门禁与零发布**：14 个 `gen_*.py --check` 全 0 · static 3/3 · qmllint 571 warning / 0 error · API/Parity/ParityOps/烙印全 0 · mkdocs strict EXIT=0 · `check_coverage_ratchet` 80/80 · pytest 9 passed（+ 行为 6 / D1 6 回归）· 新增 ruff 全净；dynamic perf / visual 为既有坑位 49（可逆对照实验确证与 `ratchet` 门无关）。`1.12.0` / 147 / `bcfe4b9e5ea3e2c8` 零漂移、零 QML / 零 `api/` / 零重签 / 零发布、四仓 HEAD 未动；投影指纹 `0edc36307a3e`。
- **§4 分期余项状态**：S1~S4 全部完现；独立议题（为 160 项 `TRUE_GAP` 补公共成员 / 为 96 位 `NO_RENDER_TARGET` 新增渲染实现 → additive 重签；九类升格 URI（major）；全库 SIGSEGV 根治；升 pin；站点 dashboard 上线）均须 CSA 明示、不搭车。§11「S4 未启动」「现行状态以 T43 段为准」等表述为 07:01 时点状态，按「史料不圆场」逐字保留、不回改；**现行状态以 `SESSION_HANDOFF.md` T44 段为准**（T45 后改以 T45 段为准）。

## 13. 状态校准（2026-11-30 09:xx · T45 / S5 补成员可补域判定后；§12 及上文为更早期时点史料，逐字不回改）

- **T45 已开工并完现（法源层）**：CSA「T45 先补成员，96 位 `NO_RENDER_TARGET` 先列出来」+ 范围确认选「完整重签」= §12 所列独立议题「为 160 项 `TRUE_GAP` 补公共成员」正式执行，占 **T45**；见 `docs/SESSION_HANDOFF.md` T45 段。**S1（T41）+ S2（T42）+ S3（T43）+ S4（T44）+ T45 法源层全部完现**。
- **§12「独立议题 → additive 重签」的诚实校准（本提案最关键的一次账实校准）**：T43 判定的 160 项 `TRUE_GAP` 是 `gen_parity_matrix.py::classify_item()` 按 `norm(camel(name))` 对配对类型自身 + 基类链成员池的**名称级**未命中，**不等于功能缺失**。零改动实证勘察发现四项拍板时未知的事实：① Quasar 的 props / slots / events / methods 是 Vue 组件实例 API 形态，Qt Quick 用属性绑定 / delegate / model / signal 承接（范式差异）；② 目标名按 `check_api_freeze.py` 权威口径（按 root 类型）撞 QML 内建 **8 项**（`height`×1 / `focus`×7）、跨 facet 同名 **6 组 12 项**（QML 不允许 signal 与 function 同名）；③ 硬补 160 个同名公共成员会产出无 emit 点 / 无实现 / 无 Loader 的空壳，**重蹈 T38「名称覆盖 ≠ 行为覆盖」**，违反 §3 红线①与章程 §3 红线②；④ additive 重签必然触发**全库级联重算**（`gen_parity_matrix.py` 自动探测最新冻结面 → `matrix.json` 1932 项重算、签名漂移 → 15 生成器 / 8 手写版本链 / 6 exact 锚 / 4 归档基线 / 章程 §7 边界），与 S3 / S4 零回写边界正面冲突。按「账实不符必校准」，本轮先落**零改动、可逆、可机检的法源层 + 全量清单 + 可执行注入计划**；**T45-B（级联重签执行层）待 CSA 对 `resign_chain` 明示放行**，放行前不注入任何 QML、不升 `1.13.0`、不重签。
- **§12「96 位 NO_RENDER_TARGET」口径校准**：按现盘 `behavior_matrix.json::rows` 逐位 verdict 如实拆为 **严格 `NO_RENDER_TARGET` 91 位 + 其它 5 位**（`DEFAULT_ALIAS 1 / TYPE_MISMATCH 1 / COINCIDENTAL_SUBSTRING 2 / READONLY_TARGET 1`），**96 位全量零节选列出**（`reports/T45_MEMBERS.md` §1.1），不合并、不改名、不省略；本轮只列出、不实现渲染。
- **交付链**：唯一手写法源 `parity/t45_member_rules.json`（schema `nova-t45-members/1`；六类 verdict V1~V6 / 命名红线 / QML 内建保留表 / Vue→Qt 范式 / `hit_rule` / 注入契约 / 级联清册 / 诚实边界 / 零回写；**法源内禁写逐项结论与指标数值**）→ `scripts/gen_t45_members.py`（`--dry-run / --apply / --check` 五重）→ `parity/t45_members.json`（7,127 行，`0919e87453ab8a62…`）+ `reports/T45_MEMBERS.md`（473 行）+ `parity/archive/t45-members-baseline-t45.json` → `scripts/check_t45_members.py`（**58/58**，挂 `check_all.py --tier dynamic`、static 3/3 不动）→ `tests/test_t45_members.py`（**10 tests**）→ `check_all.py` 加 `Gate("t45", ...)`。
- **判定结果（守恒 160/160 · 零悬空 · 可解释 100%）**：`VUE_PARADIGM_MISMATCH 66` · `NEEDS_DESIGN 51` · `ALIAS_CANDIDATE 23`（走 `scope.json::alias_map` 零重签收口）· `CROSS_FACET_CONFLICT 12` · `QML_BUILTIN_CONFLICT 8` · **`WIRABLE_ADDITIVE = 0`**。`injection_plan.status = planned_not_applied`、`summary.resign_gate = PENDING_CSA`；注入契约明定「空 property / 空 signal / 空 function / 空 Component 一律禁止」，每成员须带真实实现 + pytest 断言。
- **§2.3 指标口径不变、T45 零增量**：五指标（名称机检 56.88% / 行为固化全局 6/102=5.88%·适用域 6/6=100%·全量可解释 102/102=100% / 机检固化 2.62% / P0 机检固化 8.04% / D1 可解释 265/265=100%）**全部零增量如实登记**；新增「T45 可补域可解释 160/160=100%」为**判定覆盖率**而非功能覆盖率，禁止把它冒充行为覆盖提升，禁止把 58/58 门禁冒充覆盖率提升。红线① 名称覆盖 ≠ 行为覆盖继续生效。
- **门禁与零发布**：15 个 `gen_*.py --check` 全 0 · static 3/3 · qmllint 571 warning / 0 error · API/Parity/ParityOps/烙印全 0 · 棘轮 80/80 · t45 58/58 · mkdocs strict EXIT=0 · pytest 31 passed · 新增 4 文件 ruff 全净；dynamic（`PYTHONPATH=src`）8 道 6 PASS / 2 FAIL（perf/visual 既有坑位 49），可逆对照实验确证与 `t45` 门无关。`1.12.0` / 147 / `bcfe4b9e5ea3e2c8` 零漂移、零 QML / 零 `api/` / 零重签 / 零发布、四仓 HEAD 未动；投影指纹 `0edc36307a3e` → `bd723d752caf`。
- **§4 分期余项状态（T45 后）**：S1~S4 全部完现、T45 法源层完现；**T45-B（additive 级联重签）待 CSA 放行**；为 96 位 `NO_RENDER_TARGET` 新增渲染实现、九类升格 URI（major）、全库 SIGSEGV 根治、升 pin、站点 dashboard 上线均须 CSA 明示、不搭车。§12「现行状态以 T44 段为准」等表述为 08:07 时点状态，按「史料不圆场」逐字保留、不回改；**现行状态以 `SESSION_HANDOFF.md` T45 段为准**。
