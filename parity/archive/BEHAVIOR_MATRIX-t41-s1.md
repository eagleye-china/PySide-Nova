# 超越 Quasar · 行为固化矩阵（S1-MVP / T41）

> 生成物，禁手改。唯一手写法源 `parity/behavior_binding_rules.json`；
> 生成器 `scripts/gen_behavior_matrix.py --apply / --check`；
> 法源链 `parity/usage_polish_plan.json`（`5bf47a54fdad2434…`）。
> 方向法源 `docs/TRANSCEND_QUASAR.md`；改法方案 `proposals/SPEC_TRANSCEND_QUASAR_PLAN.md`。

## 三指标并列（口径不同，禁止混算）

| 指标 | 值 | 维度 | 分母 | 本轮变化 |
|---|---|---|---|---|
| 名称机检 | 56.88% | Usage 用法单元 / 名称机检 | 756 适用单元（COVERED / REVIEW 判定） | 0（判定口径不动） |
| **行为固化** | **5/5 = 100.00%** | T38 能力位 / 行为固化 | **本轮进场 5 位（S1-MVP 切片；全局 CAPABILITY 102）** | +5 |
| 机检固化 | 2.62% | 上游 API 成员项 / 机检固化 | 1932 展开项（`scope.json::test_bindings`） | 0（A 轨不碰 B 轨） |

> **红线①（名称覆盖 ≠ 行为覆盖）**：名称机检是「名称可机检命中、非像素级复刻」；
> 本轮把 5 个 T38 配置位接成真实渲染行为，行为固化率**独立成指标**，
> **5/5 的分母是本轮进场的 5 位，不等于全局 102 位已完现**，也不与 `test_frozen` 混算。

## 双口径（诚实边界，禁虚报）

| 口径 | 固化 | 说明 |
|---|---|---|
| 五要件口径 · `behavior_frozen` | **5/5 = 100.00%** | 真实接线 + 行为断言 + test 实扫 + 幂等 + 独立指标 |
| 严格视觉差异口径 | **4/5 = 80.00%** | `filledMode` 与 `NovaField._style` 默认态（`filled`）重合、无像素差，按 `STATE_INVARIANT` 如实登记 |

## 逐位明细（5 位，全部由法源 + plan 推导）

| T38 位 | 标题 | 接到的基类属性 | 可观测类型 | 视觉差 | 行为断言 | test_id | 接线 | 状态 |
|---|---|---|---|---|---|---|---|---|
| `filledMode` | Filled | `filled` | STATE_INVARIANT | 否 | `filled == true` / `_style == "filled"` / `_isBoxed == true` / `_bodyColor.a > 0` | `test_filled_mode_locks_filled_state` | ✓ | FROZEN |
| `outlinedMode` | Outlined | `outlined` | STATE_DELTA | 是 | `outlined == true` / `_style == "outlined"` / `_isBoxed == true` | `test_outlined_mode_drives_outlined_style` | ✓ | FROZEN |
| `standoutMode` | Standout | `standout` | STATE_DELTA | 是 | `standout == true` / `_style == "standout"` / `_isBoxed == true` | `test_standout_mode_drives_standout_style` | ✓ | FROZEN |
| `borderlessMode` | Borderless | `borderless` | STATE_DELTA | 是 | `borderless == true` / `_style == "borderless"` / `_isBoxed == false` / `_bodyColor.a == 0` | `test_borderless_mode_drives_borderless_style` | ✓ | FROZEN |
| `squareBorders` | Square borders | `square` | STATE_DELTA | 是 | `square == true` / `_bodyRadius == 0` | `test_square_borders_drive_zero_radius` | ✓ | FROZEN |

## 例外登记（不补编、不圆场）

- `filledMode` · `DEFAULT_STATE_ALIAS` · visual_delta=false：NovaField._style 默认即 filled；此位锁定显式填充态，与默认态无像素差，如实登记、不造视觉变化

## 五要件（缺一不可，机检判定）

1. 真实生效：QML 内该位接到渲染 / 交互 / 状态逻辑，而非仅声明与镜像
2. 行为断言：存在对应 def test_*，验证置位 → 可观测结果（派生渲染状态断言，或属性翻转 + 视觉 / 交互差异）
3. 测试真实存在：tests/*.py 实扫可命中，绑定不悬空
4. 幂等可复跑：--check 通过，视觉基线可复现
5. 计入独立指标：写进 behavior_matrix，不回写 usage_matrix.json 的 COVERED

## 诚实边界

- 名称机检 56.88% ≠ 行为覆盖；三指标必须并列对外，禁止单列漂亮数字
- filledMode 与 NovaField 默认态重合、无像素差，按 STATE_INVARIANT 如实登记；严格视觉差异口径为 4/5，状态不变量口径为 5/5，两个口径同时列出
- INTEGRATION / PLATFORM / DOC_NOTE 保持标注位，不硬做成行为、不计入行为分母
- 零新增公共成员：接线只用 Binding.when 覆盖基类既有属性，不新增 property / function / signal；触发 additive 则独立请示 CSA
- 默认态零视觉变化：T38 位为 false 时 Binding.when 不生效，既有 24 页视觉基线零影响
- 本轮不回写 usage_matrix.json / matrix.json / api/；147 类型与 bcfe4b9e5ea3e2c8 零漂移、零升版、零重签、零发布

## 法源链与零重签

- 冻结面：`1.12.0` / 147 类型 / `bcfe4b9e5ea3e2c8`；本轮只改 QML 实现体（T38 注入块之外），零新增公共成员 → 零漂移、零升版、零重签。
- 法源 sha256：`43ab68801f7f35e7…`；plan 签名 `5bf47a54fdad2434…`；矩阵签名 `7b64c2a166d9ecda…`。
- `--check` 四重校验：法源 sha / plan 签名 / QML 接线 / test 实扫；另校验冻结面零漂移、产物幂等、视图全文一致。
- 本轮不回写 `usage_matrix.json` / `matrix.json` / `api/`；`scope.json` 与 `gen_parity_matrix.py` 未改动。

---

零发布 · commit / push / tag / PyPI / 站点归 CSA。D2（CAPABILITY 102 全量铺开）须 CSA 另行明示。
