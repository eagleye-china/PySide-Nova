# Quasar Usage · REVIEW 分层复核与真缺口清单

> 生成物，禁手改。法源：`parity/usage_matrix.json` + `parity/gap_review_rules.json` + `api` 冻结面。
> 台账签名 `7f54c230e1ccea3d…` · 本页签名 `470cb728612f1f16…`

> **本层零源码改动、零指纹重签**：先从 REVIEW 剥离框架差异与文档复用虚高，
> 剩下的真缺口候选交 CSA 确认后，才进入「改 QML + 重签 147 指纹」阶段。

## 诚实边界

- TRUE_GAP_CANDIDATE 仅是「有 Nova 类型、剔除框架差异与文档复用后、能力词仍未机检命中」的候选，不等于确认功能缺失；逐项打磨前须人工/源码核验，不虚报。
- FRAMEWORK_SPECIFIC 为 Vue/Quasar 框架特有机制（router/scoped slot/QItem 等），Qt Quick 无对等，属合理面外，不作为 Nova 缺口。
- DOC_SHARED 为 Quasar 同一文档页覆盖组件族（如 23 个 QSpinner），用法单元重复计数，按 docs_url 去重只保留一次。
- NAME_GAP 为能力疑似已在、仅同义词未覆盖的判定噪声，补法源即可提升机检，不动 QML 源码。
- NO_COUNTERPART 为 matrix.nova 为空者，多为 directive/plugin/面外生态层，如实标注、不强行造组件。
- 本层零源码改动、零指纹重签；是否动 147 冻结面由 CSA 依本清单确认后另行授权。

## 分层结果

| 层 | 单元数 | 含义 |
|---|---|---|
| COVERED | 459 | 能力词可机检命中 |
| NO_COUNTERPART | 129 | 无 Nova 类型（directive/plugin/面外），如实标注 |
| DOC_SHARED | 183 | Quasar 同页覆盖组件族，用法重复计数（如 23 个 QSpinner） |
| FRAMEWORK_SPECIFIC | 31 | Vue/Quasar 框架特有机制，Qt Quick 无对等，合理面外 |
| NAME_GAP | 125 | 通用词/判定噪声，补同义词法源即可，不动源码 |
| **TRUE_GAP_CANDIDATE** | **14** | 有类型仍未命中，待人工核验的打磨候选 |
| 合计 | 941 | |

## 真缺口清单（按 Nova 类型逐项列出 · 待 CSA 确认）

> 5 个类型 / 14 个用法单元。
> 每一条 = 一个 Quasar Usage 用法单元，已剔除框架差异 / 文档复用 / 命名噪声 / 无对应类型，
> 仍未机检命中该 Nova 类型的能力词。**候选 ≠ 确认缺失**；打磨前须人工或源码核验。
> 本节全部由脚本从 `parity/usage_gaps.json` 的 `classified` 计数渲染，零手写逐项结论。

### 汇总（机检计数）

| 模块 | 类型数 | 候选单元数 |
|---|---|---|
| Controls | 5 | 14 |
| 合计 | 5 | 14 |

| 单元数分档 | 类型数 |
|---|---|
| ≥5 | 1 |
| 3–4 | 0 |
| 2 | 2 |
| 1 | 2 |

### 逐项明细（按候选单元数降序）

#### 1. `Nova.Controls.NovaRouteTab` · 8 单元 · Quasar: `QRouteTab`

文档页：<https://v2.quasar.dev/vue-components/tabs>

已有能力词（api 冻结面能力词集，最多 25 项）：`a11yLabel`、`activate`、`activeClass`、`activeRoute`、`alert`、`alertIcon`、`clicked`、`contentClass`、`disable`、`exact`、`exactActiveClass`、`href`、`icon`、`label`、`name`、`noCaps`、`replace`、`ripple`、`ro isActive`、`ro t49CapsNovaRouteTab`、`route`、`tabIndex`、`target`

| # | 用法分组 | Quasar 用法标题 | 上游项 |
|---|---|---|---|
| 1 | Usage | Outside, inside and visible on mobile arrows | `QRouteTab` |
| 2 | Usage | Vertical | `QRouteTab` |
| 3 | Usage | Dense | `QRouteTab` |
| 4 | Usage | Alignment | `QRouteTab` |
| 5 | Usage | With dropdown | `QRouteTab` |
| 6 | Usage | On QToolbar | `QRouteTab` |
| 7 | Usage | Dynamic update | `QRouteTab` |
| 8 | Usage | Along with QTabsPanel | `QRouteTab` |

#### 2. `Nova.Controls.NovaLinearProgress` · 2 单元 · Quasar: `QLinearProgress`

文档页：<https://v2.quasar.dev/vue-components/linear-progress>

已有能力词（api 冻结面能力词集，最多 25 项）：`a11yLabel`、`animationSpeed`、`buffer`、`dark`、`indeterminate`、`instantFeedback`、`modelValue`、`query`、`reverse`、`ro t49CapsNovaLinearProgress`、`rounded`、`size`、`stripe`、`tint`、`trackColor`

| # | 用法分组 | Quasar 用法标题 | 上游项 |
|---|---|---|---|
| 1 | Usage | Determined state | `QLinearProgress` |
| 2 | Usage | Reversed | `QLinearProgress` |

#### 3. `Nova.Controls.NovaSplitter` · 2 单元 · Quasar: `QSplitter`

文档页：<https://v2.quasar.dev/vue-components/splitter>

已有能力词（api 冻结面能力词集，最多 25 项）：`a11yLabel`、`after`、`afterClass`、`before`、`beforeClass`、`currentSize`、`dark`、`disable`、`emitImmediately`、`horizontal`、`limits`、`modelToPx`、`modelValue`、`pxToModel`、`resized`、`reverse`、`ro hoverState`、`ro pressedState`、`ro t49CapsNovaSplitter`、`separatorAriaLabel`、`separatorClass`、`separatorContent`、`separatorStyle`、`stepBy`、`unit`

| # | 用法分组 | Quasar 用法标题 | 上游项 |
|---|---|---|---|
| 1 | Usage | Embedded | `QSplitter` |
| 2 | Accessibility v2.25+ | Keyboard navigation | `QSplitter` |

#### 4. `Nova.Controls.NovaBtnDropdown` · 1 单元 · Quasar: `QBtnDropdown`

文档页：<https://v2.quasar.dev/vue-components/button-dropdown>

已有能力词（api 冻结面能力词集，最多 25 项）：`a11yLabel`、`autoClose`、`beforeHide`、`beforeShow`、`click`、`cover`、`disable`、`disableDropdown`、`disableMainBtn`、`dropdownIcon`、`fit`、`hidden`、`hide`、`hover`、`icon`、`iconRight`、`label`、`modelValue`、`noIconAnimation`、`onHidden`、`onShown`、`persistent`、`ro t38CapsNovaBtnDropdown`、`show`、`shown`

| # | 用法分组 | Quasar 用法标题 | 上游项 |
|---|---|---|---|
| 1 | Usage | Other | `QBtnDropdown` |

#### 5. `Nova.Controls.NovaRating` · 1 单元 · Quasar: `QRating`

文档页：<https://v2.quasar.dev/vue-components/rating>

已有能力词（api 冻结面能力词集，最多 25 项）：`a11yLabel`、`ariaOf`、`disable`、`halfColor`、`icon`、`iconAriaLabels`、`iconHalf`、`iconSelected`、`max`、`modelValue`、`name`、`noDimming`、`noReset`、`quantize`、`readonly`、`ro dimmed`、`ro fill`、`ro iconColor`、`ro iconName`、`ro spacing`、`ro step`、`ro t49CapsNovaRating`、`ro txt`、`selectedColor`、`setValue`

| # | 用法分组 | Quasar 用法标题 | 上游项 |
|---|---|---|---|
| 1 | Usage | Floating number | `QRating` |

---

幂等校验：`python scripts/gen_usage_gaps.py --check`。是否动 147 冻结面由 CSA 确认后授权。发布归 CSA。
