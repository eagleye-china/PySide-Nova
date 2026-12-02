# 全生态可机检基线（L0 / L5 / L6 / Flexbox patterns）

<!-- ecosystem-signature: 0405f0d8747f3f03122c6591da3d06270ce6733ede835e20d8e7a47eec8ae1a8 -->

> **生成物 · 禁手改**：由 `scripts/gen_ecosystem_baseline.py` 从唯一手写法源 `parity/ecosystem_baseline.json` 现读磁盘校验渲染；`--check` 五重幂等。
> **断言**：19/19 PASS · 冻结面 `1.18.0` / 175 类型 / `86e9e6c9ec4a09c0`。

把 Quasar 全生态对标从「仅 156 条 dist/api 组件/插件/指令」扩展到七层模型 L0~L6。面外层 L0（设计语言）/ L5（工具层）/ L6（工程化）与 Flexbox patterns（CSS 类系统）不在 dist/api 面内，单列可机检基线，不计入任何组件覆盖率分子（宪法第 10 章反向纪律）。

## 1. 面外层逐断言核验

| 层 | 面 | 断言 | 实测 | 状态 |
|---|---|---|---|---|
| L0 | `L0-theme-tokens` | min_properties | 属性 65 ≥ 60 | ✓ |
| L0 | `L0-theme-tokens` | contains | 含 `typeScale`=True | ✓ |
| L0 | `L0-theme-tokens` | contains | 含 `elevation`=True | ✓ |
| L0 | `L0-theme-tokens` | contains | 含 `toggleDark`=True | ✓ |
| L0 | `L0-icon-sets` | regex_count_min | 匹配 14 ≥ 14 | ✓ |
| L0 | `L0-motion` | min_properties | 属性 20 ≥ 18 | ✓ |
| L0 | `L0-design-types` | qmldir_export_min | 导出 4 ≥ 4 | ✓ |
| L0 | `L0-i18n-tg` | change_registered | 变更 `2.36.0-lang-tg` 登记=True | ✓ |
| L5 | `L5-utils` | min_functions | 函数 26 ≥ 24 | ✓ |
| L5 | `L5-utils` | contains | 含 `humanStorageSize`=True | ✓ |
| L5 | `L5-hss-drift` | changes_registered | 全部登记 | ✓ |
| L6 | `L6-toolchain` | scripts_min | 脚本 49 ≥ 40 | ✓ |
| L6 | `L6-toolchain` | file_exists | scripts/check_cve.py 存在=True | ✓ |
| L6 | `L6-toolchain` | file_exists | scripts/check_all.py 存在=True | ✓ |
| L6 | `L6-toolchain` | file_exists | scripts/gen_api_freeze.py 存在=True | ✓ |
| L6 | `L6-governance` | json_key_exists | 键 `ratchet_policy`=True | ✓ |
| L0-flexbox | `L0-flexbox-grid` | files_exist | 全部存在 | ✓ |
| L0-flexbox | `L0-flexbox-patterns` | all_contains | 全部含 | ✓ |
| L0-flexbox | `L0-flexbox-patterns` | all_contains | 全部含 | ✓ |

## 2. 诚实边界（不计入组件覆盖率分子）

- **`L0-flexbox-patterns`**：Flexbox patterns 7 大模式尚无一等组件或专门文档系统化承接，仅散落在 NovaRow/NovaCol/NovaGrid 属性中；本基线如实登记为「能力语义已覆盖、模式化封装待补」，不计入组件覆盖率分子。
- 本基线是面外层登记，不是覆盖率提升；L0/L5/L6/Flexbox 一律不计入 156 条组件覆盖率分子。
- Flexbox patterns 模式化封装缺口为保守下界，提升只能靠补组件/补文档 + 机检，不改判放宽。

## 3. D4 上游版本口径

- pinned `2.35.5` / observed `2.36.0`（法源 `upstream/quasar-pin.json`）。
- CSA D4：pinned 保持 2.35.5 直到 P0 欠账清零；升 pin = 独立议题 + CSA 拍板，不搭车组件打磨。本轮只把面外层与 5 条变更纳入可机检登记，不升 pin、不重签。
- 状态：登记完现 · 升 pin 仍挂账须 CSA 明示。

## 4. 法源链

- `charter`：`docs/TRANSCEND_QUASAR.md §5 P1「全生态 ≠ 156 条」`
- `taxonomy`：`parity/breadth_taxonomy.json::out_of_scope_facets`
- `breadth_view`：`docs/PARITY_BREADTH.md §5 面外未纳入层`
- `pin`：`upstream/quasar-pin.json（D4 pinned/observed 唯一事实源）`
- `changes`：`upstream/changes/2.35.5-2.36.0.json（5 条真实变更，含 C3 lang/tg）`
- `cadence`：`upstream/cadence.json::triggers.T2（每周在线周巡，只登记不阻断）`

---

*签名 `0405f0d8747f3f03122c6591da3d06270ce6733ede835e20d8e7a47eec8ae1a8` · `gen_ecosystem_baseline.py` 生成，`--check` 校验。*
