# pyside-nova × Quasar 版本烙印与及时跟进 · 可行性应对方案

> 提案稿 · 编制 2026-11-28 10:24 · 状态：**2026-11-28 12:35 CSA 按建议范围采纳 A 类（§5 A1~A3 已实施）；B 类待专项拍板、C 类明确不做**。下方正文为提案时点史料，保留不回改；现行实施状态见文末 §8。
> 定位：把已核定的 D3 三档节奏（`upstream/cadence.json`）与 D4 pin 政策，串成「版本烙印 → 发现 → 判定 → 决策 → 烙印同步」的对外可执行闭环。**不重复造轮子、不新建自动化、不改冻结面**。
> 交叉引用（三件套）：跟进节奏 = `upstream/cadence.json` + `docs/PARITY_CADENCE.md`；完整度措施 = `proposals/SPEC_COMPONENT_PARITY_MEASURES.md` + `parity/breadth.json` + `docs/PARITY_BREADTH.md`。
> 关系声明：Inspired by Quasar (MIT)。Public API metadata + release notes only；无源码复用、无 fork/port 血缘。见 `pyside-nova/docs/QUASAR_ACKNOWLEDGEMENT.md`。

---

## 0. 结论先行

**应该有显式版本烙印，而且大半已经就位——缺的不是"建一套跟进系统"，而是"把已有事实源显式化、把跟进节奏与烙印同步串成闭环"。**

| 问题 | 回答 | 依据 |
|---|---|---|
| 库该不该有对标 Quasar 的版本烙印？ | **该** | 现状已有 `quasar-pin.json`（唯一 pin 事实源）+ README 现状表 `Parity baseline 2.35.5`，但两者口径未合一、observed 未对外呈现 → 属"事实源已有、烙印未显式" |
| 当前对标哪个版本？ | **pinned 2.35.5** | `upstream/quasar-pin.json::pinned_version`，建库对账基线（2.35.6 三条全 C1 已由 T30 消化为"追加覆盖"、头部基线留痕不回改） |
| 最新是哪个版本？ | **observed 2.36.0** | 同上 `observed_version`；Tajik 语言包（C3）+ 两指令 TS 类型（C4），组件 API 面变化 0 |
| 能不能"随时/及时"跟进？ | **能，且已具备机制** | D3 已核定三档节奏（T1 交付前硬门 / T2 每周双源周巡 / T3 阻断类即时响应），本方案只补"烙印同步"，不新建自动化 |
| 要不要自动升 pin？ | **不要** | D4：observed 先登记、pinned 保持到 P0 欠账清零；升 pin = 独立议题 + CSA 拍板，不搭车 |

**可行性判定：高。** 闭环所需的四个组件中，三个（分类门、周巡登记、交付前硬门）已在盘且门禁全绿；第四个（烙印对外显式化 + 机检）是纯文档/机检改动，零 QML、零冻结面、零发布动作。

---

## 1. 现状盘点（史料不圆场）

### 1.1 版本烙印的现有落点（共 6 类）

| 落点 | 文件/位置 | 声明内容 | 是否单一事实源 | 问题 |
|---|---|---|---|---|
| pin 事实源 | `upstream/quasar-pin.json` | `pinned_version=2.35.5` / `observed_version=2.36.0` + `pin_policy`(D4) | **是**（唯一） | 仅内部机读，非对外烙印 |
| README 现状表 | `pyside-nova/README.md` Status at a glance | `Parity baseline = Quasar 2.35.5 (verified)` | 否（投影） | **只写 pinned，未写 observed 2.36.0** |
| 关系声明 | `docs/QUASAR_ACKNOWLEDGEMENT.md` §4 | `Quasar 2.35.5 对标基线` = 对账基线非血缘；禁 fork/port | 否（规范） | 正确，但与 pin 事实源无显式关联 |
| 白皮书头部 | `docs/ECOSYSTEM_PARITY.md` 头部 | `对标基线 2.35.5（2026-11-22 复核）` | 否（史料） | 已标"历史演进档案、非 GA 当前态"，保留不回改 |
| QML 头注释 | `NovaUtils.qml` / `NovaDialog.qml` 等 20+ 处 | `基线 2.35.5 语义` / `npm quasar@2.35.5 核实` | 否（留痕） | T30 已明确"追加覆盖跟进、头部留痕不回改" |
| 机读投影 | `parity/matrix.json` / `parity/breadth.json` | 两者均带 `pinned_version=2.35.5` / `observed_version=2.36.0` | 否（生成物） | 从 pin 事实源投影，签名锁定 |

### 1.2 真实缺口（只有两条）

1. **对外烙印未显式化**：README 现状表只声明 `pinned=2.35.5`，使用者看不到 `observed=2.36.0` 及"已登记但欠账未清零故未升基线"的理由 → 易被误读为"库停留在 2.35.5、不知最新"。
2. **烙印与跟进未串闭环**：`cadence.json` 定义了"T2 周巡更新 observed / pinned 不动"，但没有一份文档说明"observed 更新后对外烙印何时、如何同步" → 跟进做了，烙印可能滞后。

> **不是缺口**（明确排除，避免重复造轮子）：分类门（`check_upstream_drift.py` C0~C6）、周巡节奏、交付前硬门、升 pin 政策——这些 D3/D4/T30 已落地且门禁全绿。

---

## 2. 版本烙印方案（单一事实源 + 投影）

### 2.1 烙印字段定义（四元组，缺一不可）

| 字段 | 含义 | 值 | 谁能改 |
|---|---|---|---|
| `pinned_version` | 对账基线 / 对外声明的"对标版本" | `2.35.5` | 仅 CSA 独立议题（D4） |
| `observed_version` | 已知上游最新版本（只登记） | `2.36.0` | T2 周巡登记 |
| `relationship` | 关系声明 | `Inspired by Quasar (MIT)`；禁 derived/fork/port | 固定，不改 |
| `cadence_ref` | 跟进机制锚点 | `upstream/cadence.json`（T1/T2/T3） | 固定，不改 |

**唯一事实源**：`upstream/quasar-pin.json`。四元组中的版本两字段已在其中；`relationship` / `cadence_ref` 以常量引用方式在投影处写明，**不复制版本号**（防止口径散落，与 `cadence.json::scope_ref` 同一纪律）。

### 2.2 三层投影

- **L1 事实源层**：`quasar-pin.json`（唯一手写/唯一改）。
- **L2 机读投影层**：`parity/matrix.json` / `parity/breadth.json` 已带两版本字段、签名锁定 → **保持现状，零改动**。
- **L3 对外烙印层**（待 CSA 拍板）：
  - README 现状表增一行 `**Observed upstream** | Quasar 2.36.0（已登记，pinned 保持 2.35.5 至 P0 欠账清零 · D4）`，并在 `Parity baseline` 行补"（pinned）"字样；`README_zh.md` 同步。
  - 可选：新建 `docs/QUASAR_VERSION_IMPRINT.md`，集中呈现四元组 + 跟进闭环 + 变更历史；挂 mkdocs nav（需 CSA 拍板）。

### 2.3 机检守护（新增，低风险）

新增 `scripts/check_version_imprint.py`（**不挂 `check_all.py --tier static`**，静态恒 3/3，按项目惯例交付前单独跑），校验：

1. `quasar-pin.json` 两版本字段与 `matrix.json` / `breadth.json` 投影逐字一致（防止手改生成物）。
2. README / README_zh 现状表的 pinned/observed 文本与事实源一致（正则抽取，不模糊匹配）。
3. 关系声明只出现 `Inspired by`，不出现禁用表述（`QUASAR_ACKNOWLEDGEMENT.md` §4 表）。
4. `cadence.json::status == ratified` 且 `scope_ref` 仍指向 pin 事实源。

---

## 3. 及时跟进闭环（锚定 D3，零新建自动化）

```
        ┌─────────────── 发现层 ───────────────┐
        │ T2 每周双源周巡 (GitHub Releases      │
        │   + npm registry)  · T3 安全/CSA直报  │
        └──────────────────┬───────────────────┘
                           ▼
        ┌─────────────── 判定层 ───────────────┐
        │ C0~C6 七类分类 (check_upstream_drift) │
        │ 阻断=C0/C1/C5  登记=C2/C3/C4/C6      │
        └──────────────────┬───────────────────┘
                           ▼
        ┌─────────────── 决策层 ───────────────┐
        │ observed 立即登记 (pin 事实源)        │
        │ pinned 不动 · 升 pin 走 D4 独立议题   │
        └──────────────────┬───────────────────┘
                           ▼
        ┌─────────────── 烙印同步层 ───────────┐
        │ observed 变 → 对外烙印 +1 行 同步     │
        │ pinned 变 (CSA拍板) → 烙印重签        │
        │ check_version_imprint 机检一致性      │
        └──────────────────┬───────────────────┘
                           ▼
        ┌─────────────── 兜底层 ───────────────┐
        │ T1 交付前离线硬门：未销号阻断类 rc 1  │
        └──────────────────────────────────────┘
```

### 3.1 "随时"的可行性论证（为什么不选准实时）

D3 实证（`cadence.json::empirical_basis`）：2026-11-09 ~ 11-28 共 5 版、间隔 3~7 天、**组件 API 面变化为 0**；真实影响仅 1 个 L5 工具函数（C1×3）+ lang / TS 类型（C3/C4）。

| 方案 | 触发速度 | 误报风险 | 成本 | 结论 |
|---|---|---|---|---|
| 准实时（每次 Release 全量对账） | 最快 | **高**：C3/C4/C6 噪音放大为重跑，违反提案 §6「误报率 = 0」 | 高（需常驻自动化） | **否** |
| **T2 周巡 + T3 即时（现行）** | Release → 登记 ≤1 工作日；阻断类 ≤1 工作日 | 低：七类分级只让阻断类触发修复 | 低（复用盘上脚本） | **采用** |
| 纯人工 | 不确定 | 低 | 中（易漏登记） | 否（T1 硬门可兜阻断，但登记会漏） |

**关键判断**：跟进的价值在"不漏登记 + 分级响应"，不是"触发得更快"。T3 已覆盖阻断类的即时性，T2 已覆盖全量面的及时性 → "随时跟进"在阻断类上已实时、在非阻断类上 ≤1 工作日，满足工程可行性。

### 3.2 事件到烙印的时序（SLA）

| 事件 | 动作 | SLA | 烙印影响 |
|---|---|---|---|
| 上游发 patch（如 2.36.1） | T2 周巡双源核实 → `changes/*.json`（C0~C6）→ 报告 | ≤1 工作日 | `observed` 更新 → L3 烙印 observed 行同步 |
| 命中 C0/C1/C5 | T3 即时立项 → 修复 → 机检 → 销号 | 登记 ≤1 工作日、修复排下个交付窗口 | 烙印不动；T1 门在销号前 rc 1 |
| P0 欠账清零 + CSA 拍板升 pin | D4 独立议题 → `pinned_version` 改 → 生成器链重跑 → 烙印重签 | CSA 定 | `pinned` 更新 → README 现状表 + 关系声明同步 |
| 命中 C2（组件 API 面变化） | 登记 GAP + 进 P2 广度台账 | 当周周巡 | 烙印不动（pinned 是基线，非完整度） |

---

## 4. 风险与边界（不将就）

- **不新建自动化**：D3 `non_goals` 明确"周期自动化属 P3、须 CSA 单独授权"。本方案不创建任何定时任务。
- **不升 pin / 不改冻结面 / 不重签**：`pinned_version` 保持 2.35.5；147 类型 / 指纹 `9966483dda5a53c4` 零改动。
- **不挂 `check_all.py --tier static`**：新机检与离线门一样，交付前单独跑，静态恒 3/3。
- **史料不回改**：README/ECOSYSTEM_PARITY/QML 头注释中"2.35.5 基线"留痕属史料，一律不回改；只在活口径处**追加** observed 声明。
- **来源单一**：`quasar-pin.json` 是版本唯一事实源；第三方聚合站（EOL 等）滞后（曾仍报 2.35.6 为最新），不作为来源。
- **发布归 CSA**：README 属发布面文档，烙印改动留工作树，commit/push/tag/PyPI/站点上线全归 CSA。

---

## 5. 落地清单（分三类，供 CSA 拍板）

**A. 建议立即采纳（低风险、纯文档/机检、不改冻结面）**
1. README / README_zh 现状表增 `Observed upstream 2.36.0` 行 + pinned 标注。
2. 新增 `scripts/check_version_imprint.py`（4 项校验，单独跑）。
3. 本提案与 D3/P2 报告交叉引用，形成"烙印—跟进—完整度"三件套。

**B. 待 CSA 专项拍板**
4. 新建 `docs/QUASAR_VERSION_IMPRINT.md` 并挂 nav（对外显式烙印文档）。
5. 升 pin（D4 独立议题，不在本方案内执行）。

**C. 明确不做（P3/独立议题）**
6. `--online` 双源拉取实现（当前 rc 2 前置缺失）。
7. 每周定时自动化任务。
8. LTS 承诺 + 迁移指南模板。

---

## 6. 验收口径（若 A 类被采纳）

- `quasar-pin.json` 与 `matrix.json` / `breadth.json` 版本字段一致；矩阵签名 `35548a2652c9dd63...` / breadth 签名 `943ef27d61f6919e8...` 零漂移。
- README / README_zh 现状表机检通过；关系声明仅 `Inspired by`，无禁用表述。
- `cadence.json::status == ratified`、`scope_ref` 仍指向 pin 事实源。
- 静态 3/3 · 147 类型零漂移 · 生成器 `--check` 全绿 · ruff 全净 · mkdocs strict EXIT=0。
- 改动留工作树，零发布动作。

---

## 7. 交还控制权

本方案为**决策输入**，未擅自实施 A/B/C 任一类落地（除本提案文档自身）。请 CSA 拍板采纳范围；拍板后小诺按 A→B 顺序执行、自检、登记账本。如有调整，指示即可。

---

## 8. 12:35 CSA 采纳记录（现行，覆盖上方「待拍板」时点表述）

**采纳范围：仅建议 A 类（A1~A3）；B/C 类不执行。** 上方 §5/§6/§7 全部保留为提案时点史料，不回改。

| 项 | 采纳结论 | 现行落点 |
|---|---|---|
| A1 README / README_zh 现状表 | ✅ 已实施 | `Parity baseline (pinned)` + `Observed upstream 2.36.0` 两行，pinned 标注 D4 理由 |
| A2 `scripts/check_version_imprint.py` | ✅ 已实施 | 4 项校验逐字按 §2.3 落；**不挂 `check_all.py --tier static`**，交付前单独跑；`rc 0` PASS 4/4、ruff 全净 |
| A3 三件套交叉引用 | ✅ 已实施 | 本提案头部 + §8、完整度措施提案头部 + §7、实证报告 `upstream/reports/VERSION_IMPRINT_PARITY_MEASURES_P10-2026-11-28.md` |
| B4 新建 `docs/QUASAR_VERSION_IMPRINT.md` + nav | ❌ 未执行（待专项拍板） | 本轮不做，避免新建对外文档的未授权面 |
| B5 升 pin（D4） | ❌ 未执行（独立议题） | `quasar-pin.json::pinned_version` 仍 2.35.5 |
| C6~C8 `--online` / 定时自动化 / LTS | ❌ 明确不做 | 见 `cadence.json::non_goals` / `deferred_to_p3` |

**验收**：`check_version_imprint.py` 4/4 PASS；147 类型 / `9966483dda5a53c4` 零漂移；matrix `35548a2652c9dd63...` / breadth `943ef27d61f6919e8...` 零漂移；零冻结面 / 零发布动作 / 改动留工作树。明细见实证报告 12:35 段。
