# pyside-nova × Quasar 全生态持续对标与上游跟进体系 · 企业级方案（提案稿）

> **文档性质**：**提案稿 · 未立项 · 未拍板 · 非现行法源**。回应 CSA 2026-11-28 08:06 全局性议题
> 「全面对标 Quasar 全生态 / 组件对标完整度不够 / Quasar 2.35.6 → 2.36.0 今后如何实时跟进」。
> **不进 `mkdocs.yml` nav · 不进 `gen_apidocs.py` PAGES · 不进 `docs/ai/` 离线包 · 不进六处账本投影**，
> 避免未拍板提案污染现行口径；拍板后由小诺更名重写落位 `pyside-nova/docs/prescript/` 并补齐法源链。
>
> **事实核查基准**：2026-11-28 · 磁盘 `pyside-nova` + GitHub Releases / npm registry 双源交叉。
> **本轮边界**：零 QML 改动 · 零冻结面改动 · 零史料回改 · 零账本改动 · 零发布动作；
> `commit / push / tag / PyPI / 站点上线` 全归 CSA。
> **现行冻结面**（不受本提案影响）：API **1.11.0** / **147 类型** / 指纹 **`9966483dda5a53c4`**。

---

## 0. 结论先行

**问题不是"再补几个组件"，而是缺一套可机检、可版本化、可持续的「对标运营体系」（Parity Ops）。**

三个根因，逐一都有磁盘证据：

| # | 根因 | 证据 |
|---|---|---|
| R1 | 对标口径是**手写 Markdown + 占比门禁**，没有机器可读的"上游全量面" | `docs/PARITY.md:404` 封版门禁是「P0 ✅≥90% / 全库 ≥85%」的**文档纪律**，无脚本守护；`docs/ECOSYSTEM_PARITY.md:3-4` 自述"0.4.0~0.7.0 历史演进档案，不代表当前状态"，而 `docs/prescript/GUIDE_QUASAR_ALIGNMENT.md:264` 明令其七层评分**不得作为当前状态引用** → 库里禁用了旧台账，却从未补一份权威的现行覆盖率台账 |
| R2 | 上游基线**无单一事实源**，且漂移复核口径只覆盖组件 API JSON | `"baseline": "Quasar 2.35.5"` 硬编码于 `api/nova-api-1.11.0.json:6`、`docs/ai/index.json:4`、`scripts/gen_apidocs.py:200`、`scripts/gen_api_freeze.py`；`PARITY.md:608 / :710` 判「2.35.6 零漂移沿用」时只核 `dist/api/*.json`，**漏掉 L5 工具层** |
| R3 | 「跟进」没有**触发 / 分级 / 闭环**机制，靠人工想起才返工 | `NovaTable` 从 0.11.0 收口 26 props → 1.9.0 `77/14/21` → 1.10.0 `110/18/26`（T28 拿官方 `QTable.json` 123 项做到 100% 可解释覆盖），**一个组件跨 4 个版本、3 次 T 才补齐**；`nova_mcp.py:207-215` 的 `check_updates` 只报"版本 + 基线 + 指纹"，不做 diff |

**一个可复现的实证欠账**（本轮新发现，见 §1.3）：Quasar **2.35.6** 修的正是 `humanStorageSize` 的三条边界缺陷，而库内 `NovaUtils.qml:265-274` 精确复刻了 **2.35.5** 的旧行为，三条缺陷全部在库。这不是疏忽，是 R2 的直接后果。

**方案一句话**：把「对标」从一次性人工审计，升级为 **pin 上游 → 机读全量面 → 逐项五态映射 → 变更分类分级 → 门禁闭环 → 报告销号** 的常态流水线。核心收益用实证说话：2.35.6 → 2.36.0 这轮若按本方案，**只需修 1 个工具函数 + 补 3 条机检用例，不需要全库 147 类型重跑**。

---

## 1. 事实核查（先把账校准，史料不圆场）

### 1.1 上游版本时间线（外部双源核实）

| 版本 | 日期 | 实际变更 | 对 Nova 的真实影响 |
|---|---|---|---|
| **2.35.5** | 2026-11-17 | 建库对账基线（库内 11-22 复核） | 全部 `PARITY.md` 审计节的逐项依据 |
| 2.35.6 | 2026-11-21 | 3 条 `fix(format): humanStorageSize`（#18604）：① 边界取整 `1048575` 由 `1024.0KB` → `1.0MB`；② 负值 `-2048` 由 `-2048.0B` → `-2.0KB`；③ 数字字符串 `'500'` 不再抛、`NaN` 改抛 `TypeError`、类型放宽 `number \| string` | **命中 L5 工具层，库内未跟**（§1.3） |
| 2.35.3 / 2.35.4 | 11-09 / 11-12 | 安全硬化（SSR 品牌色注入 / Platform DOM clobbering） | QML 无 DOM，经 `NovaUtils.sanitize` 复核，登记即可 |
| **2.36.0** | **2026-11-28（当日 · GitHub Releases 标 Latest）** | 仅 2 条：`feat(lang)` 新增 Tajik `tg` 语言包（#18607）；`fix(ClosePopup&Ripple)` 两个指令的 **TS 类型**补 `\| undefined`（#18605） | **组件 API 面零影响**；i18n 可选增益 + 纯类型层登记 |

> **口径校准（账实不符必校准）**：CSA 记忆的「建库时 2.35.6」应校准为 **法源基线 2.35.5**；2.35.6 在 `PARITY.md §0.13 / §0.14` 被作为「零漂移沿用」复核过——那次结论在**组件 API 面**成立，但不是建库版本。按史料不圆场，本提案只追加校准，不回改任何已发布段落。
>
> **数据源纪律**：第三方 EOL 站点（eol.wiki）快照仍报 "latest 2.35.6"，已滞后。企业级监测须以 **GitHub Releases（changelog）+ npm registry（dist/api 实体）** 双源交叉，不依赖单一聚合站。

### 1.2 库内现状（磁盘事实）

- 冻结面：`api/nova-api-1.11.0.json`，`counts.total=147`，modules = Controls 93 / Behaviors 13 / Services 16 / Design 4 / Composite.LayoutShell 21；`fingerprint()` **不含文件体、含 `types[].file`** → 改实现零漂移、搬 QML 必重签。
- 已有可复用资产（**不另起炉灶**）：
  - 冻结面 + 16 位指纹 + `check_api_freeze.py` / `gen_api_freeze.py`；
  - 生成器链 `gen_component_list.py → gen_apidocs.py → gen_prompt.py`（三处 PROMPT 同步、`--check` 幂等）；
  - AI-ready 包 `docs/ai/api/*.json`（含行内注释 + 行号）、`docs/ai/index.json`、MCP 六工具；
  - `nova-forge migrate2nova` 的**冻结面自动探测**（映射表唯一法源 = `api/nova-api-*.json`，**禁手写 Nova 类型清单**）——本方案直接复用该范式；
  - `check_cve.py`（OSV querybatch / `--offline` 缓存 / `.cve-ignore` 带理由）——离线巡查范式；
  - `check_all.py` 分层门禁（static = `a11y / api / qmllint`，见 `:64-66`、`:77`）+ 三 `--check` + 生成器幂等；
  - 七层生态模型 **L0~L6**（`ECOSYSTEM_PARITY.md §1`）+ 宪法第 10 章「任何新增交付物必须标注所属层」；
  - `QUASAR_ACKNOWLEDGEMENT.md` 的 **Inspired by** 关系口径与禁用词表（§0 / §4）。

### 1.3 实证欠账：`humanStorageSize` 逐条对照（可复现）

`src/pyside_nova/qml/Nova/Design/NovaUtils.qml:265-274`：

```js
humanStorageSize: function (bytes, decimals) {
    var units = ["B", "KB", "MB", "GB", "TB", "PB"]
    var u = 0
    var dec = decimals === undefined ? 1 : decimals
    while (parseInt(bytes, 10) >= 1024 && u < units.length - 1) {
        bytes /= 1024
        ++u
    }
    return bytes.toFixed(dec) + units[u]
},
```

| 输入 | 库内 2.35.5 行为 | Quasar 2.36.0（含 2.35.6 修复） | 判定 |
|---|---|---|---|
| `1048575` | `1024.0KB`（while 按 raw value 判，`toFixed` 后进位但单位没升） | `1.0MB` | **不一致** |
| `-2048` | `-2048.0B`（`parseInt(-2048) >= 1024` 为 false） | `-2.0KB` | **不一致** |
| `'500'` | 抛 `TypeError`（`'500'.toFixed` 不存在）；`'2048'` 反而正常 | `500.0B` | **不一致** |

`PARITY.md:389` 明确留痕「humanStorageSize parseInt>=1024 边界」，`tests/test_smoke.py:1840-1843` 现有用例只覆盖 `1536 / 1023`，**不碰三条边界**，所以一直没暴露。

> **根因判定**：0.13.0 / 0.14.0 的「2.35.6 零漂移」复核只比对了 `dist/api/*.json`（组件 props / slots / methods / events），**未覆盖 `ui/src/utils/*`（L5）、插件源码（L4）、指令源码（L3）、`lang/*`、`icon-set/*`、CSS 令牌**。所以「零漂移」是**口径内结论**，不是全生态结论。这正是 R2 最有力的证据，也是本方案 P0 期的首个端到端验证案例。

---

## 2. 问题再定义：三维对标坐标系

「全面对标 + 实时跟进」必须拆成三个可独立度量的轴，否则永远说不清"够不够"：

| 轴 | 定义 | 现状 | 目标（待 CSA 拍板，见 §7-D1） |
|---|---|---|---|
| **横轴 · 生态广度** Coverage | Quasar L0~L6 全量面逐项在 Nova 有归属判定（含 `N/A` 也必须有理由） | 有历史档案、无现行权威台账 | 全量面 **100% 可解释** |
| **纵轴 · 保真深度** Fidelity | 单组件不止"有没有这个 prop"，而是 props / slots / methods / events / 语义 / **边界行为** 六类全表覆盖 + 机检固化 | 靠 T26~T28 式人工返工 | P0 组件集 **100% 可解释 + 100% 机检固化**（T28 标准泛化） |
| **时间轴 · 新鲜度** Freshness | pin 版本 → 上游 diff → 命中分类 → 分级响应 → 闭环销号 | 近零（`check_updates` 只报静态信息） | 上游发布 → 报告落盘 ≤1 个工作日；交付前离线门阻断 |

> **关键澄清**：`N/A`（QML 无 DOM / 路由 / 浏览器）是**合法结论不是缺口**。把 120+ Vue 组件 1:1 全做既不必要也不可能。企业级目标函数应是「**全量面 100% 可解释 + 适用域内 P0 100% 机检固化**」，而不是组件数量相等——这一条必须请 CSA 拍板，因为它是整个方案的目标函数（§7-D1）。

---

## 3. 方案总架构：Parity Ops 四层 + 一闭环

### L-A 事实源层（Single Source of Truth）

新建 `upstream/quasar-pin.json` —— **全库唯一允许手写上游版本号的地方**：

```json
{
  "pinned_version": "2.35.5",
  "observed_version": "2.36.0",
  "pinned_at": "2026-11-28",
  "sources": ["github:quasarframework/quasar/releases", "npm:quasar"],
  "scope": ["dist/api/*.json", "ui/src/utils/*", "ui/src/plugins/*",
            "ui/src/directives/*", "ui/lang/*", "ui/icon-set/*", "ui/src/css/core/*"],
  "manifest_sha256": "<由脚本回填>",
  "license_note": "Inspired by Quasar (MIT). Public API metadata only. No source code reuse."
}
```

- `scripts/gen_upstream_manifest.py` 拉取 npm `quasar@<pin>` 的 `dist/api/*.json` 等，生成 `upstream/manifest-<ver>.json`（**上游全量面，脚本计数，禁手写清单** —— 复用 `migrate2nova` 冻结面自动探测范式）。
- `scripts/gen_upstream_baseline.py` 把 `pinned_version` **投影**到 `api/nova-api-*.json` 的 `baseline`、`docs/ai/index.json`、`gen_apidocs.py` 常量、`gen_api_freeze.py`、`PARITY.md` 头部、README 现状速览 —— 消除 R2 的口径散落。
- **史料不圆场**：已发布的 `api/nova-api-1.0.0.json` ~ `1.11.0.json`、`CHANGELOG` 历史段、`ECOSYSTEM_PARITY.md` 一律不回改；现行文档只改指针，新增报告用「追加覆盖章节」。
- 离线优先：上游元数据缓存 `upstream/cache/`（含 sha256），`--offline` 可跑（对标 `check_cve.py` 缓存 + MCP `works offline` 口径）。**只存公开 API 元数据，不入库 Quasar 源码**。

### L-B 全量面对账层（Parity Matrix，机读）

把 `PARITY.md` 的手写表格升级为 **`parity/matrix.json`（生成物，禁手改）**，每条上游 API 项映射到**五态机**：

| 状态 | 含义 | 计入覆盖率？ |
|---|---|---|
| `ALIGNED` | 已对标，含 Nova 成员名 + `test_id` + 冻结面成员 | 字面 / 机检固化 |
| `MAPPED` | 语义承接但改名 / 改型（`color→tint`、`viewMode`、样式令牌、`*Delegate` 槽） | 可解释 |
| `N/A` | QML 语境不适用，**必须带理由码 + 法源条款** | 可解释 |
| `GAP` | 真实缺口，带优先级 + 目标里程碑 | 否 |
| `ENHANCEMENT` | Nova 增强（**不混入 ALIGNED**，防虚高） | 否 |

- 每条 `ALIGNED` **必须可追溯到机检**（`test_id` / 源码行号 / 冻结面成员）；无 `test_id` 不计入覆盖率。
- **三档覆盖率分别算**，避免 1.10.0 前「52.8% 字面 / 100% 可解释」的混淆：
  - 字面覆盖率 = `ALIGNED / 适用项`
  - 可解释覆盖率 = `(ALIGNED + MAPPED + N/A) / 全量面`
  - **机检固化覆盖率** = 带 `test_id` 且 PASS 的 `ALIGNED / 适用项` ← 门禁用这档
- `PARITY.md` 保留为**人类可读视图**（不删、不回改）；矩阵与视图由 `gen_parity_matrix.py` 双向核对，视图漂移即阻断。
- `parity/scope.json`（手写）声明适用域与 `N/A` 理由码表，作为「全生态」边界的唯一法源。

### L-C 漂移监测层（Upstream Watch）

`scripts/check_upstream_drift.py`：比对 `pinned` vs `observed`，输出结构化 diff，按 **7 类变更分类器**分级响应：

| 类 | 命中范围 | 例 | 响应 |
|---|---|---|---|
| **C0** | 组件 API 面增删改（props/slots/methods/events） | QTable 新增 prop | **P0 阻断**：命中组件 PARITY 重跑；additive 则 minor 重签 |
| **C1** | 行为语义 / 默认值 / 边界 | **2.35.6 `humanStorageSize`** | **P0 阻断**：命中工具 / 服务必须补机检用例 |
| **C2** | 新增组件 / 指令 / 插件 / 新品类 | 2.33 `@quasar/mcp` | **P1**：登记 `GAP` + 里程碑 |
| **C3** | 语言包 / 图标集 | **2.36.0 Tajik `tg`** | **P2**：i18n 可选增益，登记不阻断 |
| **C4** | TS 类型层（`.d.ts`） | **2.36.0 `ClosePopup/Ripple \| undefined`** | **P3**：QML 无 TS，仅登记 |
| **C5** | 安全修复 | 2.35.3 / 2.35.4 | **P1**：走 `check_cve.py` + `sanitize` 复核 |
| **C6** | 文档 / 构建 / CI / 内部重构 | — | **P3**：仅登记 |

> **这就是"实时跟进可持续"的技术前提**：2.36.0 的 2 条变更分别落 **C3 / C4**，2.35.6 的 3 条落 **C1**（1 个函数）。全库 147 类型**一次都不用重跑**。若不做分类，每次上游 patch 都要全量人工对账，体系必然崩。

- 触发方式：① 每次交付前 `check_all.py --tier static` 增挂 `upstream` 门（离线读 pin + 缓存，exit 1 阻断）；② `--tier upstream --online` 周巡（双源交叉）；③ 需要"准实时"时可挂周期自动化（**须 CSA 拍板后建**）。
- `nova_mcp.py::check_updates` 升级：从"版本 + 基线 + 指纹"扩展为"drift 分类 + 欠账清单 + 报告路径"，保持离线零依赖。

### L-D 闭环治理层（CARF + 门禁）

拍板后新增 `docs/prescript/GUIDE_UPSTREAM_PARITY.md`（prescript 分区第五份现行指南），定义升 pin 四条前置（体例对齐 `GUIDE_QUASAR_ALIGNMENT.md §5`）：

1. **升 pin = 独立议题 + CSA 拍板**，不搭车组件打磨；
2. diff 报告 + 分类分级 + 命中清单落 `upstream/reports/<from>-<to>.md`；
3. additive 公共类型 → minor 重签；私有 `_` PATCH 优先；patch 只改包版本（沿用现行铁律）；
4. 全量验收：静态 3/3 → 新增 `upstream` / `parity` 两门 → 专项 → 21/21 → foundations 15/15 → mkdocs 0 INFO → 三 `--check` → 生成器幂等。

**门禁化**：把 `PARITY.md:404` 的文档纪律升级为 `scripts/check_parity.py`（exit 1 阻断），指标 = 机检固化覆盖率；`check_all.py` 新增两道门：

| 门 | tier | 命令 | 阻断条件 |
|---|---|---|---|
| `upstream` | `static`（离线） | `check_upstream_drift.py --offline` | 存在未销号的 C0 / C1 / C5 命中 |
| `parity` | `static` | `check_parity.py` | P0 集可解释或机检固化 <100%；全库 <85% |

---

## 4. 落地文件清单（可直接实施）

```
upstream/
  quasar-pin.json                # 手写 · 唯一版本事实源
  manifest-2.35.5.json           # 生成物 · 上游全量面（脚本计数）
  reports/2.35.5-2.36.0.md       # 本轮实证报告
  cache/                         # npm 元数据 + sha256（离线可跑）
parity/
  scope.json                     # 手写 · 适用域 + N/A 理由码
  matrix.json                    # 生成物 · 五态映射（禁手改）
scripts/
  gen_upstream_manifest.py       # 拉 pin → 全量面
  gen_upstream_baseline.py       # 投影 baseline（消灭口径散落）
  gen_parity_matrix.py           # 全量面 × 冻结面 → 矩阵 + 人类可读视图核对
  check_upstream_drift.py        # 门 + 周巡 · 7 类分类器
  check_parity.py                # 门 · 机检固化覆盖率
tests/
  test_upstream_drift.py         # 固化 humanStorageSize 三条 + 分类器
  test_parity_matrix.py          # 矩阵 / 视图 / 冻结面三方一致
docs/prescript/
  GUIDE_UPSTREAM_PARITY.md       # 拍板后立的法源
```

> 改 `NovaUtils.qml` 函数体**不改公共签名** → 冻结面零漂移（指纹不含文件体）；但按铁律**改源码必重跑生成器链**（`gen_component_list.py → gen_apidocs.py`），并跑三 `--check` 幂等。现有 `test_smoke.py:1840-1843` 的 `1536 / 1023` 用例不受影响，新增三条边界用例即可，风险极低。

---

## 5. 分期路线图（每期均需 CSA 拍板才启动）

| 期 | 目标 | 产出 | DoD / 验收 | 冻结面 |
|---|---|---|---|---|
| **P0 · 止血 + 端到端验证** | 把 2.35.6 → 2.36.0 这轮**真实跟进做完**，验证体系跑得通 | 修 `humanStorageSize` 三条 + `test_upstream_drift.py`；`quasar-pin.json`；`check_upstream_drift.py` 骨架；`reports/2.35.5-2.36.0.md` | 三条边界用例 PASS；分类器对 2.35.6/2.36.0 全部 5 条变更分类正确；静态 3/3 + 三 `--check` + 幂等全绿 | **零改动、不升版、不重签** |
| **P1 · 机读矩阵** | 回答"完整度到底不够在哪" | `parity/matrix.json` + `gen_parity_matrix.py` + `check_parity.py`；**P0 组件集全表审计** | 输出逐项欠账清单（真实数字，不再是估算）；P0 集可解释 100% | 零改动 |
| **P2 · 全生态广度** | 替代被禁用的历史评分，形成"全面对标"真实路线图 | `scope.json` + L0~L6 现行覆盖率台账 + 逐层 `GAP` 优先级 | 全量面 100% 有归属判定（含 `N/A` 带理由码）；站点 parity dashboard | 仅 additive 时 minor 重签 |
| **P3 · 常态化运营** | 让跟进不再靠人记 | 周巡 / 自动化、MCP 升级、LTS 承诺 + 迁移指南模板 | 上游发布 → 报告落盘 ≤1 工作日；误报率（C4/C6 触发重跑）= 0 | 按实际 additive 定 |

> **不批量扫荡、不一次性重写 PARITY.md**：按 `SPEC_V2_COMPAT.md §5` 的 M1~M4 分批纪律逐批重签 / 验收 / 销号。

---

## 6. 度量与验收（企业级 = 可量化）

| 指标 | 定义 | 门禁目标 |
|---|---|---|
| 字面 / 可解释 / 机检固化 三档覆盖率 | 按 L0~L6 分层 + P0 组件集分别出数 | P0 集：可解释 100% / 机检固化 100%；全库机检固化 ≥85% |
| 零悬空率 | 每条上游 API 项都有五态归属 | 100%（`GAP` 也必须带里程碑） |
| 机检绑定率 | `ALIGNED` 条目带有效 `test_id` 的比例 | 100% |
| 漂移响应时延 | 上游 Release → `upstream/reports/` 落盘 | ≤1 工作日（周巡） |
| 误报率 | C3 / C4 / C6 被误判为需重跑的比例 | 0 |

六维映射：功能（分类器 / 矩阵）· 质量（门禁阻断 + 机检固化）· 观感（dashboard 与人类可读视图）· 友好度（MCP 查询、Offline 可跑）· 四性 —— Robustness（双源交叉 + 离线缓存）/ Solidity（单一事实源 + 冻结面铁律）/ Aesthetics（沿用 prescript 体例）/ **Prescience**（变更分类预判，正是本议题要补的那一维）。

---

## 7. 风险与边界（不将就 · 史料不圆场）

1. **Inspired by 红线**：全程只用 Quasar **公开 API 元数据与文档**做对标；不复制源码、不构成 fork / port / 移植；`QUASAR_ACKNOWLEDGEMENT.md` 口径与禁用词表不动；缓存目录标注 MIT + 致谢，只存元数据。
2. **史料不圆场**：`PARITY.md` / `ECOSYSTEM_PARITY.md` / 各已发布 `api/*.json` / `CHANGELOG` 历史段一律不回改；新增现行层用「追加覆盖章节」（与 §8 tagline 改判同款做法）。
3. **冻结面零漂移**：pin 升级、分类登记、报告落盘本身不改冻结面；只有真正 additive 公共类型才升 minor 重签，patch 只改包版本。
4. **不 bake 版本号**：所有 `baseline` 字样由 `gen_upstream_baseline.py` 投影，禁手写；生成器幂等入 `--check`。
5. **诚实边界**：Quasar 是 Vue/Web 生态，Qt Quick 有原生对等物；覆盖率数字只对 `scope.json` 声明的适用域有效，`N/A` 不算缺口也不算 ✅。
6. **发布归 CSA**：本提案及后续各期的 `commit / push / tag / PyPI / 站点上线` 全归 CSA；小诺只做实现 / 自检 / 验收 / 文档 / 账本。
7. **本提案不自执行**：未拍板前不立 T30、不改任何仓库文件、不建自动化、不升 pin。

### 需 CSA 拍板的 4 个决策点

| # | 决策 | 建议 |
|---|---|---|
| **D1** | 「全面对标」的目标函数 | **全量面 100% 可解释 + 适用域内 P0 100% 机检固化**（推荐），而非 120+ 组件 1:1 全做 |
| **D2** | 是否批准 **P0 止血**作为下一个议题（T30） | 批准：修 `humanStorageSize` + 建 pin / drift 骨架，作为体系首个端到端验证 |
| **D3** | 跟进节奏 | **交付前离线门 + 每周在线周巡**（推荐）；准实时自动化待 P3 再定 |
| **D4** | 何时把 `pinned_version` 升到 2.36.0 | **本轮先登记 `observed=2.36.0`，pinned 保持 2.35.5 直到 P0 欠账清零**——避免"基线跳了、实现没跟"的账实不符 |

---

## 8. CARF 与交还控制权

- **C 构想**：CSA 提出全局性议题（完整度不够 + 上游实时跟进），授权小诺给方案。
- **A 实现**：本提案稿（根 `proposals/`，不入仓、不进 nav / AI 包 / 账本投影）+ 外部双源事实核查 + 磁盘实证。
- **R 打磨**：三根因逐条给证；发现并定位 `humanStorageSize` 真实欠账；7 类分类器、三档覆盖率、四期路线图、两道新门禁、4 个拍板点；口径校准「建库 2.35.5 而非 2.35.6」。
- **F 封版**：**零 QML 改动 · 零冻结面改动（147 类型 / `9966483dda5a53c4` 不变）· 零史料回改 · 零账本改动 · 零发布动作 · 零自动化**。仓库工作树维持原状（CSA 边界的 2 个 M 未动）。

> **交还控制权**：本提案为决策输入，不是开工令。请 CSA 就 §7 的 D1~D4 拍板；拍板后小诺按 P0 → P3 逐期立项（下一编号 T30）、逐期验收销号。未拍板前不自行开工。

---

## 9. 09:37 现行校准（覆盖上方 §7 的提案时点表述；上方全部保留为史料，逐字不回改）

> 本节是**活指针**，由 CSA 2026-11-28 09:37 指令「D3 跟进节奏你先定，P2 广度台账先列出来」触发。
> §7 表格中「需 CSA 拍板的 4 个决策点 / 未拍板」是 08:06 提案时点史料，按史料不圆场保留原样。

| 决策 | 提案时点（§7 史料） | 现行状态（09:37） |
|---|---|---|
| **D1** 目标函数 | 待拍板（推荐全量面 100% 可解释 + P0 100% 机检固化） | **08:19 CSA 按建议拍板** |
| **D2** 立 T30 | 待批准 | **08:19 批准 → 08:35 T30 / P0 完现销号** |
| **D3** 跟进节奏 | 待拍板（推荐交付前离线门 + 每周在线周巡） | **09:37 CSA 授权「你先定」→ 小诺依实证核定为三档节奏**（T1 交付前离线硬门 / T2 每周在线周巡 / T3 阻断类事件即时响应），唯一法源 `upstream/cadence.json` + 现行视图 `docs/PARITY_CADENCE.md`；**准实时自动化明确不做**，周期自动化留 P3 须单独授权 |
| **D4** 升 pin | 待拍板（推荐 observed 先登记、pinned 不动） | **08:19 CSA 按建议拍板**；`pinned=2.35.5` / `observed=2.36.0` 保持 |

**P 期进度**：P0 止血（T30）✅ · P1 机读矩阵 + P0 集全表审计（T31）✅ · P0 集 12 条口径 09:13 核定固化 ✅ · **P2 广度台账 09:37 已「先列出」**（`parity/breadth.json` + `docs/PARITY_BREADTH.md`：156 条逐条 L0~L6 归属、53 条组件级缺口专表、862 GAP 四批次聚合、面外 L0/L5/L6 清单）· P2 完现与 P3 常态化运营仍待 CSA 立项。

> **边界**：本提案稿仍在根 `proposals/`、未入仓；本轮零 QML / 零冻结面改动（147 类型 / `9966483dda5a53c4` 不变）· 零史料回改 · 零发布动作 · **零自动化任务**（`automation_update` 未调用）。
