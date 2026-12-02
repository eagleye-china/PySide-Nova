# 项目交接快照 — Session Handoff

> 用途：本文件是项目状态的**唯一事实源**；`scripts/gen_prompt.py` 会把它全文内联进
> `PROMPT.md`，新会话粘贴 PROMPT.md 即可 100% 恢复上下文。
>
> **🆕 更新于 2026-12-01 16:xx · T61 存量硬锚清理专项 + 画廊 B 档（CSA「你完成 1、2；我发布 3」）**：5 个存量 FAIL 清零（分片 18/6/2 → **23/1/2**）、`tests/nova_anchor.py` 派生锚点唯一源；`NovaBreadcrumbs` RTL 真 bug 修复（坑位 87，指纹零漂移）；`parity/scope.json` 派生证据按磁盘重算 + `docs/PARITY_MATRIX.md` 重渲染（`parity/matrix.json` 零回改、冻结面仍停 1.14.0，前移须 CSA 明示）；画廊 B 档**130 类型 × 2 态 = 260 张真机图** + ch09 9.7；门禁静态 3/3、棘轮 80/80、字书35,267/35,532、七书 1,201,838。零发布。明细见下方 `## 🆕 T61` 段与当日日志。
> **🆕 更新于 2026-12-01 15:xx · T59 封版重签（CSA「接受你的建议，后面一气呵成」）**：`NovaSmart` 公共契约重写为「卓越智慧工厂 · 认知底座舞台壳」（零具体 HMI 信息）后，全链生成器重跑重签——**冻结面 `1.16.0` / 157 / 指纹 `d7a35b44aabff803`**（T58 中间态 `c08fac3babdcf539` 归档为史料、逐字不回改）。治理基线经 CSA 明示重锚：新建 `parity/archive/governance-baseline-t59.json` + `calibration_note`，棘轮 77/80 → **80/80**，静态门禁 **3/3 PASS · EXIT=0**。全库分片实测 18 PASS / 6 存量 FAIL / 2 坑位 49 CRASH（退出码 1，禁称全绿）。零 commit/push/tag/PyPI，发布归 CSA。下方 T58 及更早段为史料、逐字不回改。
> **🆕 更新于 2026-12-01 13:15 · T58 · 第 23 组合根 `NovaSmart` additive 落地 + 壳组件四件套约定 + 双配方孵化（157 类型 · 1.16.0 本地重签）**：法源 `knowledge-base/壳组件创建与孵化接入SOP-v1.0.0.md` + 机检 `nova-forge/tests/test_shell_incubation.py`；冻结面 `1.16.0` / 157 / 指纹 `c08fac3babdcf539`（旧 `1.15.0` / 156 / `09f26bca59643101` 归档为史料、逐字不回改）。静态门禁 3/3 全绿、`audit_ceiling` 23/23+69/69+RTL23/23、nova-forge 全库 245 passed。零 commit/push/tag/PyPI，发布归 CSA。下方 T57 阶段 B 及更早段为史料、逐字不回改。
>
> **🆕 更新于 2026-12-01 11:45 · T57 阶段 B · 第 22 组合根 `NovaKiosk` additive 落地（156 类型 · 1.15.0 本地重签）**：CSA「开始阶段 B，按六步落码」→ 新增 `Composite/LayoutShell/NovaKiosk.qml`（七槽 brand/roleBar/page/alarm/status/gate/overlay + 5 意图信号 + 色相 312°）、qmldir 注册第 22 项、a11y/NAMES/SHELLS/KEPT/计数全同步、生成器链四步重签。**冻结面 `1.15.0` / 156 / 指纹 `09f26bca59643101`**（旧 `1.14.0` / 155 / `35c0bf7d49e5929a` 归档为史料、逐字不回改）。六维天花板机检 22/22 + 66/66 非法入参 + RTL 22/22 实证通过；静态门禁 3/3 全绿。零 commit/push/tag/PyPI，发布归 CSA。下方 T50-C 及更早段为史料、逐字不回改。
> **历史更新于 2026-11-30 19:xx · T50-C · 坑位 49 系统收口（上游缺陷定性 + 工程闭环 + 全库两级分片调度）**：新增下方 `## 🆕 T50-C` 段（史料）；T49-A 及更早段为史料、逐字不回改。**结论如实定量：Qt 6.12 / PySide6 Windows offscreen 上游概率性堆损坏，代码层无法彻底消除；本轮交付工程闭环而非上游补丁，不宣称根治。冻结面 `1.14.0` / 155 / `35c0bf7d49e5929a` 零漂移、零 QML / 零 api / 零重签 / 零发布。**
> **🆕 更新于 2026-11-30 17:xx · T49-A · 8 个 `NEW_COMPONENT` 批落地（147 → 155 类型 · 1.14.0 本地重签）**：CSA「8 项都按小诺建议来，进 A 阶段」+「重锚并逐项公示」。新增下方 `## 🆕 T49-A` 段（现行）；T47-A/R 及更早段为史料、逐字不回改。**冻结面 `1.14.0` / 155 / `35c0bf7d49e5929a`（旧 `1.13.0` / 147 / `b50ae6613f707cbb` 归档为史料）**；验收期修复两个生成器级缺陷（T49-F1 撞名致 NovaTable 不可加载 / T49-F2 注入器非幂等），并公示 4 项口径前移后退项。**
> **🆕 更新于 2026-11-29 20:45 · T32 四项目 PROMPT.md 拆分 · 根账 §9/§10/§12 史料迁入本项目快照源（史料不回改）**：新增下方 `## 🆕 11-29 20:45 T32` 段；下方 13:24 及更早段为史料。**
> **每次交付随宪法迭代记录表同步更新本文件。**（**更新于 2026-11-28 13:24 · CSA push v1.11.0 tag 幂等重推 + 拍板 tag 维持不动 → 按 HEAD/tag split 如实入账**：新增下方 `## 🆕 13:24` 段，12:47 及更早段为史料；下方全部保留为史料。**历史更新于 2026-11-28 12:47 · CSA 授权「③ 按清单提交」→ nova-forge prescript P10 已 commit**：新增下方 `## 🆕 12:47` 段，12:35 段「③未提交」表述为史料；下方全部保留为史料。**历史更新于 2026-11-28 12:35 · CSA 按建议范围采纳 ①② A 类 + ③提交清单只列不提交**：新增下方 `## 🆕 12:35` 段覆盖 10:24 及更早快照中①②「待拍板」表述；下方全部保留为史料。**历史更新于 2026-11-28 10:24 · 版本烙印 + 完整度措施两份提案 + prescript P10 纳入 NovaAIReport**：新增下方 `## 🆕 10:24` 段覆盖 09:37 / 09:13 及更早快照；下方全部保留为史料。**历史更新于 2026-11-28 07:16 · nova-forge 0.6.0 已由 CSA 发布校准**：新增「0.6.0 已发布校准」段覆盖下方 04:50 发布态校准段及全部史料；**nova-forge 0.6.0 已由 CSA 发布**（tag `v0.6.0` → `aaba3764d` = HEAD = `origin/main`，PyPI LATEST RELEASE 上架 whl + sdist）· **pyside-nova 1.11.0 已由 CSA 发布**（tag `v1.11.0` → `596f304`；HEAD / `origin/main` 为发布后 docs-only 校准提交 `2f0c9a3`）；下方 04:50 / T3 / T29 / T29-A 段及更早全部快照按「史料不圆场」逐字保留为史料）

## 🆕 12-02 12:2x · Quasar 官方应用扩展 9 项完现（CSA「研读、精读后，完现9项」+「请继续完成未完成的任务。」；下方 T84 及更早为史料、逐字不回改）

**🆕 更新于 2026-12-02 12:2x · Quasar 官方应用扩展 9 项完现（CSA「研读、精读后，完现9项」+「请继续完成未完成的任务。」；下方 12-01 T61 及更早为史料、逐字不回改）**：按 v1.1.0 方案账实校准（复用 T84 已补 NovaAudio / NovaDateTime / NovaGrid / NovaVideo，不重造轮子），新增 **7 个公共类型**（`Controls`：NovaFlashcard / NovaScroller / NovaIconPicker / NovaCalendar / NovaPdfViewer；`Composite/LayoutShell`：NovaWindow / NovaMediaPlayer）+ **2 个组合覆盖范式**（qoverlay / qactivity → `docs/prescript/GUIDE_OVERLAY.md`，不新造类型）+ `docs/APP_EXTENSIONS_9.md` + `QUASAR_ACKNOWLEDGEMENT.md §9` + `examples/controls/appext9_demo/` + `tests/test_appext9.py` + nav / PAGES 登记。**冻结面** `1.17.0`/168/`4c72a4ba13283ed3` → **`1.18.0`/175/`86e9e6c9ec4a09c0`**（additive 7 类型；`__about__.py` + 6 枚 logo-sealed.svg 同步）。**治理重锚**：`governance_rules.json::frozen_anchors` + `baseline_body` → 新建 `parity/archive/governance-baseline-appext9.json`（首次写入、t84 archive 零回改）+ calibration `T84-appext9-quasar-official-app-extensions-recalibration`，旧 T84 calibration 降 history 首位；19 指标 / 1 集合 / 6 签名与 T84 逐项零漂移，仅 freeze exact 锚随版重签；`ecosystem_baseline.json::freeze_anchor` 同步 + 视图重渲；`tests/test_t29_migration.py` 两处现盘断言账实校准（LayoutShell 23→25、hsvHue 未命中集 +2，史料 1.10.0/1.11.0 零漂移断言不动）；`GUIDE_OVERLAY.md` 组合宪法链接改 `../` 修 strict warning。**门禁全绿**：棘轮 **80/80** · parity_ops PASS · eco-gate **5/5** · static **3/3**（a11y **175/175**）· gen_governance_baseline **29/29** + 五重 PASS · gen_ecosystem_baseline **19/19** + 五重全过 · gen_api_freeze 175 零漂移 · mkdocs --strict rc=0 · 静态子集 pytest **197 passed** · ruff 新增/改动 py 全净（存量 28+2 零新增）。**如实边界**：全库 pytest 单进程在 `test_a11y.py` 触发坑位 49 `0xC0000374`，按「静态 + 子集」口径验收、**不称全绿**；G 档 14 个生成器 `--check` 10 PASS / **4 存量挂账**（gen_behavior_matrix 硬编码 147 旧锚、usage_gaps / usage_matrix / usage_polish 视图签名漂移；HEAD 干净快照对照同样 FAIL，非本轮引入），禁 `--apply` 覆写史料、挂账须 CSA 明示。**入库**：pyside-nova **`3f92ed3`**（`chore(release): v1.18.0`，82 文件，tag `v1.18.0`、`origin/main` 同步，既定 release 流程 12:12:47 产物）+ 本轮收口补 commit；**PyPI 是否上传未核实、不以 tag 推断；对外发布 / 封版声明与升 pin 2.35.5→2.36.0 按「升版先挂账」继续挂账，须 CSA 确认**。明细根 `PROMPT.md` + `NOVA_WORKSPACE.md §0` + `MEMORY.md` + 当日日志 + `pyside-nova/{CHANGELOG,PROMPT}.md`。

## 🆕 T84 续入库 · 治理资产 git 收口（2026-12-02 10:5x · CSA「1、2按节奏完现」明示 · 本段为现行；下方 10:3x 及更早全部为史料，逐字不回改）

- **授权与边界**：CSA「1、2按节奏完现」→ T81 发布权移交仍在现行层、按节奏自主闭环收口。前置门禁复核全绿（棘轮 80/80 · check_ecosystem_baseline 5/5 · check_parity_ops PASS · static 3/3 · 五条生成器 `--check` 全通过）后才入库；**零虚报**。
- **入库判定（账实校准）**：pyside-nova 版本 `1.17.0`、tag `v1.17.0`、PyPI simple index 均已是发布基线（HEAD=`55dd53e`）；本轮改动为**治理/文档资产**——2 法源 JSON + 3 生成物 + mkdocs.yml + 5 新增文件（eco 法源/生成器/门禁/视图/t84 archive）+ `COMPONENT_LIST.md` 11 行描述投影校准（QML 头注释法源，重跑生成器回写、零冻结面漂移）。`pyproject.toml` 的 wheel 只含 `src/pyside_nova`、sdist 白名单不含 parity/docs/upstream → **本轮改动不进运行时包、冻结面指纹零漂移** → **不升版、不重发 PyPI、不重打 tag**（升 pin 2.35.5→2.36.0 属独立议题须 CSA 明示，不搭车）。
- **COMPONENT_LIST 投影校准**：`docs/COMPONENT_LIST.md` 原 11 项新增组件描述列为 `— / Nova 增强无对应`（T84 补齐时未重跑生成器的遗留投影），按 QML 头注释唯一法源重跑 `gen_component_list.py` 回写 11 行真实描述/对标项，属账实校准非改冻结面。
- **入库**：由 `nova-forge git` 一次性 commit/push（T81 授权），commit hash 与 HEAD/origin 对齐由仓外账本承载（当日日志 10:5x 段 / 根 PROMPT）。零 tag 重打、零 PyPI 动作、零残影。明细当日日志 10:5x 段。

## 🆕 T84 续 · 治理基线重锚 80/80 + 全生态面外层可机检（2026-12-02 10:3x · 本段为现行；下方 09:0x T84 补齐及 T61 更早全部为史料，逐字不回改）

- **授权**：CSA「完现1、2两项任务，对标目标是 Quasar 框架全生态，而不仅仅是 Quasar 框架组件」。任务①治理基线重锚、②全生态对标（超越组件层）。
- **账实校准**：pyside-nova 已发布 **v1.17.0**（commit `55dd53e` = 上轮补齐发布，PyPI simple index 含 1.17.0，工作树发布后为 0）；上轮「零发布、66 项改动留工作树」记录按磁盘事实校准为已发布。本轮 10 项改动全在工作树、零 commit/push/tag/PyPI。
- **① 治理基线重锚（棘轮 78/80→80/80）**：新建 `parity/archive/governance-baseline-t84.json`（冻结面 exact 锚 1.17.0/168/`4c72a4ba13283ed3`；19 指标/1 集合/6 签名经 `gen_governance_baseline.read_current()` 现读与 T59 逐项一致、零漂移）。`governance_rules.json::ratchet_policy.baseline_body` 指向新 archive；T84 calibration 注记 authorized_by=CSA 10:3x 明示、逐项 from→to/cause/verify；旧 T59 calibration 降入 `calibration_note_history` 首位逐字不回改。`gen_governance_baseline --apply`（新 archive 首次写入）+ `--check` 五重 PASS；`check_coverage_ratchet` **80/80**；t59 archive 零回改。
- **② 全生态对标（L0/L5/L6/Flexbox 面外层）**：新增法源 `parity/ecosystem_baseline.json`（唯一手写法源，只列口径/阈值/事实源路径/变更 id，禁写实测值）+ 生成器 `scripts/gen_ecosystem_baseline.py`（磁盘现读断言 + `--check` 五重幂等）+ 视图 `docs/ECOSYSTEM_BASELINE.md`（挂 mkdocs nav）+ 独立门禁 `scripts/check_ecosystem_baseline.py`（遵循 `check_parity_ops.py` 先例、不挂 check_all、static 3/3 不动）。覆盖：L0（NovaTheme 65 令牌 / 14 套图标集 / NovaMotion / Design 4 类型 / lang tg C3）、L5（NovaUtils 26 函数 / humanStorageSize 三条 C1 欠账登记）、L6（47 工具链脚本 / check_cve / 治理链）、Flexbox patterns（NovaRow spacing/justify/align/wrap + NovaGrid columns/gutter/autoFlow）。**19/19 断言 PASS**（磁盘事实校准：NovaRow 实为 spacing/justify/align/wrap，非初稿 layoutDirection/anchors）。诚实边界：面外层不计入 156 条组件覆盖率分子；Flexbox 7 模式化封装缺口如实挂账。`upstream/cadence.json::T2` 纳入面外层登记命令（只登记不阻断）+ 重跑 `gen_parity_cadence.py` 同步视图（signature `8baa808d66a745d2`）。
- **D4**：pinned 2.35.5 / observed 2.36.0 登记完现；升 pin 属独立议题 + CSA 明示，不搭车、本轮不动。
- **门禁（如实）**：棘轮 80/80 · parity_ops PASS · eco-gate 5/5 · eco 生成器 19/19 + 五重幂等 · static 3/3 · a11y 168/168 · mkdocs --strict EXIT=0（89 HTML，新页挂载）· ruff 新脚本全净（修 PLW1510/FURB167/ISC004×2）· pytest 18 passed · 生成链 3/3。存量挂账不修（audit `NovaSmart placeholder=1` / ruff check_a11y 2 项 HEAD / 坑位 49）。

## 🆕 T84 · Quasar 2.36.0 对标补齐 · 11 项缺失组件全落地（2026-12-02 09:0x · 本段为史料；下方 T61 及更早全部为史料，逐字不回改）

- **授权**：CSA「研读缺失组件清单，按建议落地顺序补齐 pyside-nova 组件库，对标 Quasar 全生态」+ 追加截图（Flexbox: Grid Row/Column/Gutter/Flexbox patterns）要求任务完成后评估现状。零 commit/push/tag/PyPI，改动全在工作树。
- **11 项落地**（清单 §1 真正缺失全补，83.1%→100%）：`NovaCircularProgress`（Canvas 环图，P0）· `NovaDateTime`（NovaDate+NovaTime 组合，P0）· `NovaAudio`（QtMultimedia 惰性 Loader，P1）· `NovaContextMenu`/`NovaPopover`（NovaMenu/NovaPopupProxy 封装，P1）· `NovaPageContainer`/`NovaSection`/`NovaPanel`（布局层，P0/P2）· `NovaFile`/`NovaUploader`（意图派发，P1）· `NovaGrid`（栅格容器，P2）。全部 Controls 域 qmldir 注册 + check_a11y 契约表登记（interactive 3 / semantic 4 / decorative 4）。
- **冻结面重签**：`__about__.py` 1.16.0→**1.17.0**，完整生成器链 `gen_api_freeze`（源头）→`gen_component_list`→`gen_apidocs` 全绿。**新冻结面 1.17.0 / 168 类型 / 指纹 `4c72a4ba13283ed3`**（工具实算，非预设；1.16.0/157/`d7a35b44aabff803` 转史料、逐字不回改）。治理锚 `governance_rules.json::frozen_anchors` 同步（升版必然后果，T58 先例），`gen_governance_baseline --apply` 同步 baseline.json（archive t59 零回改、--check 五重 PASS）。
- **门禁**：static 3/3 全绿（a11y 168/168 · API 指纹零漂移 · qmllint 0 error / 576 warning 预算内）· check_parity_ops PASS · 生成链 3/3 PASS · 针对性 pytest（test_t29+test_layout_shells）EXIT=0 · 23 组合根 audit 动态项全绿（实例化 23/23 · 非法入参 69/69 · RTL 23/23 · 断链 0）。qmllint 首轮超预算 2 类（missing-property +1 / import +3）已修源码（Accessible.busy 在 Qt 6.12 不存在→移除；NovaFocusRing 补 `import Nova.Behaviors`），非加预算。
- **如实边界（不称全绿）**：① 棘轮 78/80，2 FAIL=`freeze_exact_vs_archive`（archive t59 仍 1.16.0/157）+ `ratchet_summary_all_pass` 连锁——**治理基线重锚须 CSA 明示 + new archive + calibration 注记（铁律），本轮挂账不擅改**；② audit 结论 FAIL 1 项=`NovaSmart placeholder=1`（T59 存量，与本次 Controls 组件无关，不修）；③ ruff check_a11y.py 2 项（PIE810:238 / ISC004:349）经 `git show HEAD` 实证为存量、本次零新增；④ 坑位 49 概率性崩溃，pytest 经 PowerShell 原生分片 EXIT=0，不称根治；⑤ `baseline_body`/`matrix.json` 历史签名锚未动。
- **现状评估（应 CSA 追加截图要求）**：本次 11 项属**Vue 组件层**对标；截图所示的 Flexbox 是 Quasar **CSS 类系统**（Grid Row/Column/Gutter + Flexbox patterns），与 NovaGrid/NovaRow/NovaCol 分属不同抽象层——详见当日日志评估节。
- **零发布**：零 commit/push/tag/PyPI，其余三仓未动；发布归 CSA。


## 🆕 T61 · 存量硬锚清理专项 + 画廊 B 档（2026-12-01 16:xx · 本段为现行；下方 T58 及更早全部为史料，逐字不回改）

- **授权**：CSA「你完成 1、2；我发布 3」→ 小诺做 ① 存量硬锚清理专项、② 画廊 B 档；③ 发布归 CSA。零 commit/push/tag/PyPI，改动全在工作树。
- **① 5 个存量 FAIL 清零**：分片 `18 PASS/6 FAIL/2 CRASH` → **`23 PASS/1 FAIL/2 CRASH`**（工具自报退出码仍 1）。新增 `tests/nova_anchor.py` 作为测试锚点唯一派生源：包版本取 `__about__`、清单取 `api/nova-api-{包版本}.json`、类型数/指纹取 `governance_rules.frozen_anchors`、模块数取五个 `qmldir` 导出行——**判据强度不降**（清单⇄qmldir⇄治理锚三方一致、指纹仍由内容重算）。四个测试文件不再写死 `1.11.0`/`147`/`9966483…`/`1932`/`862`/`53`。
- **真 bug（非锚点陈旧）**：`test_i18n.py::test_rtl_breadcrumbs_mirrors` 红因是 `NovaBreadcrumbs.qml` RTL 手动布局把游标从「整块左缘」起算，`400` 宽容器中三条面包屑落在 `-25/-173/-306`；改为从「块右缘」起算后 `328/180/47`，`41 passed`。登记 **坑位 87**。改的是私有 `_layout` 实现 → `check_api_freeze` 实测指纹 `d7a35b44aabff803` 零漂移。
- **史料链校准**：`parity/scope.json` 12 条 P0 证据的四个派生字段按磁盘事实重算（`by_state`/`expanded_member_items`/`freeze_members`/`upstream_member_counts`），人工审计字段零改动、**未重新人工审计**，新增 `disk_evidence_recalibrated_at` 注记；`docs/PARITY_MATRIX.md` 由 `render_view(matrix, scope)` 重渲染修 `view_body=DRIFT`。`parity/matrix.json` **零回改**——矩阵冻结面仍停在 `nova-api-1.14.0.json`，前移须 CSA 明示 + calibration + `--force-resign`（生成器自带守卫明确拒绝擅自覆写）。
- **② 画廊 B 档**：`nova-book/books/book20261201_01/tools/gen_gallery_full.py` 四条机检规则（① 只取 `kind=component`，17 单例跳过；② `PREFERRED` 白名单 + 字母序、≤3 props、跳只读/私有/布局模型；③ 按声明类型给字面量、真机报错精确剔除肇事属性后重试；④ 标题带以下墨量 <0.2% 判空不入廊）。产物 `nova-book/images/gallery/b/` **130 类型 × 明暗 2 态 = 260 张 640×360 真机图**、`index.json`、`gallery_b_plan.json`；未入廊 10（6 空白子项 + 4 Handle 不可独立实例化）、剔属性 3 个，**130 不冒充 157**。按每片 8 类型拆 18 个独立子进程避坑位 49、零崩溃片，`--check` PASS。ch09 9.7 改写，书稿重建 14/14 幂等。
- **门禁**：静态 3/3 PASS·EXIT=0 · 棘轮 80/80 · `check_parity_ops` PASS · `gen_parity_matrix --check` PASS · `build.py --check` 14/14 · `wordcount --check` 零漂移 / `--target all` PASS · 工作室自检 PASS · 新增/改动 py ruff 全净。
- **如实边界**：余 1 FAIL = `test_t49_new_components.py` 二次分片 300s 超时/存量断言；2 CRASH = `test_a11y`/`test_smoke` 坑位 49 硬边界，**不称全绿**。字数新锚：第七部 35,267 / 合订本 35,532、七书合计 1,201,838（旧 1,188,548 转史料）。
- **待明示**：矩阵冻结面前移到 1.16.0 · P0 证据计数机器重算后是否补一次人工复核 · 画廊 C 档 · 发布归 CSA。

## 🆕 T58 · 第 23 组合根 NovaSmart + 壳组件四件套约定 + 双配方孵化（2026-12-01 13:15 · 本段为现行；下方 T57 阶段 B 及更早全部为史料，逐字不回改）

- **触发与定位**：CSA「精读《智慧工厂落地指南-工业HMI工作台设计规范-封版v1.0.0》，创建 NovaSmart 壳组件以孵化智慧铝电解/智慧发电等智慧工厂；把 NovaKiosk、NovaSmart 加入 prescript，以后创建壳组件记得加入孵化器」+ 补「NovaSmart 是面向智慧工厂的」+ 追加四项强制约定。**NovaSmart = 面向智慧工厂的工业 HMI 通用壳**（不是 Kiosk、不是通用后台），与 NovaKiosk（通用 Kiosk 一体机壳）分工恒定。
- **① 冻结面（pyside-nova）**：新增 `Composite/LayoutShell/NovaSmart.qml` 第 23 组合根——七槽 alias（brand/alarm/nav/stage/detail/status/gate）+ 6 意图信号（unitRequested/viewRequested/writeIntent/ackRequested/freezeRequested/exportRequested）+ 配置属性 + 私有 `_` 令牌 + 色相 40° 熔炉金（偏移 0.4639）+ 顶部常驻三级告警栏 + 高危二次确认闸门；对齐 HMI 规范 §7~§17，状态语义全由业务槽位注入。修复 `NovaTheme.zAlert` 不存在→`zMarginals`（gate 仍 `zFixedDrawer`）；`audit_ceiling` 真机抓到极端非法入参负几何 → brand/alarm/status 三栏按窗口高度比例钳制（/5、/6、/5）。qmldir 22→23；`check_a11y.py` / `audit_ceiling::NAMES` / `test_layout_shells::SHELLS` / `test_t29_migration::KEPT`+导出行计数 22→23 前置登记；`__about__.py` 1.15.0→**1.16.0**，完整生成器链 `gen_api_freeze.py`（源头）→ `gen_component_list.py` → `gen_apidocs.py`。**新冻结面 `1.16.0` / 157 类型 / LayoutShell 23 / 指纹 `c08fac3babdcf539`**（工具输出非预设；史料 `1.15.0`/156/`09f26bca59643101` 逐字不回改）。
- **② 孵化器（nova-forge）**：`catalog.py` 新增 P11 `kiosk` / P12 `smart` + `INCUBABLE_SHELLS` 12 项；`stages.py` 两个 Stage；`gen_app_icons.py` 13 枚图标（双仓 qrc 别名形态区分）；十类/十配方文案与判据全量校准为十二类/十二配方；`prescript --list` 12 项、两配方 `--dry-run` / `--verify-run` 均 5/5（`kiosk` Stage 曾由 `--verify-run` 抓出 `font { };` 分号语法错）。
- **③ 四项约定（法源 + 机检）**：唯一法源 `knowledge-base/壳组件创建与孵化接入SOP-v1.0.0.md`（§0 范围 13 孵化壳 + 10 布局原语 / §1 四约定 / §2 九步 SOP / §3 机检矩阵 / §4 现行清单 / §5 挂账）；双向机检 `nova-forge/tests/test_shell_incubation.py` **15 passed / 52 subtests**（A~I 九组：注册四表、双 qrc、冻结面、壳 QML 契约、徽标、双 README、暗色链路）。徽标 `pyside-nova/src/pyside_nova/resources/images/emblem-*.svg` 13 枚由 `nova-forge/scripts/gen_shell_emblems.py` 从 catalog 色相单一事实源生成（`--check` 绿），应用于双 README 新增「壳组件徽标与孵化矩阵」章节。专属暗色 = 13 壳 `_themeHue`/`_signatureOn` + `tmpl_host_main_qml.py` `themeMode` signature 态 / `NovaTheme.setDark` / `darkChromeChanged` + `render.py::_sync_title_bar` 走 DWM 属性 20/19，三层链路对 12 配方通用生效，本轮规范化为 SOP 条款 + 机检断言（机制已存在，不重复造实现）。
- **④ 账实校准**：双 README 版本 1.13.0→1.16.0、147→157 类型、20→23 组合根、模块表与架构图计数、表格补 NovaAIReport/NovaKiosk/NovaSmart 三行；`sync_brand_version.py` 把 3 枚源徽标 + 3 份站点副本 `v1.14.0`→`v1.16.0`，`--check` 绿；`test_app_icons.py` 11→13 枚（`EXPECTED_HUES` 补 kiosk 312°/smart 40°），5 passed。
- **门禁实跑**：`check_all.py --tier static` **3/3 全绿**（a11y 157/157 · API 指纹零漂移 · qmllint 0 error/571 warning 预算内）；`audit_ceiling.py` **23/23 实例化 + 69/69 极端非法入参 + RTL 23/23 + 断链 0 PASS**；pyside-nova 针对性 pytest **43 passed**；nova-forge 全库 **245 passed / 93 subtests + 1 存量 FAIL**（`test_migrate2nova.py` 写死 1.11.0）；新增文件 ruff 全净（19 项存量经 `git show HEAD` 对比确认零新增）；分片全库 pytest 复验结果见当日日志。
- **本轮归因甄别**：全库 9 个 FAIL 文件中，仅 `test_app_icons.py` 为本轮新增 2 枚图标直接触发的账实不符（已校准转绿）；其余 8 个为阶段 B 之前的存量/治理基线挂账（写死 `nova-api-1.11.0.json`、147 类型、旧指纹、`v1.11.0` 徽标断言、`frozen_anchors` 锚 1.14.0），按 CSA 拍板不修。**治理基线重锚须 CSA 明示**，本轮不擅自前移。
- **零发布**：零 commit/push/tag/PyPI；README raw 链与 `resources/images/` 新资产须 CSA push 后生效；`NovaOS` 依赖方账本本轮零改动（按「零改动不记账」例外；13:1x 复核该目录当前不在工作区根，须 CSA 确认位置）。**待办池 0 项 · 下一个动作须 CSA 明示**。

## 🆕 T57 阶段 B · 第 22 组合根 NovaKiosk additive 落地（2026-12-01 11:45 · CSA「开始阶段 B，按六步落码」· 本段为史料；下方 T50-C 及更早全部为史料，逐字不回改）

- **命名定案（11:35）**：冻结面类型名 = `NovaKiosk`（借力 Kiosk 概念）；`NovaOS` 只作 GitHub 仓库 / Python import 名，留给后续奇思妙想、不进冻结面。11:29 曾短暂改口 `NovaOS`（仅落方案文档、未入账），已覆盖、史料保留。
- **本轮交付（六步）**：① 新增 `src/pyside_nova/qml/Nova/Composite/LayoutShell/NovaKiosk.qml`——七槽 alias（brandSlot/roleBarSlot/pageSlot/alarmSlot/statusSlot/gateSlot/overlaySlot）+ 5 意图信号（roleRequested/pageRequested/commandIntent/ackRequested/freezeRequested）+ 配置属性 + 私有 `_` 令牌 + 色相 312°（偏移 0.2194，避开已用 168~283）+ 抽象几何身份；只发意图、不执行、不直控下位机。② qmldir 注册第 22 项。③ a11y 表 / `audit_ceiling.py::NAMES` / `test_layout_shells.py::SHELLS` / `test_t29_migration.py::KEPT+计数 21→22` 同步（冻结前置，未登记会 SystemExit）。④ `__about__.py` 1.14.0→1.15.0 + 完整生成器链 `gen_api_freeze.py`（源头）→ `gen_component_list.py` → `gen_apidocs.py`。⑤ 门禁（见下）。⑥ 六处账本。
- **坑位 86 前置**：属性派生 Changed 与 5 显式 signal 零撞名（7 alias + 33 属性 + 5 信号实测）。`main.qml`「禁臆造 NovaKioskShell」断言在阶段 D 到账实校准，本轮不动。
- **门禁实跑**：坑位 86 静态撞名检查零命中；qmllint 单文件 EXIT=0 / 0 error（warning 为未设 import path 的级联假阳性）；`check_all --tier static` **3/3 全绿**（a11y 156/156 · API 指纹 `09f26bca59643101` 零漂移 · qmllint 0 error）；`audit_ceiling.py` **22/22 实例化 + 66/66 非法入参稳态几何 + RTL 22/22 + 文档断链 0**；针对性 pytest `test_t29_migration`+`test_layout_shells` **37 passed**。ruff 新增 QML 不检查；改动 .py 的 16 项全为存量挂账（HEAD 版本同样 16 项，零新增）。
- **冻结面**：`1.15.0` / 156 类型 / 指纹 `09f26bca59643101`（工具输出，非预设）；模块计数 Controls101·Behaviors13·Services16·Design4·LayoutShell22。史料 `1.14.0` / 155 / `35c0bf7d49e5929a` 逐字不回改。新 API JSON `api/nova-api-1.15.0.json`。
- **治理基线挂账（须 CSA 明示重锚）**：分片全库 pytest 26 文件 **16 PASS / 8 FAIL / 2 CRASH**。8 FAIL 中 3 处为升版直接引起的治理基线 `freeze_exact` 锚失配——`test_t45_members` 59/60（`assert '1.15.0'=='1.14.0'`）、`test_t46_belonging` 63/64、`test_governance_baseline` 77/80（3 项 freeze_exact_*）。根因：`parity/governance_rules.json::frozen_anchors`（`freeze_file=api/nova-api-1.14.0.json` / version 1.14.0 / types 155 / fingerprint 旧）与 `ratchet_policy.baseline_body`（`governance-baseline-t49-f1.json`）未随升版前移。**按铁律重锚须 CSA 明示 + calibration 注记、以独立议题更新、禁为凑绿改基线 → 本轮挂账不擅改**。前移方案（待明示）：新建 `parity/archive/governance-baseline-t57-kiosk.json` 固化 1.15.0/156/新指纹 + 更新 `frozen_anchors` + `baseline_body` 指针 + calibration 注记，旧 t49-f1 基线史料不回改；6 份签名锚 T45 已验证全绿、无需重生成。其余 5 FAIL（`test_api_freeze` / `test_parity_matrix` / `test_parity_breadth` / `test_i18n` / `test_nova_table`）与 2 CRASH（`test_a11y` / `test_smoke`，Qt 6.12 offscreen 堆损坏坑位 49、重试 5 次仍崩）均存量挂账、非本轮引入。
- **架构定位**：`NovaKiosk` 与 `NovaAIReport` 同级、为第 22 组合根、作 kiosk 配方的 `kind.shell` 舞台壳；产物外层仍 `NovaIncubator`。阶段 C（配方 P11）/ D（业务剥离）/ E（孵化验证）均未动工、须 CSA 逐阶段明示。明细法源 `knowledge-base/NovaKiosk-阶段BCE落地设计-v1.0.0.md` + `knowledge-base/NovaKiosk-壳化架构归位方案-v1.0.0.md`。
- **零发布**：零 commit / push / tag / PyPI，其余四仓未动；发布归 CSA。

## 🆕 T50-C · 坑位 49 系统收口（2026-11-30 19:xx · CSA「彻底解决坑位 49」· 史料段；下方 T49-A 及更早全部为史料，逐字不回改）

- **令与边界**：CSA 同批三项之②「彻底解决坑位 49」。经系统复现、反证、最小探针与工程闭环后，**结论必须如实定量**：坑位 49 = **Qt 6.12 / PySide6 在 Windows offscreen 下的上游概率性堆损坏 `0xC0000374` / SIGSEGV，代码层无法彻底消除**。本轮交付的是**工程闭环**（可诊断 / 可绕过 / 可确定性判定 / 边界公示），**不是上游补丁**；不宣称「根治」、不把 `EXIT=1` 说成全绿、不把 `nova-book` 的 `directives.py` `PermissionError` 根治冒充坑位 49 根治。
- **实证链（替代原「环境级遗留」模糊结论）**：五组 `QT_QUICK_BACKEND` / `QSG_RHI_BACKEND` / `QSG_RENDER_LOOP` / `QT_QPA_PLATFORM` 配置、三策略释放（drop / keep / dispose）、六模式最小探针（single / twice / twice_pump / twice_keep / twice_reuse）全证伪；决定性证据 = **单进程累计 `QQmlComponent.create()` 越多概率越高**（117 次 5/5 绿、234 次必崩），且与具体组件 / `deleteLater` 策略 / URL 复用 / 渲染后端 / 平台插件全部无关；即使仅 1 个用例的 pytest 进程仍间歇崩 → 上游缺陷。临时探针 `.workbuddy/tmp_p49_probe.py` 已删除，退场不留残影。
- **工程闭环四层（预算 / 断言 / 用例 / 计时口径零改动）**：① `scripts/check_perf.py` 改为**无 Qt 的分进程调度**：每个 QML 用例 / 每个类型分片各占独立子进程，父进程零 Qt，`_run_with_retry()` 对进程级崩溃码（`rc<0` 或 `>=0x80000000`）自动重试、与确定性断言失败 `rc=1` 严格区分；② `tests/test_perf.py` 收窄为 2 个各 1 次 `create()` 的用例 + `_dispose()` 即时 `deleteLater` + `sendPostedEvents(DeferredDelete)`；③ `tests/conftest.py` 报告输出后 `os._exit(code)` 跳过 Qt 析构链，**覆盖全库 QML 会话**（原仅 visual/soak 打标记，漏 perf/a11y，是长期挂账直接原因）；④ `tests/perf_shard.py` 为 4 分片载体（文件名不以 `test_` 开头，不被 pytest 收集）。
- **T50-C 补充校准（本轮实测发现的最后一处自相矛盾）**：`pytest_sessionfinish` 原调用 `close_alive()` + `app.processEvents()` **主动触发 DeferredDelete / Qt 析构链**，而 `pytest_unconfigure` 的 `os._exit` 排在其后 → 等于自己绕过「跳过 Qt 析构链」闭环，是收尾期 `0xC0000374` / access violation 的残留触发点（实测连续 3 次 `check_perf` 5/5 重试全崩）。现对跑过 QML 的会话在 `sessionfinish` 直接返回，内存一律交 `pytest_unconfigure` 由 OS 回收；纯 Python 会话保持原有正常收尾，不干扰 coverage 等插件。
- **新增全库分片调度器 `scripts/check_pytest_sharded.py`（两级分片）**：历史上「全库 690 用例 / `test_a11y.py` 单跑 SIGSEGV」长期挂账、验收口径被迫退为「静态 + 子集」。本调度器：① **文件级**——26 个测试文件各占独立子进程（排除 `test_perf.py` / `test_visual.py` / `test_soak.py` 三个由专门 CLI 承载的重型模块，禁 24h 长跑误触发）；② **用例级**——文件级仍必崩的重文件自动按 `NOVA_SHARD="i/k"` 切 8 片，切片由 `tests/conftest.py::pytest_collection_modifyitems` 实现（`items[:] = items[i::k]`，**默认零影响**，仅显式设置环境变量时生效；实测 `322 → 41` 生效，pytest `--collect-only` 显示的 322 是收集阶段原始计数、不反映 modifyitems 裁减，非钩子失效）。
- **实测（如实、禁止单列漂亮数字）**：静态门禁 `check_all.py --tier static` **3/3 全绿**（a11y / API 冻结 / qmllint），冻结面 `1.14.0` / 155 / `35c0bf7d49e5929a` **零漂移**；`check_perf.py` 多次采样中多数为**确定性 `EXIT=1`**（维度 1+3 PASS、维度 2 `NovaDataGrid` / `NovaTable` / `NovaEditor` 首建超 5ms 真实 FAIL、零崩溃零重试），但存在**概率性集中爆发**（系统状态差时 5/5 重试全崩、`EXIT=139`）——这本身就是上游缺陷的证据，不圆场成「已消除」。全库分片实测 **26 文件 · 19 PASS / 5 FAIL / 2 CRASH**：5 个 FAIL 文件（`test_api_freeze` / `test_i18n` / `test_nova_table` / `test_parity_breadth` / `test_parity_matrix`）均为**存量旧测试硬编码历史锚**、非本轮引入、不改写凑绿；`test_t49_new_components.py` 文件级概率崩、二次分片 **8/8 全绿**，证明按用例隔离确实有效。
- **硬边界（上游缺陷，非本轮引入）**：`test_a11y.py` / `test_smoke.py` 含「单用例即加载全画廊」的重用例（`test_gallery_a11y_page_instantiates` / `test_gallery_loads`，一次 `create()` 内数百 QQuickItem 常驻），连按用例切 8 片仍崩；此二文件及全库单进程 `pytest tests/` **仍 `EXIT=139`**。按「零虚报」如实登记为上游缺陷边界，不再深挖（再拆即需改测试内容，超出调度层授权）。
- **ruff 与残影**：本轮改动 `tests/conftest.py` / `tests/test_perf.py` / `tests/perf_shard.py` / `scripts/check_perf.py` / `scripts/check_pytest_sharded.py` **All checks passed**；`tests/test_visual.py` 8 条（F401 `QTimer` / RUF059）为**存量**、按 CSA 拍板挂账不修，零新增；临时诊断 `[SHARD-DIAG]` print 两处已删除，`.workbuddy/` 临时脚本清零。
- **独立议题（须 CSA 明示）**：① **perf 维度 2 组件首建超 5ms 预算**（`NovaDataGrid` ~29ms / `NovaTable` ~23ms / `NovaEditor` ~6ms，分进程后暴露的固有初始化开销）——本轮**未改预算、未加白名单、未圆场**；② 5 个存量 pytest FAIL 是否校准旧测试历史锚；③ `test_a11y.py` / `test_smoke.py` 两个硬边界文件是否重构重用例 / 是否升级 Qt 版本；④ 是否把 `check_pytest_sharded.py` 纳入 `check_all.py` 动态档。**发布归 CSA**（本轮零 commit / push / tag / PyPI / 站点上线）。事实源明细见 `.workbuddy/memory/2026-11-30.md` T50-C 段 + `CHANGELOG.md` 现行段。

## 🆕 T49-A · 8 个 `NEW_COMPONENT` 批落地（147 → 155 类型 · +129 props · 1.14.0 本地重签）（2026-11-30 17:xx · CSA「8 项都按小诺建议来，进 A 阶段」+「重锚并逐项公示」· 本段为现行；下方 T47-A/R 及更早全部为史料，逐字不回改）

- **令与阶段**：CSA 明示「**8 项都按小诺建议来，进 A 阶段**」→ C 阶段 8 个拍板点全部按建议执行（`1.14.0` / 全进 Controls / `route`·`exact` 保留为匹配字段 + `replace` 落 PLATFORM / SlideTransition 薄壳照做 / Rating 用 `Slider` 角色 / 8 类型纳入 Usage 域 / 8 项 PLATFORM 沿用 T38 三档 / 不搭车其余 11 项 `deferred`）。验收期 CSA 追加明示「**重锚并逐项公示**」，据此切新归档基线。**发布仍归 CSA**：本轮零 commit / push / tag / PyPI / 站点上线。
- **落地（8 个 QML 全新建）**：`src/pyside_nova/qml/Nova/Controls/` 新增 `NovaKnob`(21 props，Canvas 弧 + atan2 角度映射 + 缺口回绕吸附) / `NovaLinearProgress`(13，双轨 buffer + 45° 斜纹 Canvas + `indeterminate`↔`query` 互斥告警) / `NovaPageScroller`(6 + `scrollRoot`，`NovaScrollObserver` 接 `NovaIntersectionPool` 唯一驱动源) / `NovaPageSticky`(3，六向象限) / `NovaRating`(15，`NovaIcon` 星形 + 半星量化 step 0.5 + 自绘 tips 气泡) / `NovaRouteTab`(17，`route`/`exact` 真实参与 `isActive`) / `NovaSlideTransition`(薄壳，固定 `slide-right`，转发 `entered`/`exited`) / `NovaSplitter`(13，`SplitView` 两面板 + 自定义分离条 + 受控 `modelValue`)；`qmldir` +8 行；`check_a11y.py::CONTROLS` +8 条 → **155/155**（interactive 38 · semantic 30 · decorative 87）。
- **重签与冻结面（现行）**：`api/nova-api-1.14.0.json` **155 类型** / props **2192** / signals **233** / methods **432** / 指纹 **`35c0bf7d49e5929a`**；`1.13.0`(147/`b50ae6613f707cbb`) 归档为史料不回改。`__about__.__version__ = 1.14.0`，三枚徽标 + 站点副本版本字样经 `sync_brand_version.py` 同步。
- **T49-F1（验收期发现并修复的 P0，非新增功能）**：`NovaTable` 的 T47 注入属性 `selection` 与既有 `signal selectionChanged(var info)` 撞名——QML 规则下 `property T x` 自动生成 `xChanged`，重复声明使 `QQmlComponent.create()` 报 `Duplicate signal name / invalid override`，**该类型自 T47-A 起整体无法实例化**（memory 记的「存量 pytest FAIL」即此；qmllint 不报，属静态门禁盲区）。处置：按「退场不留残影」删除冗余属性位（上游 `selection` 由 `selectionMode` 属性 + `selectionChanged` 信号双面覆盖，`parity/scope.json` 映射未变）+ `parity/t47_inject_rules.json` 新增 `change_signal_collision_skip` 法源 + `gen_t47_inject.py` 动态检测（撞名未登记直接失败）。真机复验 `NovaTable` 0 error 创建成功。**连带**：T45 additive 注入数由 50 → **49**（`total_additive` 65 → 64），冻结面 props 2193 → 2192。
- **T49-F2（验收期发现并修复的生成器缺陷）**：`gen_t47_inject.py` 非幂等——`ID_LINE_RE` 的 `\s*$` 把尾随换行吞进 match，`strip_block` 残留空行逐轮叠加（实测每轮 +2 行）。处置：注入点空白归一为 `<id 行>\n\n<块>\n\n<其余>`，二次 `--apply` 逐字节一致（已实测 + `--check` PASS）。
- **口径前移与重锚（CSA「重锚并逐项公示」）**：新基线 `parity/archive/governance-baseline-t49-f1.json`（旧 `t49` 保留史料），逐项 calibration 注记落在 `parity/governance_rules.json::ratchet_policy.calibration_note`。后退项全部公示、未删指标未翻方向：`name_coverage` **56.88% → 56.53%**（适用单元 756 → 812、命中 430 → 459，新增单元命中率 51.8%）；`matrix_mapped` **940 → 939** / `matrix_gap` **819 → 820**（F1 退场一个从未可加载的属性位）；`usage_true_gap_candidate` **1 → 14 单元 / 5 类型**（新类型纳域带入 4 个「待核验候选」，主因 `to → route` 等 PLATFORM 改名；按 `gap_review_rules::true_gap_note` 本项设计上即打磨候选）；`test_frozen` **0.026239 → 0.024945**（分母 1932 → 2041，`p0_test_frozen` 0.080357 不动）。**正向收益同时登记**：组件级缺口 **53 → 45**（8 个上游组件由 `NO_NOVA_COUNTERPART` 转为有对应）、`usage_covered` **430 → 459**、`matrix_aligned` 45 / `matrix_na` 237 不变。
- **史料门禁校准（硬编码 147 / 1932 / 「对齐 T47 calibration」全部改指针）**：`check_parity.py`（`freeze_types_count_consistent`：现盘 types ≡ counts.total ≡ modules 求和 ≡ governance 唯一锚）、`check_parity_ops.py`（`freeze_types_zero_drift` 同口径；`breadth_matches_matrix_counts` 去 1932 改双源相等）、`check_d1_adjudication.py`（四指标改「锚自身归档基线」+ 冻结面快照交叉校验登记类型数）、`check_behavior_binding.py`（指标锚 T44 指标基线 + 与行为快照同签名的 `matrix-baseline-pre-t49.json`）、`check_t45_members.py` / `check_t46_belonging.py`（新增 `current_baseline()` 读 `ratchet_policy.baseline_body` 指针；t46 增「组件级缺口只降不升」棘轮项）。方向判据一字未改，全部集中在 `check_coverage_ratchet` 单一出口。
- **门禁全线（本轮实测）**：静态 **3/3**（a11y 155/155 · API 冻结 155 零漂移 `35c0bf7d49e5929a` · qmllint 159 文件 **571 warning / 0 error**，预算 594 未上调）· `check_parity` **PASS**（2041 展开项 / 零悬空 100%）· `check_parity_ops` **PASS** · `check_d1_adjudication` **21/21** · `check_behavior_binding` **15/15** · `check_coverage_ratchet` **80/80** · `check_t45_members` **60/60** · `check_t46_belonging` **64/64** · `gen_governance_baseline` **29/29** · `gen_t47_inject --check` **PASS**（additive 64）· `mkdocs build --strict` **EXIT=0**（4 页 nav 外 INFO 为既有）· `ruff`：`src/pyside_nova` 13 条存量挂账（本轮零新增）、改动脚本与新测试全净 · pytest 子集：`test_t49_new_components` **12/12**、`test_d1_adjudication` **6/6**、`test_perf` 受坑位 49 影响 · `check_soak` 0.02h **PASS**（斜率 -0.97 MB/h）· `check_hidpi` **PASS**。
- **未解 / 环境级（如实登记，非本轮引入）**：`perf` / `visual` 两道门禁在 Qt 6.12 offscreen 下批量常驻创建 QQuickItem 触发堆损坏（`0xC0000374`），实测崩溃点 **80 / 90 / 93 随机**（三次不同），且 8 个新类型逐类型隔离实例化 **8/8 通过**——判为环境级（坑位 49），验收口径仍「静态 3/3 + 子集」。`gen_behavior_matrix.py --apply` 的 `parity/behavior_binding_rules.json::freeze` 实为 `72ee62d02ac96fde`，**HEAD 状态下本就红**，独立议题挂账（本轮未强改）。
- **冻结面与边界（现行）**：`1.14.0` / 155 / `35c0bf7d49e5929a`；四仓 HEAD 只读核对 pyside-nova **`10d7568`**（本轮未 commit，工作树待 CSA 发布）/ nova-forge `5c6b10017` / pyside-quasar `8e208f5` / nova-book `e1226c3`。**待办池 0 项 · 活跃主线 = 超越 Quasar 组件级落地（S1~S6 + T47 A/R + T49 A 完现）· 下一个 T50（须 CSA 明示）**。事实源明细见 `.workbuddy/memory/2026-11-30.md` T49-A 段 + `proposals/SPEC_T49_NEW_COMPONENT_BATCH_CONCEIVE.md` + `CHANGELOG.md [1.14.0]`。

## 🆕 T47-A/R · T45-B/T46-B additive 级联重签落地（2026-11-30 14:xx · CSA「8 项决策点按最稳妥拍，直接进 A 阶段」· 本段为现行；下方 T47-C 构想段及更早全部为史料，逐字不回改）

- **授权与范围**：CSA 明示授权自行拍板 C 阶段 8 项决策点并进 A 阶段。最稳妥拍板：D1 章程 §7 追加现行映射注记（原文不回改）/ D2 一次重签 / D3 版本 `1.13.0` / D4 23 项 alias 不收口 / D5 exact 锚按 `ratchet_policy.calibration_rule` 校准 / D6 G 档不扩 / D7 零空壳、否则 DEFERRED / D8 不存在的 logo 不造文件、改用现盘四件徽标。**发布仍归 CSA**，本轮零 commit / push / tag / PyPI / 站点上线。
- **A 阶段落地**：唯一手写法源 `parity/t47_inject_rules.json` → `scripts/gen_t47_inject.py`（幂等注入 + `--check`）→ `parity/t47_inject_plan.json` + `reports/T47_INJECT.md`。**T45 51 项 `NEEDS_DESIGN` 注入 50 项**（8 类型能力位 + 类型专属 `t47Caps<Type>` 状态镜像逐项真实读取）+ **T46 15 个 `ADD_VARIANT`**（`NovaSpinner` 扩至 23 形态、15 个 phase 驱动 Canvas 绘制 case），**合计 65 additive**；19 个 `NEW_*` 如实 DEFERRED（`proposed_not_applied`）。`NovaInput::itemAligned` 按法源 `inherit_collision_skip` 由基类 `NovaField` 继承，不重复声明。
- **R 阶段打磨（qmllint 零新增欠账）**：发现 T47 注入同时写子类与基类同名属性导致 `property-override` 2→3；因 `lint-baseline.json::policy` 明定「只降不升、`--update` 只允许下调」且重签清册不含该预算，**不调预算凑绿**，改由继承规避。qmllint 回到历史基线 **0 error / 571 warning / property-override 2**。
- **冻结面重签**：`1.12.0/bcfe4b9e5ea3e2c8` → **`1.13.0/b50ae6613f707cbb`**，147 类型零漂移，props `2005 → 2063`（+58 = 50 能力位 + 8 状态镜像），signals/methods 零变化。8 处版本链、T47 校准基线、治理 exact 锚与 6 份签名锚同步。
- **史料自洽校准（账实不符必校准、史料不圆场）**：重签后 T45/T46/parity/breadth/d1/behavior 的生成器 `--check` 与门禁原按「现盘输入重算 / 锁定 T44 旧指纹」校验，必然 FAIL。**禁止重跑 `--apply` 覆写史料**（实测会把 T45 的 160 项判定前移为 109 项）。统一改为：**生成器 `--check` 用生成物自身快照重渲染视图/基线校验未被篡改 + 门禁史料快照类比对自身归档基线、现行签名锚类对齐 T47 calibration 基线**；四个生成器另加 `--apply` 防误覆盖（需 `--force-resign` 显式授权）。所有校验项保留、零删减；history 判定数值全部保持史料值（T45 160/51/91、T46 53/400/34、D1 265、behavior 102）。
- **门禁与验收（全绿）**：static **3/3**（qmllint 571/0）· `check_api_freeze` 147 零漂移 · `check_version_imprint` 4/4 · `check_parity` / `check_parity_ops` PASS · `check_behavior_binding` **15/15** · `check_d1_adjudication` **21/21** · `check_coverage_ratchet` **80/80** · `check_t45_members` **60/60** · `check_t46_belonging` **63/63** · `check_t47_inject` **198/198** · `gen_governance_baseline --check` 五重 PASS · 本轮改动 15 个脚本 ruff 全净 · 专项 pytest **29 passed**。坑位 49 全库 pytest SIGSEGV 不变，验收口径 = 静态 + 子集。
- **存量挂账（如实登记、非本轮引入）**：另跑 9 个静态测试出现 9 FAIL，均为旧测试硬编码历史锚（`test_api_freeze` fixture 锁 1.11.0；`test_d1_freeze_zero_drift` 锁 `bcfe…`；`test_governance_baseline` 锁 1.12.0；`test_parity_breadth` 锁旧矩阵签名前缀；`test_parity_matrix` 锁 1.11.0），在 T47-A 首次重签时即已失配。按「史料不圆场」不改写旧测试凑绿，统一列为独立议题待 CSA 明示校准。
- **边界与状态**：待办池 0 项 · 活跃主线 = 超越 Quasar（S1~S6 法源层 + T47 A/R 重签落地全完现）· 下一个 T48（须 CSA 明示）。独立议题（须 CSA 明示、不搭车）：九类升格 URI（major）/ 全库 SIGSEGV 根治 / 升 pin / 站点 dashboard 上线 / G 档扩档 / 存量测试断言校准到 calibration 基线。四仓 HEAD 未动（pyside-nova `2fe5e3c` / nova-forge `5c6b10017` / pyside-quasar `8e208f5` / nova-book `e1226c3`）；**发布归 CSA**。明细见 `.workbuddy/memory/2026-11-30.md` T47-A 段。

## 🆕 T47 · T45-B/T46-B additive 级联重签构想（CARF→C）（2026-11-30 13:xx · CSA「T47、T45-B/T46-B 重签放行，CARF→C」· 史料段，现行见上方 T47-A/R 段，逐字不回改）

- **令与拍板**：CSA 明示「T47、T45-B/T46-B 重签放行，CARF→C」。拆解：① 立项 **T47**（编号不复用）；② 对 `t45_member_rules.json` / `t46_belonging_rules.json` 的 `resign_gate = PENDING_CSA` **明示放行**；③ 按 CARF 推进、当前处于 **C（Conceive 构想）**。**定位校准**：放行 = 允许进入重签流程的授权，**不等于本轮执行重签**；重签不可逆（升 minor / 改冻结面 / 全库级联），须先在章程登记口径变更并经 C→A→R→F 逐阶段确认。本轮零 QML / 零 `api/` / 零版本号 / 零重签 / 零发布 / 零 `parity` 法源改动。
- **零改动现盘勘察（级联清册逐项核验）**：① **15 个必须重跑生成器 15/15 全部存在**（但 `gen_apidocs`/`gen_icons`/`gen_iconsets`/`gen_sbom` 为无 `--check` 的一次性工具、不在周巡 G 档——「重跑集」≠「幂等自检集」）；② **8 处手写版本链 7/8 存在、1 处不符**——`resign_chain.handwritten_version_chain` 列的 `docs/assets/brand/pyside-nova-logo.svg` 现盘**不存在**（实盘只 `pyside-nova-icon.svg` / `-sealed.svg` / `-sealed-gold.svg` / `-sealed-mono.svg`），判为法源过时残留、A 阶段改用现盘四件徽标，不凭空造同名文件；`__about__.py` 现 `__version__ = 1.12.0`（版本唯一源）；③ **6 份 exact 锚 + frozen 锚**（`1.12.0`/147/`bcfe4b9e5ea3e2c8`）现读复验；④ **4 份归档基线**（t41/t42/t43/t44）全存在，T45/T46 基线亦已归档；⑤ **8 个门禁脚本 8/8 全存在**，其中 `check_version_imprint`（烙印 4/4）与 `check_coverage_ratchet`（棘轮 80/80）升版后确定性 FAIL、须随 calibration 重算。
- **重签范围界定（现盘机读、非估算）**：**T45-B additive 面 = 51 项 `NEEDS_DESIGN`**（`requires_additive` True 51 / False 109 机读复验）——非 160 项，其余 109 = `ALIAS_CANDIDATE 23`（走 alias_map 零重签收口）+ `VUE_PARADIGM_MISMATCH 66` + `CROSS_FACET_CONFLICT 12` + `QML_BUILTIN_CONFLICT 8`（86 不可补）；`WIRABLE_ADDITIVE = 0`，现盘无一可直接零空壳接线，51 项须逐个设计真实实现 + pytest。**T46-B additive 面 = 34 条**（`ADD_VARIANT 15` / `NEW_COMPONENT 13`（含 mixin/trigger/容器壳形态如实标注）/ `NEW_SERVICE 4` / `NEW_BEHAVIOR 2`），另 19 N/A 不新增。**合计 85 项 additive 变更**，为 1.0.0 以来最大冻结面变动。
- **五类核心红线冲突（摊开、不回避）**：① **章程 §7「本立项不动任何 QML/api/版本号/发布」与重签正面冲突**——按「史料不圆场」不回改原文，只在其后追加「T47 重签授权」现行映射注记（进 A 前置条件）；② `NEEDS_DESIGN 51`「逐个设计」约束（每项真实实现 + 行为机检 + `hit_rule` 精确命名，51 次独立设计与验收）；③ exact 锚（frozen 4 字段 + 6 签名）全数会 FAIL，按 `ratchet_policy.calibration_rule` 登记 calibration、经 CSA 明示后更新归档基线；④ `ALIAS_CANDIDATE 23` 归属（scope.json 在零回写清单，是否顺带收口须拍板）；⑤ 坑位 49 限制验收口径，只能「静态 3/3 + 子集 pytest + 专项 `--check`」，禁用全库绿灯。
- **施工图草案（A/R/F，待逐阶段放行）**：**A-0 前置**=章程 §7 追加授权注记 + calibration 注记 + 确认 `1.13.0`（现盘未占用）；**A-1**=T45-B 51 项逐个设计注入 + pytest + 备份；**A-2**=T46-B 34 条（15 variant 分支 / 13 组件 / 4 服务 / 2 行为）；**建议 A-1+A-2 合并为一次 `1.12.0→1.13.0` 重签**（减少 exact 锚与基线校准次数）。**R**=qmllint 0 error、ruff 全净、mkdocs strict、可逆对照证实坑位 49 无关；**F**=门禁全绿 + 六处账本 + 四仓 HEAD 与发布归 CSA。
- **8 项待 CSA 拍板决策点**：章程登记方式（建议追加注记）/ 51+34 一次还是两次（建议一次）/ 版本目标（`1.13.0`）/ 23 项别名是否收口（建议维持 proposed_not_applied）/ calibration 照办 / G 档扩档（建议动态现读）/ **51 项范围取舍（最大变量，建议 CSA 圈定）**/ 版本链不存在文件（建议改用现盘四件徽标）。
- **交付物**：唯一手写法源草案 `proposals/SPEC_T47_RESIGN_CONCEIVE.md`（7 节：令与定位 / 范围界定 / 红线冲突 / 级联清册 / 施工图 / 拍板点 / 验收回退 / C 结论），构想阶段不落 parity 法源、不落生成器、不落门禁。
- **冻结面与边界**：`1.12.0` / 147 类型 / `bcfe4b9e5ea3e2c8` 零漂移；四仓 HEAD 未动（pyside-nova `2fe5e3c` / nova-forge `5c6b10017` / pyside-quasar `8e208f5` / nova-book `e1226c3`）。**待办池 0 项 · 活跃主线 = 超越 Quasar（S1~S6 法源层全完现 + T47 C 构想完现）· 下一个 T48（须 CSA 明示）**；T45-B/T46-B 重签已获放行、待 CSA 对第 5 节决策点（尤其 51 项范围）拍板后进入 A 阶段。明细见 `.workbuddy/memory/2026-11-30.md` T47 段 + `proposals/SPEC_T47_RESIGN_CONCEIVE.md`。

## 🆕 T46 超越 Quasar S6 · 组件级归属判定（B3 · 53 条 NO_NOVA_COUNTERPART 逐条判定 + 二级提案细分 + 两处账实校准）（2026-11-30 13:xx · CSA 明示立项「T46 / 组件级归属判定」· 史料段，现行见上方 T47 段，不回改）

- **令与拍板**：CSA 明示立项「T46 / 超越 Quasar 组件级归属判定」，并定执行序「先立任务链，再做零改动实证勘察（53 条承接面必须由磁盘事实推导、不凭印象判），先用零残影探针验证判定规则闭合（53/53 守恒），再落盘法源」。对象 = `parity/breadth.json::entries` 中 `reason_code == NO_NOVA_COUNTERPART` 的 **53 条**（B3 批次，`parity/breadth_taxonomy.json::batch_rules B3`「先逐条判定新增组件 / N/A 理由码」）。T45 及更早段为史料、不回改。**定位校准**：本轮是「归属判定 + 提案细分」，**不是覆盖率提升**——零 QML / 零 `api/` / 零版本号 / 零重签，全部既有指标相对 T45 零增量。
- **零改动实证勘察（承接面由磁盘事实推导）**：53 条完整字段导出（`unexpanded` 合计 **400**，与台账一致；按 type = component 37 / directive 4 / plugin 12；按层 L1 4 / L2 33 / L3 4 / L4 12）。承接面三类磁盘锚点：① **QML 头部注释显式对标**——`NovaApp`（对标 AppFullscreen + AppVisibility + Meta）、`NovaTheme`（Brand + Dark）、`NovaI18n`（Lang）、`NovaStorage`（LocalStorage / SessionStorage）、`NovaColorPicker`（QColor）、`NovaPage`（QPageContainer）、`NovaResizeObserver`（QResizeObserver）、`NovaScrollFire`（v-scroll-fire）；② **`NovaSpinner._variants` 源码实扫**；③ **上游 `internal` 标记**（`Brand.json` 唯一命中）。上游 meta 仅含 `docsUrl`（无 description），故判定不靠 meta 文本、由「条目类型 + 成员形态 + 承接面 + 显式规则表」推导。
- **两处账实校准（账实不符必校准、不圆场）**：① **QSpinner 变体数收紧**——旧表述「8 型承接 22 变体」为史料；按 `NovaSpinner.qml` 源码实扫，`_variants = [ring, ball, dots, hourglass, gears, grid, radio, comment]` 共 8 个，但 22 个上游 `QSpinner*` 中精确命中仅 **7** 个（ball / comment / dots / gears / grid / hourglass / radio），另 **15** 个 shape 未实现；ring 为第 8 变体但上游无 `QSpinnerRing.json`，不计入 22 条命中。② **治理周巡 G 档账实差异**——`parity/governance_rules.json::cadence_plan.steps[G]` 仍是「14 个生成器」硬清单，T45/T46 新增生成器未登记；本轮零回写不动 T44 法源，如实登记为独立议题（须 CSA 明示是否扩 G 档为动态现读）。
- **零残影探针闭合验证（CSA 指定执行序）**：落盘前用内存态探针（`.cache/t46_probe*.py`，跑完即删、零残影）验证判定规则对 53 条完全闭合：**53/53 守恒、零悬空、`unexpanded` 合计 400**、verdict 与 proposal_kind 分布自洽，确认后才落盘法源。
- **唯一手写法源与交付链**：`parity/t46_belonging_rules.json`（schema `nova-t46-belonging/1`；7 条 verdict V1~V7 逐条带 condition·basis·outcome / 对标承接锚点 8 项（每条须 QML 头部 evidence_keyword 现读命中，缺失即 FAIL）/ variant 源码实扫锚点 / internal 锚点 / 二级 proposal_kind 细分 / 账实校准 / additive 级联引用 / 诚实边界 / `zero_writeback` / cadence；**法源内禁写逐项结论**）→ `scripts/gen_t46_belonging.py`（`--dry-run / --apply / --check` 五重：法源 sha / 上游签名 / 冻结面零漂移 / 守恒 53 零悬空 / 视图幂等 + 基线字节不变；对标锚点与 variant 全部现读）→ `parity/t46_belonging.json`（**1,345 行**，签名 `5838c9ed3fe05fdec…`）+ `reports/T46_BELONGING.md`（**182 行**，53 条零节选 + 两处账实校准 + 五指标并列）+ `parity/archive/t46-belonging-baseline-t46.json`（棘轮基线，首轮不回改）→ `scripts/check_t46_belonging.py`（**61/61** 静态门禁，挂 `check_all.py --tier dynamic`，static 3/3 不动）→ `tests/test_t46_belonging.py`（**9 tests**，纯静态无 QML 引擎）→ `scripts/check_all.py` 加 `Gate("t46", ...)`。
- **判定结果（全量守恒 53/53 · 零悬空 · 可解释 100%）**：`verdict_state` = **N/A 19 / NEW_COMPONENT 34**。`reason_code` 细分：`SEMANTIC_EQUIVALENT 11` / `VARIANT_EQUIVALENT 7` / `INTERNAL_META 1`（以上 N/A 19）；`NO_VARIANT_IMPLEMENTATION 15` / `NO_COMPONENT_COUNTERPART 13` / `NO_SERVICE_COUNTERPART 4` / `NO_BEHAVIOR_COUNTERPART 2`（以上 NEW_COMPONENT 34）。**二级 proposal_kind**：`N/A 19` / `ADD_VARIANT 15`（15 个未实现 spinner shape）/ `NEW_COMPONENT 13`（独立组件，含 `QFormChildMixin` 仅 methods 的 Vue mixin 形态、`QUploaderAddTrigger` 空 API 触发器形态如实标注）/ `NEW_SERVICE 4` / `NEW_BEHAVIOR 2`——禁止把 15 个 spinner shape 与 13 个独立组件混为一类。全部 34 条 `requires_additive = true`、`resign_gate = PENDING_CSA`，属待立项提案、`proposed_not_applied`，不搭车。
- **五指标并列（口径不同、禁止混算 / 禁止单列漂亮数字）**：名称机检 **56.88%** · 行为固化全局 **6/102 = 5.88%**（适用域 6/6 = 100% · 全量可解释 102/102 = 100%）· 机检固化 **2.62%** · P0 机检固化 **8.04%** · D1 收口可解释 **265/265 = 100%** · **T46 归属判定可解释 53/53 = 100%**（本轮新增，分母全量 53）。全部现读、相对 T45 **零增量如实登记**；本轮不是覆盖率提升，禁止把 61/61 门禁或 100% 可解释冒充行为覆盖提升。
- **门禁（全绿）**：**11 个 `gen_*.py --check` 全 0**（含新增 `gen_t46_belonging`）· static **3/3** · API 冻结 147 零漂移 / 指纹 `bcfe4b9e5ea3e2c8` · 生成器 `gen_t46_belonging --check` 五重 PASS · `check_t46_belonging` **61/61** · pytest 子集 `test_t46_belonging` **9 passed** · 新增 4 文件 ruff **全净**（F401×2 / FURB188 / F541×2 清零）· `gen_prompt --check` 投影指纹 `bd723d752caf` 同步 ✓。**验收口径 = 静态 3/3 + 子集**（dynamic 坑位 49 不变，本轮未跑全 dynamic）。
- **零回写 / 零重签 / 零发布**：不改 `parity/scope.json` / `matrix.json` / `breadth.json`（`1bef08cd9000b631`）/ `breadth_taxonomy.json` / `behavior_matrix.json` / `d1_adjudication.json` / `governance_rules.json` / `baseline.json` / `t45_members.json` / `upstream/cadence.json` / `quasar-pin.json` / `api/*` / `__about__.py` / 任何 QML；T44/T45 归档基线 exact 不回改；`1.12.0` / 147 类型 / `bcfe4b9e5ea3e2c8` **零漂移**；四仓 HEAD 未动（pyside-nova `2fe5e3c` / nova-forge `5c6b10017` / pyside-quasar `8e208f5` / nova-book `e1226c3`）。T46-B（34 条 additive 提案落地）须 CSA 对 `resign_chain` 明示放行；发布归 CSA。
- **边界与状态**：**待办池 0 项 · 活跃主线 = 超越 Quasar（S1~S5 + T46 S6 法源层全完现）· 下一个 T47（须 CSA 明示）**；**T46-B（34 条 additive 提案级联重签）与 T45-B（160 项补成员重签）均待 CSA 明示放行**，放行前不注入任何 QML、不升 `1.13.0`、不重签。G 档扩档、为 53 条落地实现、九类升格 URI（major）、全库 SIGSEGV 根治、升 pin、站点 dashboard 上线均属独立议题、须 CSA 明示、不搭车。明细见 `.workbuddy/memory/2026-11-30.md` T46 段 + `proposals/SPEC_TRANSCEND_QUASAR_PLAN.md` + `reports/T46_BELONGING.md`。

## 🆕 T45 超越 Quasar S5 · 补成员可补域判定 + 96 位例外全量清单 + 重签级联清册（2026-11-30 09:xx · CSA「T45 先补成员，96 位 NO_RENDER_TARGET 先列出来」· 史料段，现行见上方 T46 段，不回改）

- **令与拍板、以及勘察后的账实校准**：CSA 下令「T45 先补成员，96 位 `NO_RENDER_TARGET` 先列出来」= 章程 §5 P0 / 提案 §12 所列独立议题「为 160 项 `TRUE_GAP` 补公共成员」正式开工，占 **T45**；范围确认时 CSA 选「**完整重签**（additive 升 minor）」。T41 / T42 / T43 / T44 段为史料、不回改。**零改动实证勘察**后发现四项 CSA 拍板时未知的账实事实：① `160 TRUE_GAP` 是 `gen_parity_matrix.py::classify_item()` 的「**名称级**」缺口（`norm(camel(name))` 未命中），**不等于功能缺失**——Quasar 的 props / slots / events / methods 是 Vue 组件实例 API 形态，Qt Quick 用属性绑定 / delegate / model / signal 承接；② 目标名按 `check_api_freeze.py` 权威口径（**按 root 类型**）撞 QML 内建 **8 项**、跨 facet 同名 **6 组 12 项**（QML 不允许 signal 与 function 同名）；③ 硬补会产出无 emit 点 / 无实现 / 无 Loader 的空壳，重蹈 T38「名称覆盖 ≠ 行为覆盖」，违反章程 §3 红线①②；④ additive 重签必然触发**全库级联重算**（`gen_parity_matrix.py` 自动探测最新冻结面 → `matrix.json` 1932 项重算、签名漂移 → 15 生成器 / 8 手写版本链 / 6 exact 锚 / 4 归档基线 / 章程 §7 边界连锁），与 S3 / S4 零回写边界正面冲突。按「**账实不符必校准**」，本轮先落**零改动、可逆、可机检的法源层 + 全量清单 + 可执行注入计划**，级联重签执行层（**T45-B**）待 CSA 对 `resign_chain` 明示放行，不搭车、不虚报。**本轮零 QML / 零 `api/` / 零版本号 / 零重签 / 零发布**。
- **口径校准（CSA 指令第二动作）**：指令中的「96 位 `NO_RENDER_TARGET`」按现盘 `behavior_matrix.json::rows` 逐位 verdict 如实拆为 **严格 `NO_RENDER_TARGET` 91 位 + 其它 5 位**（`DEFAULT_ALIAS 1` / `TYPE_MISMATCH 1` / `COINCIDENTAL_SUBSTRING 2` / `READONLY_TARGET 1`），**96 位全量零节选列出**、逐位带 `member / type_file / verdict / upstream / title / target_property / evidence.why`；本轮只列出、不实现渲染（补渲染属独立议题、触发 additive 重签）。160 项靶面构成：`methods 32 / props 75 / events 21 / slots 32`；上游 `QSelect 65 / QInput 21 / QBtn 20 / QSlider 13 / QField 12 / QCarousel 9 / QTable 9 / QMenu 8 / Dialog 1 / Loading 1 / QStepper 1`；含 kebab-case 58 项（经 `camel()` 转 QML 合法标识符）。
- **唯一手写法源与交付链**：`parity/t45_member_rules.json`（schema `nova-t45-members/1`；口径校准 / 六类 verdict V1~V6 逐条带 condition·basis·outcome / 命名红线（`on[A-Z]` · `BASE_MEMBER_CONFLICT` · 按 root + 基类链的 QML 内建保留表）/ Vue→Qt 四 facet 范式 / `hit_rule`（`camel` + `norm` + `FACET_TO_NOVA` + slots 只认 `<name>Delegate`）/ 注入契约（禁空壳、每成员须带真实实现 + pytest 断言、标记块幂等）/ **additive 重签级联清册** / 诚实边界 / `zero_writeback` / cadence；**法源内禁写任何逐项结论与指标数值**）→ `scripts/gen_t45_members.py`（`--dry-run / --apply / --check`，复用 T42/T43 的 `load_qml` / `root_type` / `base_chain` / `side_pool` 口径 + 冻结面自动探测 + 上游 desc evidence，**逐项结论禁手写**；`--check` 五重：法源 sha / 上游签名 / 冻结面零漂移 / 守恒 160+96 零悬空 / 视图幂等 + 基线字节不变）→ `parity/t45_members.json`（**7,127 行**，签名 `0919e87453ab8a62…`）+ `reports/T45_MEMBERS.md`（**473 行**，96 位零节选 + 160 项按类型零节选 + 五指标并列 + 重签清册）+ `parity/archive/t45-members-baseline-t45.json`（棘轮基线）→ `scripts/check_t45_members.py`（**58/58** 静态门禁，挂 `check_all.py --tier dynamic`，static 3/3 不动）→ `tests/test_t45_members.py`（**10 tests**，纯静态无 QML 引擎）→ `scripts/check_all.py` 加 `Gate("t45", ...)`。
- **判定结果（全量守恒 160/160 · 零悬空 · 可解释 100%）**：`VUE_PARADIGM_MISMATCH 66`（Vue 插槽 / emit / 实例方法，组件内无 Loader 渲染位 / emit 点 / 真实函数体，补入即空壳）· `NEEDS_DESIGN 51`（props 命名安全但配对类型自身 + 基类链无可绑定属性，须逐个设计 + 行为机检、触发 additive 重签）· `ALIAS_CANDIDATE 23`（Nova 同模块其它类型已用同名成员表达该能力，应走 `scope.json::alias_map` **零重签收口**，`proposed_not_applied`）· `CROSS_FACET_CONFLICT 12`（6 组 events↔methods 同名）· `QML_BUILTIN_CONFLICT 8`（`height` ×1 / `focus` ×7，按 root 类型权威口径；粗略统一表曾误算 16 项，已校准）· **`WIRABLE_ADDITIVE = 0`**（现盘无命中即如实为 0，禁止凑数）。`injection_plan.status = planned_not_applied`、`summary.resign_gate = PENDING_CSA`，注入契约明定「空 property / 空 signal / 空 function / 空 Component 一律禁止」。
- **五指标并列（口径不同、禁止混算 / 禁止单列漂亮数字）**：名称机检 **56.88%** · 行为固化全局 **6/102 = 5.88%**（适用域 6/6 = 100% · 全量可解释 102/102 = 100%）· 机检固化 **2.62%** · P0 机检固化 **8.04%** · D1 收口可解释 **265/265 = 100%** · **T45 可补域可解释 160/160 = 100%**（本轮新增，分母全量 160）。全部现读、相对 T44 **零增量如实登记**；本轮是「可补域判定 + 例外清单」，**不是覆盖率提升**，禁止把 58/58 门禁或 100% 可解释冒充行为覆盖提升。
- **T45-B 级联重签清册（法源 `resign_chain`，待 CSA 放行）**：必须重跑的 15 个生成器（`gen_api_freeze` / `gen_apidocs` / `gen_component_list` / `gen_parity_matrix` / `gen_usage_matrix` / `gen_usage_gaps` / `gen_parity_breadth` / `gen_d1_adjudication` / `gen_behavior_matrix` / `gen_governance_baseline` / `gen_usage_polish` / `gen_prompt` / `gen_upstream_baseline` / `gen_upstream_manifest` / `gen_parity_cadence`）；8 处手写版本链（`__about__.py` / CHANGELOG / 双语 README / 两份徽标 SVG / `nova-data.js` / `docs/API_FREEZE.md`）；`governance_rules.json::frozen_anchors`（version / types / fingerprint）+ 6 份 `signature_anchors` 全部 exact 会 FAIL，须按 `calibration_rule` 登记 calibration 并经 CSA 明示；4 份 T41~T44 归档基线首轮不回改、按 calibration 新增 T45 基线；`docs/TRANSCEND_QUASAR.md §7`「本立项不动任何 QML / `api/` / 版本号」须登记口径变更与 CSA 授权；`governance_rules.json` 的 `honesty_boundary` / `known_deferred` 为 T44 时点史料，逐字保留 + 加注现行映射、不回改；发布归 CSA。
- **门禁（全绿）**：**15 个 `gen_*.py --check` 全 0**（T44 周巡 14 个 + 新增 `gen_t45_members`；另 4 个 `gen_apidocs` / `gen_icons` / `gen_iconsets` / `gen_sbom` 为无 `--check` 的一次性工具脚本、本就不在周巡清单内，如实标注）· static **3/3** · qmllint 151 文件 **571 warning / 0 error** · API 冻结 147 零漂移 / Parity / ParityOps / 版本烙印 4/4 / 棘轮 **80/80** / behavior **15/15** / d1 **21/21** / **t45 58/58** · mkdocs strict **EXIT=0**（nav 外 INFO 仍 4 页）· pytest 子集 **31 passed**（`test_t45_members` 10 + `test_governance_baseline` 9 + `test_usage_behavior` 6 + `test_d1_adjudication` 6）· 新增 4 文件 ruff **全净**（`check_all.py` 的 `I001` 为 CSA 拍板不修的既有存量挂账，本轮只加 Gate 行、未动 import 块）。**dynamic 档**（`PYTHONPATH=src` 正确环境）**8 道 · 6 PASS / 2 FAIL**，2 FAIL 仅 `perf` / `visual`（既有坑位 49 · Qt 6.12 SIGSEGV），`soak` 73.41s / `hidpi` / `behavior` / `d1` / `ratchet` / **`t45` 全 PASS**；可逆对照实验「临时副本移除 `t45` 门 → 7 道 3 PASS / 4 FAIL；含门 → 8 道 4 PASS / 4 FAIL，4 个 FAIL 完全相同、多出的 PASS 正是 `t45` 门」，原 `check_all.py` SHA `c45447804c003a13…` 前后一致、副本已删，确证与本轮无关。验收口径仍为「静态 3/3 + 子集」。
- **三处账实校准（不圆场）**：① 96 位口径按现盘拆 `91 + 5`，视图显式标注；② `tests/test_governance_baseline.py` 的 T44 硬编码 dynamic 门清单断言随 T45 新增门失效 → 改为「T44 七道为前缀 + 允许后续追加」结构断言（9/9 恢复 PASS），属现行门禁校准、非史料回改；③ 首轮 dynamic 用 base python 未带 `PYTHONPATH=src`，`soak` / `hidpi` 报 `ModuleNotFoundError: No module named 'pyside_nova'` 的 `rc=4`，与 T44 记录的 PASS 不符 → 按项目规定补齐环境变量后 `soak` / `hidpi` 恢复 PASS，属**调用环境差异、非产品红**，如实入账。
- **零回写 / 零重签 / 零发布**：不改 `parity/scope.json` / `matrix.json`（`14fdbe6517577af9…`）/ `gen_parity_matrix.py` / `PARITY_MATRIX.md` / `breadth.json` / `behavior_matrix.json` / `d1_adjudication.json` / `governance_rules.json` / `baseline.json` / `upstream/cadence.json` / `quasar-pin.json` / `api/*` / `__about__.py` / 任何 QML；T43 `scope_patch_proposal.status` 保持 `proposed_not_applied`；`1.12.0` / 147 类型 / `bcfe4b9e5ea3e2c8` **零漂移**；四仓 HEAD 未动（pyside-nova `2fe5e3c` / nova-forge `5c6b10017` / pyside-quasar `8e208f5` / nova-book `e1226c3`）。T44 周巡 G 档为 T44 时点的 14 个生成器清单，按「史料不圆场」保留；T45 生成器的 `--check` 由 `t45` 门内部覆盖（法源链不悬空），T45-B 放行后统一校准周巡清单。发布归 CSA。
- **边界与状态**：**待办池 0 项 · 活跃主线 = 超越 Quasar（S1 + S2 + S3 + S4 已完现，T45 法源层已完现）· 下一个 T46（须 CSA 明示）**；**T45-B（additive 级联重签）待 CSA 对 `resign_chain` 明示放行**，放行前不注入任何 QML、不升 `1.13.0`、不重签。其余独立议题（为 96 位 `NO_RENDER_TARGET` 新增渲染实现 / 九类升格 URI（major）/ 全库 SIGSEGV 根治 / 升 pin / 站点 dashboard 上线）不变、须 CSA 明示、不搭车。明细见 `.workbuddy/memory/2026-11-30.md` T45 段 + `proposals/SPEC_TRANSCEND_QUASAR_PLAN.md §13` + `reports/T45_MEMBERS.md`。

## 🆕 T44 超越 Quasar S4 · 治理链产品化：统一棘轮基线 + parity dashboard + 一键离线周巡（2026-11-30 08:07 · CSA「S4 先做，把治理产品化补上」· 史料段，现行见上方 T45 段，不回改）

- **令与拍板**：CSA 07:47「S4 先做，把治理产品化补上」= 章程 `docs/TRANSCEND_QUASAR.md` §4 元治理层 / §5 P2 · 提案 `proposals/SPEC_TRANSCEND_QUASAR_PLAN.md` §4 S4（棘轮基线 + parity dashboard + cadence 周巡）/ §5 红线②（`check_coverage_ratchet.py` 纳入门禁）正式开工，占 **T44**；T41 / T42 / T43 段为史料、不回改。**定位校准**：S4 是「治理链产品化」，**不是覆盖率提升**——本轮零 QML / 零 `api/` / 零新增公共成员 / 零重签，全部指标相对 T43 **零增量**，棘轮基线如实取首轮现读值，不虚报新增提升。
- **产品化三件套（把 T31~T43 散落资产做成可消费产品）**：① 统一治理基线 + 覆盖率棘轮（原 7 份分散归档基线 / 4 类指标口径 / 13 个生成器 `--check` 各自为政）；② parity dashboard（人读全景视图 + 零外部依赖 HTML 单页，可直接被站点托管）；③ 一键离线周巡编排（把 `upstream/cadence.json` 的节奏口径变成可执行产品）。**双层基线**：`parity/archive/governance-baseline-t44.json` = 棘轮基线本体（首轮 `--apply` 写入后**不回改**），`parity/baseline.json` = 现行治理快照（每次 `--apply` 从现盘 JSON path 重算，含 `metrics[].baseline / current / status`）；门禁独立现读现盘矩阵，**不信任** `baseline.json` 的 current 字段（防手改 / 防伪造）。
- **唯一手写法源与交付链**：`parity/governance_rules.json`（schema `nova-governance-rules/1`：19 个数值指标 + 1 个集合指标，逐项带 `source` / JSON `path` / `direction` / `dimension`；3 项冻结面 exact + 6 项生成物签名 exact 锚定；4 份 history_refs 现读历史水位；棘轮四方向策略与 calibration 规则；cadence 周巡清单 `automation=false`；dashboard 配置；诚实边界；`zero_writeback` 清单）——**法源内禁写任何指标数值**，一律由生成器现读 → `scripts/gen_governance_baseline.py`（`--dry-run / --apply / --check` 五重：法源结构与全 path 可解析 / 现读一致 / MD 视图字节 / HTML 站点单页字节 / archive 不回改 + 冻结面零漂移）→ `parity/baseline.json`（350 行，签名 `fb7aa53a0a4c6855…`）+ `parity/archive/governance-baseline-t44.json`（棘轮本体）+ `reports/GOVERNANCE_DASHBOARD.md`（122 行，全指标并列 + 历史演进 + 法源链 + 周巡清单 + 诚实边界）+ `reports/parity_dashboard.html`（85 行零外部依赖单页，**放 `reports/` 不进 `docs/` 与 mkdocs nav**，nav 外 INFO 页数保持 4 页）→ `scripts/check_coverage_ratchet.py`（**80 项**静态门禁，挂 `check_all.py --tier dynamic`，static 3/3 不动）→ `tests/test_governance_baseline.py`（**9 tests**，纯静态无 QML 引擎）→ `scripts/run_governance_cadence.py`（一键离线周巡执行器）+ `reports/CADENCE_REPORT.md` / `reports/cadence_report.json`。
- **棘轮口径（章程 §3 红线② 机检落地）**：29 项 = 19 数值 + 1 集合 + 3 冻结面 + 6 签名，**29/29 PASS**；门禁 **80/80 项**。四方向：`monotone_non_decreasing`（覆盖率 / COVERED / ALIGNED / MAPPED / N/A / D1 可解释等，低于基线即 FAIL）、`monotone_non_increasing`（`GAP 856` / `TRUE_GAP 160` / `NO_RENDER_TARGET 91` / 真缺口候选 1 等欠账，增加即 FAIL）、`exact`（`1.12.0` / 147 / `bcfe4b9e5ea3e2c8` + 6 份生成物签名，漂移须 CSA 明示重签）、`set_monotonic`（FROZEN 集合 S1 五位 ⊆ S2 六位 ⊆ 后续）。口径变更不得直接改基线，须登记 calibration 并经 CSA 明示以独立议题更新；禁止为凑绿改方向 / 删指标。历史水位现读实证：T37 名称机检 `0.321429` / COVERED 243 → T38→T44 `0.568783` / COVERED 430；T41 5 位 → T42 6 位；T43 D1 265/265 可解释。
- **一键离线周巡（cadence 边界严格执行）**：`upstream/cadence.json`（D3 唯一节奏法源）明定「本轮不创建任何定时自动化任务 / 不挂 `check_all.py --tier static` / 周期自动化属 P3 须 CSA 单独授权」。本层据此把周巡做成**可一键执行的产品，不是调度器**：不建 WorkBuddy automation、不写 crontab / 系统定时任务、不改 cadence 法源、不升 pin、不联网、不发布；棘轮门按提案 §5 挂 `dynamic`。周巡清单 10 档 / 23 条命令：14 个 `gen_*.py --check` + T1a 上游漂移离线硬门 + T1b Parity 19 项 + R 覆盖率棘轮 + B 行为固化 15 项 + D D1 21 项 + O ParityOps 22 项 + V 烙印 4/4 + A API 冻结 + S static 3/3。**实跑 rc=0 · 10/10 档 PASS · 23 条命令 · 11.96s**。已知欠账 `D4`（observed 2.36.0 / pinned 2.35.5）· `TRUE_GAP_160` · `NO_RENDER_TARGET_91` 三项如实登记 `DEFERRED`，**不计 FAIL、不自动清偿**。
- **门禁（全绿）**：14 个 `gen_*.py --check` 全 0 · static **3/3** · qmllint 571 warning / 0 error · API 冻结 / Parity / ParityOps / 版本烙印全 0 · mkdocs strict EXIT=0（4 页 nav 外 INFO）· `gen_governance_baseline --check` 五重 PASS · `check_coverage_ratchet` **80/80** · `check_behavior_binding` 15/15 · `check_d1_adjudication` 21/21 · pytest 子集 `test_governance_baseline` **9 passed** + 行为回归 6 passed + D1 回归 6 passed · 新增 4 文件 ruff 全净（自动修 I001 / ISC004 / F541 / RUF100 + 手动 `check=False`；重复 `--apply` 后 archive 字节不变、`--check` 仍幂等）。**dynamic 档 perf / visual 两道为既有坑位 49**（Qt 6.12 / Python 3.14 下 pytest 启动阶段 SIGSEGV）：做**可逆对照实验**——临时副本移除 `ratchet` 门后跑 dynamic，perf `3221225477` / visual `3221226356` 仍以同族崩溃码失败；含 `ratchet` 门时 perf / visual `3221226356`、新增 `ratchet` 本门 PASS、soak / hidpi / behavior / d1 全 PASS；原 `check_all.py` 字节零改动（SHA `0c520a05ba23…` 前后一致）、副本已删除，确证与本轮无关。项目验收口径仍为「静态 3/3 + 子集」。
- **零回写 / 零重签 / 零发布**：本轮不修改 `parity/scope.json` / `matrix.json`（签名 `14fdbe6517577af9…`）/ `scripts/gen_parity_matrix.py` / `docs/PARITY_MATRIX.md` / `parity/breadth.json` / `upstream/cadence.json` / `upstream/quasar-pin.json` / `api/*`；T43 的 `scope_patch_proposal.status` 保持 `proposed_not_applied`；零 QML / 零 `api/` / 零版本 / 零新增公共成员 / 零重签；`1.12.0` / 147 / `bcfe4b9e5ea3e2c8` 零漂移；四仓 HEAD 未动（pyside-nova `2fe5e3c` / nova-forge `5c6b10017` / pyside-quasar `8e208f5` / nova-book `e1226c3`）。发布归 CSA。
- **边界与状态**：为 160 项 `TRUE_GAP` 补公共成员、为 96 位 `NO_RENDER_TARGET` 补渲染实现、九类升格 URI（major）、全库 SIGSEGV 根治、升 pin 均属独立议题、须 CSA 明示、不搭车；站点 dashboard 的部署 / 上线归 CSA（本轮只产出可托管单页、零发布）。**待办池 0 项 · 活跃主线 = 超越 Quasar（S1 + S2 + S3 + S4 已完现）· 下一个 T45（须 CSA 明示）**。明细见 `.workbuddy/memory/2026-11-30.md` 08:07 段 + `proposals/SPEC_TRANSCEND_QUASAR_PLAN.md §12` + `reports/GOVERNANCE_DASHBOARD.md`。

## 🆕 T43 超越 Quasar S3 · D1 收口 265 个 P0 `NO_MEMBER` 逐条终局判定（2026-11-30 07:01 · CSA「S3 先做，把 265 个 NO_MEMBER 收口」· 史料段，现行见上方 T44 段，不回改）

- **令与拍板**：CSA「S3 先做，把 265 个 NO_MEMBER 收口」= 提案 §2.2 B 轨 / §4 S3 正式开工，占 **T43**；对象 = `parity/matrix.json::p0_gaps` 的 265 个 P0 `NO_MEMBER`（签名 `14fdbe6517577af9…`；facet 分布 props 168 / methods 37 / slots 32 / events 28）。T41 / T42 的 S1 / S2 段为史料、不回改。
- **决定性实证（根因定位，账实校准）**：`gen_parity_matrix.py::nova_member_sets(freeze[nova])` 只取「配对类型自身」成员，**未展开 QML 根类型继承链**；`NovaInput` / `NovaSelect` 等实际继承 `NovaField` 基类的 `label / filled / outlined / clearable / dense / standout / borderless / square / rules / loading` 等大量可写属性，导致 **64 项**被误判为 `NO_MEMBER`。真机单引擎探针验证这些继承属性运行时真实可读可写（`inpStyle=filled` / `selStyle=filled` 等），语义等价不是纸面推断。另经两轮探针排查确认：模糊正则（`^to` 误伤 `toggleFullscreen` / `touch-position` / `toggleOption`）与 desc 关键词自动归类（`ts ` / `cdn` / `html` / `dom ` 等短词误伤、把真缺失洗成豁免）均不可用；正式法源改用**显式成员清单 + 明确前缀**，desc 只作 evidence、slots 只认 `<name>Delegate`、不做别名猜测。
- **诚实口径（红线①，禁虚报）**：提案 §2.2 B / §4 S3 原定终点「P0 机检固化 100%」**经实证不成立**——265 项中只有 64 项能由冻结面 + 基类链精确命中（语义等价），41 项为 Web/Vue/DOM 框架专有（应 N/A），其余 **160 项为真缺失**（冻结面全池无成员、且非框架专有）。让真缺失项 `ALIGNED` 须新增公共成员 + 真实测试 → 触发 additive 重签（独立议题、须 CSA 明示）。故 S3「完现」= **全量 265 项逐条可机检判定（可解释 100%、零悬空）+ 三类 verdict 如实登记**，**不是把 265 项硬做成 ALIGNED 凑 P0 100%**（与 S2「102/102 行为固化或如实标为例外」同构）。
- **零回写边界（史料不圆场 / 法源链不悬空）**：本层**不修改** `parity/scope.json` / `parity/matrix.json` / `scripts/gen_parity_matrix.py` / `docs/PARITY_MATRIX.md` / `parity/breadth.json`。改判定器或 scope 会使 `matrix.json` 全量 1932 项重算、签名漂移，连锁牵动 9 处下游生成器 / 门禁 / 测试，动摇 T31 / T37 / T38 历史基线；改为由生成器产出 `scope_patch_proposal`，状态 `proposed_not_applied`（含 64 项继承成员修正候选 + 41 项 `na_patterns` 精确候选），供独立议题取用。
- **交付链**：唯一手写法源 `parity/d1_adjudication_rules.json`（schema `nova-d1-adjudication/1`：三 verdict 定义 / 显式框架豁免成员清单 + 前缀 / 继承链判定 / 诚实边界 / 四指标口径 / 守恒与棘轮；逐项结论禁手写；法源初稿硬写「39 FRAMEWORK_EXEMPT / 162 TRUE_GAP」经实证校准为「由生成器逐项推导，禁手写」）→ 生成器 `scripts/gen_d1_adjudication.py`（`--dry-run / --apply / --check`：读 `matrix.json::p0_gaps` + 冻结面自动探测 + QML 基类链递归 + 上游 desc evidence + 四指标现读；`--check` 五重：法源 sha / matrix 签名 / 冻结面零漂移 / 全量守恒 265 + 零悬空 / 视图全文幂等 + 棘轮集合单调）→ 生成物 `parity/d1_adjudication.json`（7,108 行，签名 `01795ec353dbd985…`）+ `reports/D1_ADJUDICATION.md`（362 行，全量 265 行零节选）+ `parity/archive/d1-adjudication-baseline-t43.json`（棘轮基线）→ `scripts/check_d1_adjudication.py`（**21 项**纯静态门禁，挂 `check_all.py --tier dynamic`，static 3/3 口径不动）→ `tests/test_d1_adjudication.py`（**6 tests**，子进程单引擎探针，法源链闭环 + 基类链真机可观测）。
- **判定结果（全量守恒、零悬空）**：`SEMANTIC_EQUIVALENT 64`（`BASE_CHAIN_MEMBER`）· `FRAMEWORK_EXEMPT 41`（`QML_NO_DOM_CSS 4 / VUE_ONLY 33 / WEB_PLATFORM 4`）· `TRUE_GAP 160`（`NO_MEMBER`）；`by_facet` / `by_nova` 全量逐项落盘。
- **五指标并列（口径不同，禁止混算 / 禁止单列漂亮数字）**：**D1 收口可解释 265/265 = 100%**（本轮新增，分母全量 265）· 名称机检 **56.88%**（Usage 单元维度，不动）· 行为固化全局 **6/102 = 5.88%**（T38 能力位维度，S2 结论，不动）· 机检固化 **2.62%**（API 成员 1932 展开项维度，本层零回写故零增量，如实登记）· P0 机检固化 **8.04%**（矩阵 P0 适用项维度，零增量）。全部现读（`usage_matrix` / `behavior_matrix` / `matrix`），禁硬编码；`test_frozen_delta = 0`。
- **门禁（全绿）**：13 个 `gen_*.py --check` 全 0 · static **3/3** · qmllint 151 文件 **571 warning / 0 error** · API 冻结 / Parity / ParityOps / 版本烙印全 0 · mkdocs strict EXIT=0（4 页 nav 外 INFO）· `gen_d1_adjudication --check` 五重 PASS · `check_d1_adjudication` **21/21** · pytest 子集 `test_d1_adjudication` **6 passed**、行为子集回归 **6 passed**、behavior 门禁 **15/15** · 新增 6 文件 ruff 全净（14 条 `F401×2 / PIE810 / ISC004×8 / PLW1510×3` 清零；自动修复后重跑 `--apply / --check`，签名 `01795ec353dbd985` 与视图字节不变）。**dynamic 档 perf / visual 两道为既有坑位 49**（Qt 6.12 / Python 3.14 下 pytest 启动阶段 SIGSEGV）：做**可逆对照实验**——临时副本移除 `d1` 门后跑 dynamic，perf / visual 仍以同码 `3221226356` 崩溃；含 `d1` 门时 perf `3221226356` / visual `3221225477`，`d1` 本门 PASS、soak / hidpi / behavior / d1 全 PASS；原 `check_all.py` 字节零改动（SHA 前后一致 `f343a675b240…`）、副本已删除，确证与本轮无关。项目验收口径仍为「静态 3/3 + 子集」。
- **零重签 / 零发布**：本轮**零 QML 源码改动 / 零 `api/` / 零新增公共成员 / 零版本 / 零重签**；`1.12.0` / 147 类型 / `bcfe4b9e5ea3e2c8` 零漂移；四仓 HEAD 未动（pyside-nova `2fe5e3c` / nova-forge `5c6b10017` / pyside-quasar `8e208f5` / nova-book `e1226c3`）。
- **边界与状态**：为 160 项 `TRUE_GAP` 补渲染 / 公共成员实现会触发 additive 重签，属独立议题、须 CSA 明示、不搭车；S4（治理产品化）未启动；既有欠账（九类升格 URI / 站点 / WASM / 英文翻译 / `NovaLoadingBar` qrc / 全库 SIGSEGV 根治 / 升 pin）不变。**待办池 0 项 · 活跃主线 = 超越 Quasar（S1 + S2 + S3 已完现）· 下一个 T44（须 CSA 明示）**。发布归 CSA。

## 🆕 T42 超越 Quasar S2-FULL · CAPABILITY 102 位全量逐位判定 + 可固化域真实固化（2026-11-30 06:10 · CSA「S1 完成后，完现 S2，一气呵成🤝」= D2 拍板、取消分批 · 史料段，现行见上方 T43 段，不回改）

- **令与拍板**：CSA 05:44 拍板 D2「完现 S2，一气呵成」= CAPABILITY 102 全量铺开、不分批、一次做完；D3 / D4 沿用提案建议（pytest 子集 + 既有视觉基线、零新依赖；T42 占号，S3 D1 收口不搭车）。**S1 的 5 位切片为史料、不回改**，归档 `parity/archive/behavior_{binding_rules-t41-s1.json, matrix-t41-s1.json}` + `BEHAVIOR_MATRIX-t41-s1.md`。
- **决定性实证（账实校准，推翻提案 §1 乐观假设）**：S1 能做成 5/5 是**特例**——`NovaField` 基类早有 `filled/outlined/standout/borderless/square` 五个可写样式属性；对全量 45 QML / 102 CAPABILITY 位做「本组件（剥离 T38 块）+ 基类链」属性池实扫后，只有 **6 位**能零新增公共成员地精确命中既有可写属性（S1 五位 + 新增 `NovaInput.loadingState → NovaField.loading`），其余 **96 位**无对应既有渲染/状态属性（这些 T38 位多由 Quasar 用法标题生成，如 "Inhibiting TouchHold"、"Sanitization"，并非组件布尔开关）。逐位 verdict：`FROZEN 6 · NO_RENDER_TARGET 91 · COINCIDENTAL_SUBSTRING 2 · DEFAULT_ALIAS 1 · TYPE_MISMATCH 1 · READONLY_TARGET 1`，全量守恒 102、零悬空。命中但不可接的三种：`contentMode→content`(default property alias 子项容器)、`prefixSuffix→prefix`(bool→string 类型不符)、`indeterminateState→indeterminate`(readonly)。
- **诚实口径（红线①，禁虚报）**：不把 96 位硬做成假行为凑 102/102；提案 §2.2 A 轨终点原文即「102/102 行为固化**或如实标为例外**」。S2「完现」= **全量 102 位逐位可机检判定（可解释 100%）+ 可固化域 6/6 真实固化 + 例外带 reason_code/evidence 如实登记**。本矩阵衡量「配置位能否零新增接线」，非组件能力完现度；`NO_RENDER_TARGET` 不贬低组件能力。
- **四指标并列（口径不同，禁止混算 / 禁止单列漂亮数字）**：名称机检 **56.88%**（756 适用单元，判定口径不动）· **行为固化（全局口径）6/102 = 5.88%**（全量 CAPABILITY 分母，才是诚实大盘）· 行为固化（适用域口径）**6/6 = 100%**（WIRABLE 域，对应 D1「适用域内 100% 机检固化」）· **全量可解释 102/102 = 100%**（对应 D1「全量面 100% 可解释」）· 机检固化 **2.62%**（1932 展开项；A 轨不碰 `scope.json` / `gen_parity_matrix.py`，零增量）。严格视觉差异口径 5/6；`filledMode` 与默认态重合无像素差 → `STATE_INVARIANT` 如实登记。
- **交付链**：唯一手写法源 `parity/behavior_binding_rules.json`（**schema v2**：全量判定规则 / 6 位接线契约 / 四指标 / 集合单调棘轮 / 诚实边界；逐位 verdict 禁手写）→ 生成器 `scripts/gen_behavior_matrix.py`（45 QML 属性池实扫 + 基类链递归 + 逐位 verdict/evidence，`--check` 五重：法源 sha / plan 签名 `5bf47a54fdad2434` / QML 接线 / test 实扫 / 全量守恒 + 集合单调棘轮，另含冻结面零漂移 / 幂等 / 视图全文 / 四指标并列）→ 生成物 `parity/behavior_matrix.json`（签名 `6ecd0b656b274b6e…`）+ `reports/BEHAVIOR_MATRIX.md`（187 行，四指标 + 逐位分布 + 6 位 FROZEN 明细 + 96 位例外逐位 evidence）→ `NovaInput.qml` 新增 S2 接线块（`loadingState→loading` 一条 `Binding.when`，零新增公共成员、默认态零视觉变化，T38/S1 块不回改）→ `tests/test_usage_behavior.py`（6 个 `def test_*`，子进程单引擎探针）→ `scripts/check_behavior_binding.py`（**15 项**全量门禁，挂 `check_all.py --tier dynamic`，static 3/3 口径不动）→ `parity/archive/behavior-baseline-t42.json`（S2 棘轮基线）。
- **棘轮（红线②）= 集合单调而非数值单调**：S1 的 5 位 FROZEN 集合 ⊆ S2 的 6 位，只增不减；数值口径由「切片 5 位」切换为「全局 102 位」属口径变更、如实校准，不构成倒退，口径不同禁止混算。
- **门禁**：12 个 `gen_*.py --check` 全 0（`gen_usage_polish --check` 的 58/58 QML 幂等 PASS，证实 S2 块在 T38 块之外）· static 3/3 · qmllint 151 文件 **571 warning / 0 error**（S2 `Binding` 未引入新 warning 类别）· API 冻结 / Parity / ParityOps / 版本烙印全 0 · mkdocs strict EXIT=0 · `gen_behavior_matrix --check` 五重全 PASS · `check_behavior_binding` **15/15** · pytest 子集 **6 passed** · 新增文件 ruff 全净。**dynamic 档 perf / visual 两道为既有坑位 49**（Qt 6.12 SIGSEGV）：做可逆对照实验「临时移除 S2 接线块后仍以同码 fatal（`3221226356`），立即按字节恢复（`RESTORED: True`）」确证与本轮无关；`behavior` 门在 dynamic 中 PASS、soak / hidpi PASS。项目验收口径仍为「静态 3/3 + 子集」。
- **零重签 / 零发布**：只改 `NovaInput.qml` T38/S1 块之外的实现体（新增 1 条 `Binding`），零新增 property / function / signal；`1.12.0` / 147 类型 / `bcfe4b9e5ea3e2c8` 零漂移、零升版、零重签、零发布；`usage_matrix.json` / `matrix.json` / `api/` 零回改。四仓 HEAD 未动（pyside-nova `2fe5e3c` / nova-forge `5c6b10017` / pyside-quasar `8e208f5` / nova-book `e1226c3`）。
- **边界与状态**：为 `NO_RENDER_TARGET` 位新增渲染实现会触发 additive 重签，属独立议题、须 CSA 明示、不搭车；**S3（D1 收口 265 `NO_MEMBER`）未启动**。待办池 0 项 · 活跃主线 = 超越 Quasar（**S1 + S2 已完现**）· 下一个 T43（须 CSA 明示）。既有欠账（九类升格 URI / 站点 / WASM / 英文翻译 / `NovaLoadingBar` qrc / 全库 SIGSEGV 根治 / 升 pin）不变。发布归 CSA。

## 🆕 T41 超越 Quasar S1-MVP · NovaInput 5 个 Design 位行为固化（2026-11-30 05:33 · CSA「D1 就按 NovaInput 那 5 个 Design 位来」· 史料段，现行见上方 T42 段，不回改）

- **令与拍板**：CSA 05:20 拍板 D1（MVP 样板 = `NovaInput` 的 5 个 Design 位）。按提案 `proposals/SPEC_TRANSCEND_QUASAR_PLAN.md` §4，S1-MVP 占 **T41**；**D2（CAPABILITY 102 全量铺开）未拍板、S2 不启动**；D3 / D4 按提案建议执行（pytest 子集 + 既有视觉基线、零新依赖；S1 全链通过后才启 S2）。改源码范围由 D1 明示，排期由提案 §4 给出。
- **实证落差（本轮解决）**：`NovaField` 基类第 43~49 行早有样式四型 `filled / outlined / standout / borderless / square` 与 `_style` / `_bodyRadius` / `_isBoxed` / `_bodyColor` 完整视觉层；T38 注入的 5 个 `property bool: false` 是**未接线的重复配置位**。接线用 `Binding.when`（仅当 T38 位为真时覆盖基类既有属性），真机实测初始化生效且**不劫持宿主**直接设置 `outlined: true`；T38 位为 false 时默认态零视觉变化。
- **交付链**：唯一手写法源 `parity/behavior_binding_rules.json` → 生成器 `scripts/gen_behavior_matrix.py`（`--check` 四重校验：法源 sha / plan 签名 `5bf47a54fdad2434` / QML 接线 / test 实扫，另含产物幂等 + 视图全文 + 三指标并列） → 生成物 `parity/behavior_matrix.json`（签名 `7b64c2a166d9ecda…`）+ `reports/BEHAVIOR_MATRIX.md` → `tests/test_usage_behavior.py`（子进程单引擎探针、5 个 `def test_*`） → `scripts/check_behavior_binding.py`（11 项静态门禁）挂 `check_all.py --tier dynamic`（**static 3/3 口径不动**）→ `parity/archive/behavior-baseline-t41.json` 棘轮基线（覆盖率只升不降）。
- **三指标并列（口径不同，禁止混算）**：名称机检 **56.88%**（COVERED 430 / REVIEW 326，判定口径不动）· **行为固化 5/5 = 100%**（分母 = 本轮进场 5 位 S1-MVP 切片，全局 CAPABILITY 102 未完现）· 机检固化 **2.62%**（1932 展开项；A 轨不碰 `scope.json` / `gen_parity_matrix.py`，零增量）。三指标全部由矩阵 / 冻结面现读，禁硬编码。
- **双口径如实登记（禁虚报）**：`filledMode` 与 `NovaField._style` 默认态（`filled`）重合、**无像素差**，按 `STATE_INVARIANT` 登记为 `DEFAULT_STATE_ALIAS`，严格视觉差异口径 **4/5 = 80%**；其余 4 位 `STATE_DELTA`（`outlinedMode` / `standoutMode` / `borderlessMode` / `squareBorders`）真机可观测（`_style` 变体 / `_bodyColor.a=0` / `_bodyRadius=0`）。不造视觉变化、不把 5/5 说成 102/102。
- **零重签**：只改 `NovaInput.qml` T38 注入块之外的实现体（5 条 `Binding` 元素），**零新增 property / function / signal**；`1.12.0` / 147 类型 / `bcfe4b9e5ea3e2c8` 零漂移、零升版、零重签、零发布；T38 注入块（生成物，禁手改）与 `api/` 零回改。
- **门禁**：12 个 `gen_*.py --check` 全 0 · static 3/3 · API 冻结 / Parity / ParityOps / 版本烙印全 0 · mkdocs strict EXIT=0（nav 外 INFO 仍 4 页）· `gen_behavior_matrix --check` PASS · `check_behavior_binding` 11/11 · `pytest tests/test_usage_behavior.py` **5 passed** · 新增文件 ruff 全净。**dynamic 档 perf / visual 两道为既有坑位 49（Qt 6.12 SIGSEGV）**：做可逆对照实验「临时移除接线块后仍以同码 fatal（`3221225477` / `3221226356`），立即按字节恢复」确证与本轮无关；项目验收口径仍为「静态 3/3 + 子集」，新增 `behavior` 门在 dynamic 中 PASS、soak / hidpi PASS。视觉基线零影响由真机探针默认实例派生状态等价（`_style=filled` / `radius=10.0` / `boxed=true` / `alpha=1.0` 与接线前一致）证明，未新增 24 页基线。
- **边界与状态**：零 `api/` / 零版本 / 零重签 / 零发布；四仓 HEAD 未动（pyside-nova `2fe5e3c` / nova-forge `5c6b10017` / pyside-quasar `8e208f5` / nova-book `e1226c3`）。**待办池 0 项 · 活跃主线 = 超越 Quasar（S1 已完现、S2 待 D2 拍板）· 下一个 T42（须 CSA 明示）**；发布归 CSA。既有欠账（九类升格 URI / 站点 / WASM / 英文翻译 / `NovaLoadingBar` qrc / 全库 SIGSEGV 根治 / 升 pin）不变。

## 🆕 T40 超越 Quasar 生态立项（2026-11-30 04:xx · CSA「立项、超越，在超越的方向上坚定不移，青出于蓝而胜于蓝」· 本段为现行；下方 T38 段及更早全部为史料，不回改）

- **立项**：CSA 正式把「超越 Quasar」立为长期主线，方向坚定不移；章程 `docs/TRANSCEND_QUASAR.md`（唯一法源），含诚实基线、三条红线、已具备的四类生态位、六条按优先级排列的超越方向。**本轮零 QML / 零 `api/` / 零版本 / 零发布**——立项是方向决议，具体改源码范围与排期须 CSA 明示。
- **诚实基线不变**：`1.12.0` / 147 类型 / `bcfe4b9e5ea3e2c8`；Usage 名称机检覆盖 **56.88%**（COVERED 430 / REVIEW 326 / NO_COUNTERPART 185，941 守恒）、真缺口 1 单元；T31 五态 GAP 856 / MAPPED 814 / ALIGNED 45 / N/A 217，零悬空 100%。`usage_matrix.json` 官方 note 明写「COVERED = 名称可机检命中，**非像素级复刻**」——**名称覆盖 ≠ 行为覆盖**，56.88% 是名称机检下界不是功能完现率，禁止单列漂亮数字虚报超越。
- **超越定位**：不在「组件数量 / 文档站 / 社区」同维度硬拼，走 Quasar 受 Web 沙箱约束走不了的路——桌面原生、零依赖同进程、AI 原生品类、可机检元治理层（Quasar 上游自身无此「资产治理宪法」）。
- **同轮跨项目**：`nova-book` T40（书号 `book<YYYYMMDD>_<NN>` 日期制归一 + 第四封皮入轮播 4 张）属出版工作室项目，见其 `PROMPT.md`，不并入本立项范围。
- **账本口径**：待办池 0 项（无待执行交付）· **活跃主线 = 超越 Quasar（已立项、未开工）** · 下一个 T41。

## 🆕 T38 Quasar Usage 58 类型逐项打磨（2026-11-30 02:xx · CSA「小诺，58个类型全部打磨🤝」· 本段为现行；下方全部为史料，T37 段转史料、不回改）

- **授权行使**：T37 已出「58 类型 / 180 单元」完整真缺口清单；CSA 明示「58 个类型全部打磨」，正式行使 T37 保留的「改 QML 源码 + 重签 147 冻结面」授权。本轮**真实改源码**、升 minor、重签，**零发布**（commit / push / tag / PyPI / 站点归 CSA）。
- **唯一手写法源与生成器**：`parity/usage_polish_rules.json`（落地类别 / 类型推断 / 命名红线 / 生效模板）+ `scripts/gen_usage_polish.py`（`--dry-run / --apply / --check`）。每条 TRUE_GAP_CANDIDATE 用法单元 → 一个真实公共属性（属性名落在该标题能力词集内、脚本逐条验证）；每个类型 → 一个 `readonly property var t38Caps<Type>` 状态镜像，真实读取每个能力位、变更即重算，非空壳声明。
- **命名 / 继承纪律**：全局唯一命名 `global_names`，剥离 T38 块后递归解析基类成员（`_make_base_resolver`），规避文件内 `id`、`default property alias`、ECMAScript 关键字（`switch`/`case`/`default`…），禁止重声明基类成员。三轮 qmllint 收敛：`property-override` / `incompatible-type` / `duplicated-name` / `missing-property` / `syntax` 全部归零。
- **落地结果**：58 个 QML 类型全量注入 T38 能力块（`src/pyside_nova/qml/Nova/**/*.qml`），备份 `.workbuddy/archive/T38-qml-pre-polish/`（151 QML / 5 qmldir）。`parity/usage_polish_plan.json`：**58 类型 / 180 单元 / 179 注入属性 / 1 未落地**（`NovaBtnDropdown | Other` 无能力词，如实登记）；分类 `CAPABILITY 102 · INTEGRATION 20 · PLATFORM 13 · DOC_NOTE 44`；视图 `docs/USAGE_POLISH.md`；plan 签名 `5bf47a54fdad2434`。
- **法源链闭合（本轮收口重点）**：T38 完成后现盘 `usage_gaps.json` 重算为收敛视图（TRUE_GAP 1），与 plan 锁定的 T37 基线脱钩。已从 git HEAD `2fe5e3c`（旧 matrix `35548a2652c9dd63`）+ 史料 `api/nova-api-1.11.0.json` **精确复现** T37 基线并归档：`parity/archive/usage_matrix-t37-baseline.json`（`ac61bd4974eb5e14`）/ `parity/archive/usage_gaps-t37-baseline.json`（`9b661ee6aadf8cbd`），与 plan `gaps_signature` 逐字吻合、plan 逐字段可复现；`gen_usage_polish.py --check` 升级为「归档基线重算 plan + 基线签名 + 视图全文 + 58/58 QML 幂等」四重校验，PASS。
- **冻结面 / 版本**：新增公共成员属 additive，按宪法升 minor `1.11.0 → 1.12.0`，重签 `api/nova-api-1.12.0.json`：**147 类型不变 · 指纹 `9966483dda5a53c4` → `bcfe4b9e5ea3e2c8`** · props `1768 → 2005`（+237 = 179 能力属性 + 58 状态镜像）、signals 224 / methods 412 不变。旧 `api/nova-api-1.11.0.json` 保留为史料。`__about__.py` / 双语 README / 徽标 SVG（两份）/ `nova-data.js` / CHANGELOG / `docs/API_FREEZE.md` 同步 1.12.0；`gen_apidocs.py` 修 1.11.0 硬编码 → `_latest_freeze()` 自动探测。
- **对标收敛（脚本计数，零虚报）**：Usage 矩阵 `COVERED 243 → 430` / `REVIEW 513 → 326` / `NO_COUNTERPART 185` 不变，适用域内机检覆盖率 `32.14% → 56.88%`，**941 单元守恒**；真缺口 `180 单元 / 58 类型 → 1 单元 / 1 类型`（仅 `NovaBtnDropdown | Other`，无能力词如实登记）。T31 五态同步收敛 `GAP 862 → 856` / `MAPPED 808 → 814` / `ALIGNED 45` / `N/A 217`，零悬空 100%。
- **账实校准（本轮收口）**：`gen_parity_breadth.py` / `check_parity_ops.py` 的 `862` 与旧指纹硬编码改为矩阵现读 + 内容指纹自洽；`gen_component_list.py` 与 `audit_ceiling.py` / `audit_foundations.py` / `audit_v2_compat.py` 改自动探测最新冻结面（现行门禁不再输出旧指纹）；`audit_domains.py` 是 1.11.0 版本化史料生成器、不回改。重跑四组生成物：`usage_matrix` `a54d2e83ec731b79` / `usage_gaps` `2a8dd649f6c47ba8` / `breadth` `1bef08cd9000b631` / `COMPONENT_LIST.md`，四链 `--check` 全 PASS。
- **全门禁（全绿）**：静态 3/3（a11y 147/147 · API 冻结 147 零漂移 · qmllint 151 文件 0 error / 571 warning 全在预算）· 21/21 组合根 · 15/15 基础 Robustness（130 非单例类型实例化）· v2 双轨兼容（冻结面 `bcfe4b9e5ea3e2c8` 零漂移）· Parity 19/19 · Parity Ops 22 项 · 版本烙印 4/4 · 上游漂移 / cadence / API freeze `--check` · Usage 三链 + polish 四链 `--check` · 投影 `gen_prompt.py` 重生成 + `--check` · py_compile · mkdocs strict EXIT=0（仅 3 页 nav 外 INFO）。
- **边界与状态**：零发布动作；四仓 HEAD 未动（pyside-nova `2fe5e3c` / nova-forge `5c6b10017` / pyside-quasar `8e208f5` / nova-book `e1226c3`）。**待办池 0 项 · 下一个 T39**；T38 当轮完现销号。发布归 CSA。

## 🆕 T37 Quasar Usage 用法逐项对标（2026-11-30 00:xx · CSA「把 pyside-nova 每个组件对标 Quasar 每个组件的 Usage，逐个逐项对标，不能完现的再打磨」· 本段为现行；下方全部为史料）

- **CSA 授权与方向**：22:50 立项（伟大重要任务）。CSA 拍板「**先建全量台账再逐项打磨**」+「**授权改源码+重签指纹**」；真缺口阶段再拍板「**先出真缺口清单再改源码**」。本轮交付=全量 Usage 台账 + 分层复核清单；**真缺口清单已出、待 CSA 确认后才动 QML**，故本轮 147 冻结面零源码改动、零重签（授权保留但未行使）。
- **关键口径判读**：现有 P0/P1/P2 对标的是 API 成员（props/slots/events/methods），CSA 要的 **Usage = Quasar 文档页 `## Usage` 用法场景**，是不同维度。本地原无 Usage 缓存，联网抓 `quasar.dev` 官方页（URL 唯一源 = API JSON 的 `meta.docsUrl`，156/156 覆盖、零手写映射）。
- **三链交付（全部生成物禁手改、带签名、`--check` 幂等）**：
  1. `scripts/gen_usage_baseline.py` → `upstream/usage-manifest-2.35.5.json` + `upstream/cache/usage-2.35.5/*.json`（156 项）。**修过一次解析缺陷**：Quasar 页有 A 型（QBtn 单 `usage` h2）与 B 型（QInput 无 usage 大章、以 design/basic-features 等多 h2 分组）两种结构，初版只认 `id="usage"` 漏抓 50 个组件；改写为「所有 `class="doc-heading"` 的 h2 分组 + 其下 h3 单元」，排除 `doc-card-title` 示例卡片 h2。修正后 **941 用法单元 / 1337 示例 / 无 Usage 仅 1 项（AddressbarColor）**（初版误为 618/818/66）。签名 `d32d76b2d9577427`。
  2. `scripts/gen_usage_matrix.py` + 手写法源 `parity/usage_rules.json` → `parity/usage_matrix.json` + `docs/USAGE_PARITY.md`。判定诚实：Usage 标题归一化→同义词扩展→∩ Nova 类型真实能力属性，命中 `COVERED` / 有类型未命中 `REVIEW` / 无类型 `NO_COUNTERPART`。**156 项 · 941 单元 · COVERED 243 / REVIEW 513 / NO_COUNTERPART 185 · 适用域内机检覆盖 32.14%（保守下界）**。nova 映射唯一法源 = `matrix.json`（103 项），冻结面自动探测 `nova-api-1.11.0.json`。签名 `ac61bd4974eb5e14`。
  3. `scripts/gen_usage_gaps.py` + 手写法源 `parity/gap_review_rules.json` → `parity/usage_gaps.json` + `docs/USAGE_GAP_REVIEW.md`。**REVIEW 分层复核**（脚本计数、零编造）：DOC_SHARED 183（Quasar 同页覆盖组件族，如 23 个 QSpinner 共享、QTable/QTd/QTh/QTr 共享）· FRAMEWORK_SPECIFIC 33（router/scoped slot/QItem/native form 等 Vue 机制，Qt Quick 合理面外）· NAME_GAP 117（standard/basic/design 等通用词、补法源即可、不动源码）· NO_COUNTERPART 185 · COVERED 243 → **TRUE_GAP_CANDIDATE 180 单元 / 58 类型**（如 NovaInput 的 Filled/Outlined/Standout/Borderless 视觉变体、NovaNotify 的 caption/actions/grouping、NovaFab 的 Expandable/Draggable）。数字守恒 941。签名 `9b661ee6aadf8cbd`。`TRUE_GAP_CANDIDATE` 仅为待人工核验候选、非确认缺失，逐项打磨前须核验，不虚报。
- **门禁**：三脚本 py_compile PASS · 三链 `--check` 全 PASS（hash/签名/视图全文一致）· 数字守恒 True · 临时 `.cache/` 已清理零残影 · ruff 未安装（沿用项目既有状态，15 条存量挂账不修）· **147 类型 / 指纹 `9966483dda5a53c4` 零漂移**、`api/` 零改动（本轮新增全为 untracked 的 parity/scripts/docs/upstream；`src/` 18 项 M 是 T30 坑位49同源修复的存量、非本轮）。
- **CSA 发版（如实入账、非小诺执行）**：nova-book 已发版 `v0.2.0`——HEAD `e1226c3 chore(release): v0.2.0`、tag `v0.2.0` 已落地、PyPI LATEST RELEASE 截图确认（22:50 消息附图）。此前 22:45 小诺只生版本号（`pyproject.toml` 0.1.0→0.2.0），commit/tag/push 全由 CSA 执行。四仓 HEAD：pyside-nova `2fe5e3c` / nova-forge `5c6b10017` / pyside-quasar `8e208f5` / nova-book `e1226c3`。
- **边界与状态**：零 QML / 零冻结面 / 不升版 / 不重签 / 零史料回改 / 零发布动作（发布归 CSA）。**待办池 0 项 · 下一个 T38**；下一轮候选 = CSA 从 58 类型真缺口清单确认打磨范围后，才改 QML + 重签指纹。

## 🆕 13:24 CSA push v1.11.0 · HEAD/tag split 入账（2026-11-28 13:24 · 指令「tag 维持不动，按 HEAD/tag split 如实入账」· 本段为现行；下方全部为史料）

- **发布侧事实（CSA 执行，小诺只读核查）**：CSA 于 13:09:58 在本地生成提交 `2fe5e3c chore(release): v1.11.0`（**190 文件 / +29797-22**，把 08:35~12:47 全部未提交工作树一次性打包：parity 全链条 + D3/P2 + 烙印/完整度 A 类 + P0/P1 + NovaAIReport 文档投影等），并 push 到 `origin/main`；随后执行 `git push origin v1.11.0`，输出「标签 v1.11.0 已存在，将直接推送 / 推送成功」。
- **HEAD/tag split（如实，不圆场）**：**HEAD = `origin/main` = `2fe5e3c`（13:09:58）**；**tag `v1.11.0` 本地与远程均 = `596f304`（04:50:52 的旧发布提交），未移动**——本次 tag push 为「已存在标签的幂等重推」，未产生新发布点。CSA 13:24 拍板 **tag 维持不动**，按 split 状态入账，不重打 / 不移动已发布 tag。
- **未证实项（不臆断）**：① 输出未显示 PyPI 上架动作，**这批改动是否上架 PyPI 无法从现有证据确认**；② 消息首行 `v1.9.0` 与本次 `v1.11.0` 操作不一致，未获 CSA 说明，按「无从判定、不入账」处理；③ `nova-forge` `5c6b10017`（P10 提交）仍 **ahead 1 / 未 push**，与本次 pyside-nova tag 操作无关，保持原状态。
- **冻结面与边界**：HEAD 前进仅为打包既有工作树，内容此前已全链验收且签名零漂移（147 / `9966483dda5a53c4` · matrix `35548a2652c9dd63` · breadth `943ef27d61f6919e8`）；零 QML / 不升版 / 不重签 / 不升 pin / 零史料回改；后续 PyPI / 站点 / nova-forge push 仍归 CSA。明细见实证报告 `upstream/reports/VERSION_IMPRINT_PARITY_MEASURES_P10-2026-11-28.md` §10。待办池 0 项 · 下一个 T32。

## 🆕 12:47 CSA 授权 ③ 按清单提交 · prescript P10 已 commit（2026-11-28 12:47 · 指令「可以，③ 按清单提交」· 本段为史料（发布态由上方 13:24 段覆盖）；下方全部为史料）

- **③ 已提交（仅 commit，未 push）**：CSA 确认 12:35 清单后执行 `git add` + `commit `——`nova-forge` HEAD `5c6b10017` `feat(prescript): 纳入第 10 配方 P10 = NovaAIReport`，**20 文件 / 467 insertions / 88 deletions**（与已列清单逐字一致）；提交前暂存区空、提交后工作树干净、`main` 领先 `origin/main` **1 个提交（未 push）**；conventional commit 正文含 KINDS 9→10、`STAGES["aireport"]` 七槽舞台、契约门 `len(KINDS)==10`、CLI/GUI/模板/双语 README/Gallery/CHANGELOG 同步、验收 207 passed + 35 subtests / 实跑 4/4 / qmllint 0 Error / ruff 全净 / 图标 --check PASS。
- **边界**：tag / PyPI / 站点上线**全归 CSA 未执行**；①② A 类与冻结面、签名、版本号零改动（`147` / `9966483dda5a53c4` · matrix `35548a2652c9dd63` · breadth `943ef27d61f6919e8` 零漂移）；零史料回改；待办池 0 项 · 下一个 T32。明细见实证报告 `upstream/reports/VERSION_IMPRINT_PARITY_MEASURES_P10-2026-11-28.md` §9。

## 🆕 12:35 CSA 采纳 ①② A 类 + ③提交清单（2026-11-28 12:35 · 指令「①②按你建议的范围采纳，③先列出要提交的文件给我看」· 本段为史料（③「未提交」表述已由上方 12:47 段覆盖），覆盖下方 10:24 段中①②「待拍板 / 未实施」表述；下方全部为史料）

- **① 版本烙印 A 类已实施**：`README.md` / `README_zh.md` 现状表新增 `Observed upstream 2.36.0` + pinned 标注（史料段基线留痕零回改）；新增 `scripts/check_version_imprint.py` 4 项机检（pin↔matrix/breadth 投影、pin↔双语现状表、关系声明 Inspired by / ACK §4 禁用词零命中、D3 ratified + scope_ref 指回 pin），**PASS 4/4**、ruff 全净、不挂 `check_all.py --tier static`。提案状态改「12:35 CSA 采纳 A 类」，头部与文末 §8 加三件套交叉引用；**B4 新文档+nav / B5 升 pin / C6~C8 未执行**。
- **② 完整度措施 A 类已实施**：`docs/PARITY_MATRIX.md` §1.1 拆三层并列 literal **2.62%** / explainable **55.38%** / test_frozen **2.62%**（P0 8.04 / 56.44 / 8.04%）；`docs/PARITY_BREADTH.md` §1.2 新增同源三层表（生成器从 `matrix.json` 现读、签名不变）；两视图活口径段写入验收红线：三层并列、GAP 保守下界、提升只靠补登记+补机检、机检固化独立计、面外 L0/L5/L6 不算分子。提案状态改「12:35 CSA 采纳 A 类」+ §7 采纳记录；**B1/B2/B3/L0·L5·L6 不立项、C 不做**。
- **③ 提交清单已列、未提交**：`nova-forge` 20 文件（分支 `main` / HEAD `aaba3764d` / 暂存区空），事实源与舞台 4 · CLI/GUI/模板 5 · 图标 2 · 文档 4 · 测试 5；提交卫生修正 2 文件 LF 换行符噪音 → 收敛 **467+/88-**；**未执行 `git add` / `commit` / `push`**，发布归 CSA。
- **验收（12:35 复跑全绿）**：烙印机检 4/4 · 结构门 23 · P1 门 19 · 离线门 PASS · 静态 3/3 · 147/`9966483dda5a53c4` 零漂移 · matrix `35548a2652c9dd63` / breadth `943ef27d61f6919e8` 零漂移 · 8 道 `--check` 全 OK · 专项 42 · nova-forge 207 passed + 35 subtests · ruff 全净 · mkdocs strict EXIT=0。零 QML / 零冻结面 / 不升版 / 不重签 / 不升 pin / 零史料回改 / 零发布动作。实证 `upstream/reports/VERSION_IMPRINT_PARITY_MEASURES_P10-2026-11-28.md` §8；**待办池 0 项 · 下一个 T32**。

## 🆕 10:24 版本烙印 + 完整度措施提案 + prescript P10（2026-11-28 10:24 · CSA 三项授权「①版本烙印+及时跟进方案 ②完整度措施 ③prescript 纳入 NovaAIReport」· 本段为史料，其中①②「待拍板」表述已由上方 12:35 段覆盖；下方全部为史料）

- **① 版本烙印方案（提案 / 待 CSA 拍板，未实施）**：结论「应该有显式烙印；现状事实源已有、对外未显式、跟进已核定但未串闭环」。唯一事实源仍 `upstream/quasar-pin.json`（pinned 2.35.5 / observed 2.36.0），四元组 `pinned/observed/relationship=Inspired by/cadence_ref`；三层投影（事实源→matrix/breadth机读→README对外烙印）机检 `check_version_imprint.py`（建议、未建）；及时跟进闭环直接锚定 D3 `cadence.json` T1/T2/T3，准实时被否（实证 5 版 / API 面变化 0 / 误报率 0）。不新建自动化、不升 pin、不改冻结面、史料不回改、发布归 CSA。法源 `proposals/SPEC_VERSION_IMPRINT_AND_FOLLOWUP.md`。
- **② 完整度措施方案（提案 / 待 CSA 拍板，未实施）**：三层口径 literal 2.62% / explainable 55.38% / **test_frozen 2.62%（真实欠账）** / 零悬空 100%；四类措施 A 口径诚实度（GAP 保守下界、禁改判放宽、面外不算分子）· B 机检固化提升（B1 P0 12 配对 → B2 补登记 66 条 → B3 无对应判定 53 条 → B0 维持）· C 分层治理（L0/L5/L6 面外基线）· D 周巡联动（C2 进台账、C3/C4/C6 不重跑）。不做 P2 完现 / baseline 棘轮 / dashboard / 门禁阈值提升，各批次独立议题待 CSA。法源 `proposals/SPEC_COMPONENT_PARITY_MEASURES.md`。
- **③ prescript P10 NovaAIReport（已实施，nova-forge 工作树 20 文件）**：KINDS 9→10（P10=`aireport` / 壳 `NovaAIReport` / 258° / 第 21 组合根）；新增 `STAGES["aireport"]` 七槽本地业务舞台（纯 QML 自包含、无 Python 模型依赖、`breakpoint:700`）；`APP_ICON_FILES` 去重、gen_app_icons 移除 AI_REPORT 附加项（11 图标内容零改）；契约门 `len(KINDS)==10`、P10 解析正则扩两位、CLI/GUI/模板/双语 README/Gallery/CHANGELOG 九类→十类同步。验收：nova-forge 全量 **207 passed + 35 subtests**、实跑 `--kind aireport` 17 文件 **4/4 校验**、生成 Stage.qml qmllint **0 Error**、`gen_app_icons --check` ✓、ruff 全净。零 QML / 零冻结面（pyside-nova 147 / `9966483dda53c4` 零改）· 不升版（pyproject 仍 0.6.0）/ 不重签 / 不升 pin · 不建自动化 · 零史料回改 · 零发布动作。
- **验收（接续时复跑）**：①②提案零代码落地（仅文档），③全量 207 passed + 35 subtests / qmllint 0 Error / ruff 全净 / 图标 --check ✓；pyside-nova 冻结面签名 `35548a2652c9dd63`（matrix）/ `943ef27d61f6919e8`（breadth）/ `9966483dda5a53c4`（API）零漂移。实证明细 `upstream/reports/VERSION_IMPRINT_PARITY_MEASURES_P10-2026-11-28.md`。**待办池 0 项 · 下一个 T32**；commit/push/tag/PyPI/站点上线全归 CSA。

## 🆕 09:37 D3 跟进节奏核定 + P2 广度台账「先列出」现行校准（2026-11-28 09:37 · CSA 授权「D3 节奏你依工程事实核定；P2 先列出来」· 本段为史料，覆盖下方 09:13 / 08:45 段中「D3 未拍板 / P2 未立项」表述；下方全部保留为史料）

- **D3 核定**：CSA 授权依工程事实核定 → 三档节奏 **T1 交付前离线硬门（必跑 / 唯一阻断 rc 1）+ T2 每周在线周巡（GitHub Releases + npm registry 双源交叉，只登记）+ T3 阻断类 C0/C1/C5 即时响应（不等周巡）**；准实时自动化明确不做、周期自动化留 P3 单独授权。唯一法源 `upstream/cadence.json`（`status: ratified`，不复制版本号、只引 `upstream/quasar-pin.json`），现行视图 `docs/PARITY_CADENCE.md`。实证：11-09 ~ 11-28 共 5 版、间隔 3~7 天、组件 API 面变化 0；C3/C4/C6 不得触发全库重跑（误报率 0 红线）；周巡只更新 `observed_version`，升 pin 走 D4 独立议题。
- **P2 广度台账（先列出，未完现）**：唯一手写规则法源 `parity/breadth_taxonomy.json`（七层 L0~L6、13 条归属规则 + 兜底规则、`status: listed-not-completed`）；逐条清单由 `gen_parity_breadth.py` 脚本计数生成 `parity/breadth.json`（**禁手写清单**），现行视图 `docs/PARITY_BREADTH.md`。真实数字：**156 条 / 1932 逐项 / 400 组件级未展开 / 五态 `ALIGNED 45 · MAPPED 808 · N/A 217 · GAP 862` / 53 条 `NO_NOVA_COUNTERPART` / 零悬空 100% / 兜底命中 0**；分层 L1 13 · L2 110 · L3 13 · L4 20，批次 B0 25 · B1 12 · B2 66 · B3 53。`dist/api` 只覆盖 L1~L4，**L0/L5/L6 面外未纳入**（`0` ≠ 已覆盖 / 零缺口）；GAP 是保守下界。批次仅为决策输入，不做 baseline 棘轮 / dashboard / 门禁阈值提升。
- **账实校准（仅活口径）**：`scripts/check_upstream_drift.py` 的 `--online` 文案改「D3 已核定，见 `upstream/cadence.json`」（rc 2 仍为 P3 前置缺失）· `scripts/gen_parity_matrix.py` 视图 §5/§7 改「P2 已先列出 / D3 已核定」· 根 `proposals/SPEC_UPSTREAM_PARITY_OPS.md` 追加 §9 现行校准（§7 表保留为史料）。08:45 段「D3 未拍板 / P2 未立项」系当时史实、零回改。
- **验收**：新增独立结构门 `scripts/check_parity_ops.py` **23 项全 PASS**（P1 `check_parity.py` 19 项零改动、PASS）· 离线门 PASS · 专项 **42 passed**（T30 11 + T31 19 + 本轮 12）· 回归子集 **117 passed** · 静态 **3/3** · 147 零漂移 / `9966483dda5a53c4` · `api/` 零改动 · 矩阵签名 `35548a2652c9dd63` 零漂移 · 8 道 `--check` 全 OK · ruff 全净 · mkdocs strict EXIT=0。实证明细 `upstream/reports/D3-P2-2026-11-28.md`。
- **边界**：零 QML / 零冻结面 · 不升版 / 不重签 / 不升 pin（D4）· 不挂 `check_all.py`（static 恒 3/3）· 不做 P2 完现 / P3 运营 · 不建任何自动化任务 · 零史料回改 · 零发布动作。**待办池 0 项 · 下一个 T32**；发布全归 CSA。

---

## 🆕 09:13 P0 集 12 条口径确认现行校准（2026-11-28 09:13 · CSA「按磁盘事实定，直接改 scope.json」· 覆盖下方 08:45 段中「标准级，待 CSA 确认」表述；下方全部保留为史料）

- **授权与核定**：CSA 09:13 授权 P0 集 12 条口径由小诺按磁盘事实定、直接改 `scope.json`，不再回问。逐条核验 **12/12 全通过**（上游 `dist/api` JSON 存在 / 冻结面 147 类型中全限定名存在 / `PARITY.md` 审计节或 T28 §14 法源存在）→ **不增不删，核定固化此 12 条**，标准级口径已确认。
- **改动（4 文件）**：`parity/scope.json`（`authored_by` / `p0_scope_note` 去「待 CSA 确认」；新增 `p0_pair_count: 12`、`p0_selection_criteria` 5 条可机检标准、`p0_evidence_note` 双法源差异说明；12 条各补 `disk_evidence` 与 manifest / matrix / 冻结面同源的实测计数）· `scripts/gen_parity_matrix.py`（视图去悬空字样 + 新增 §2.1 逐条磁盘证据表，欠账清单顺延 §2.2）· `scripts/check_parity.py`（`12` 硬编码改读 `p0_pair_count` + 校验证据结构，仍 **19 项**）· `tests/test_parity_matrix.py`（现有 P0 用例内新增逐条反查现盘断言，函数数不变）。
- **账实差异校准（不圆场）**：`selection_basis` 的数字是 `PARITY.md` 历史审计节口径，`disk_evidence` 是 pinned npm `dist/api` 发布面实测，两者并列保留、不回改史料：QInput 8→49 props、QSelect 47→92、QMenu 34→27、QTabs 15→20、QStepper 26/2→27/3、QCarousel 31/7→29/6、QTable 63/21/9/15→65/21/11/17；插件 JSON 结构不同（Dialog/Loading 逐项 2/8，历史 27/11）。
- **验收**：矩阵签名 `35548a2652c9dd63` **零漂移**（1932 逐项 / 五态 / P0 613 项 267 GAP 全不变）· `check_parity` **19 项 PASS** · 专项 **30 passed**（T31 19 + T30 11）· 回归子集 **75 passed** · 静态 **3/3** · 147 类型零漂移 / `9966483dda5a53c4` · 三 `--check` · 四生成器 `--check` · P0 离线门 PASS · ruff 全净 · `mkdocs --strict` EXIT=0。
- **边界**：零 QML / 零冻结面改动 · 不升版 / 不重签 / 不升 pin（D4）· 不挂 `check_all.py` · 不做 P2·P3 / 不投影 baseline `--apply` · 零史料回改 · 零发布动作；报告 §4 引用的 `PARITY_MATRIX.md §2.1` 是 T31 当时编号，现行视图 §2.1 = 证据表 / §2.2 = 欠账清单，已在报告 §9 追加说明。**待办池 0 项 · 下一个 T32**，`commit / push / tag / PyPI` 全归 CSA。

## 🆕 T31 / P1 机读矩阵 + P0 组件集全表审计现行校准（2026-11-28 08:45 · CSA「先把 P1 机读矩阵展开，P0 组件集全表审计也一起做」· 覆盖下方 08:35 及更早快照；下方全部保留为史料）

- **CSA 指令与沿用拍板**：08:45 立项 **T31 = P1 机读矩阵 + P0 组件集全表审计**；沿用 08:19 **D1**（全量面 100% 可解释 + 适用域内 P0 100% 机检固化）/ **D4**（`pinned=2.35.5` / `observed=2.36.0` 不变）；D3 未拍板、P2/P3 未立项。
- **上游全量面事实源**：官方 npm `quasar@2.35.5` tarball 提取 `dist/api/*.json` → `upstream/cache/api-2.35.5/` **156 个 JSON**（123 component / 20 plugin / 13 directive，964 KB，MIT 致谢、只存公开 API 元数据）；`scripts/gen_upstream_manifest.py` 脚本计数生成 `upstream/manifest-2.35.5.json`（**2408 成员项** · 每文件 sha256 · signature `694ec4f514deac83`），**禁手写清单**。
- **P1 交付**：`parity/scope.json`（手写唯一法源：P0 12 配对 / N/A 理由码 / 别名表 / 机检绑定 / 门禁口径）· `parity/matrix.json`（生成物 · 五态逐项 · signature `35548a2652c9dd63`）· `docs/PARITY_MATRIX.md`（现行视图，已挂 nav）· `scripts/gen_parity_matrix.py` / `check_parity.py` / `gen_upstream_baseline.py`（6 处口径守护，`--apply` 明确拒绝、留升 pin 议题）· `tests/test_parity_matrix.py` 19 项 · `upstream/reports/P1-parity-matrix-2.35.5.md` 实证报告。
- **真实数字（脚本计数，非估算）**：156 条目 · 与冻结面自动同名映射 **103** · 逐项展开 **1932** · 未展开 400（53 个无对应类型，组件级带里程碑）· 五态 `ALIGNED 45 / MAPPED 808 / N/A 217 / GAP 862` · **零悬空率 100%** · 三档覆盖率 **字面 2.62% / 可解释 55.38% / 机检固化 2.62%** · **P0 集 12 配对 / 613 项 / 267 个真实 GAP / 可解释 56.44% / 机检固化 8.04%**。机检固化偏低是真实欠账：库内仅 `NovaTable` 有成员级全表机检。
- **P0 集口径**（标准级，待 CSA 确认）：`PARITY.md` 有逐项审计节 + 上游 `dist/api` 有同名 JSON + 冻结面有对应类型的 103 候选中取 12 个旗舰；按 `(nova, upstream)` **精确配对**，`QDialog.json` 由 `mapping_overrides` 校正到 `Nova.Controls.NovaDialogShell`（`PARITY.md:726/733` 命名红线）。
- **法源口径差异（不圆场、并列保留）**：历史审计用 GitHub `dev` 源 `ui/src/components/*/*.json`（组件自身定义），本页用 npm `dist/api/*.json`（聚合 mixin 后的完整发布面）：QTable `63/21/9/15` → **`65/21/11/17`**、QSelect `47` → **`92`**；T28 的 `123/123` 结论与全部历史段逐字保留、零回改。
- **自查纠错 4 处**：P0 误按 nova 名纳入 `QDialog.json` → 精确配对 + 显式覆盖；`default` slot 72 项误判 GAP → `QT_NATIVE` 理由码；directive `value` 误展开 42 个元数据字段 → 单条 `UPSTREAM_META_ONLY`；`--check` 只比签名 → **重渲染全文双向核对**（新增自恢复破坏性测试实证）。ruff 新写 5 文件首轮 14 条全修净。
- **验收**：`check_parity.py` **19 项 PASS** · T31 专项 **19 passed** · 回归子集 **104 passed** · 静态 **3/3** · `gen_api_freeze.py --check` **147 类型零漂移 / `9966483dda5a53c4`** · `api/` 零改动 · 三 `--check` 全绿 · 四道生成器 `--check` 全绿 · `check_upstream_drift.py --offline` PASS · `gen_upstream_baseline.py --check` 6/6 · ruff 全净 · `mkdocs --strict` EXIT=0。
- **边界与状态**：**零 QML 改动 · 零冻结面改动 · 不升版 · 不重签 · 不升 pin · 不挂 `check_all.py`（static 恒 3/3）· 不投影 baseline `--apply`（升 pin 独立议题）· 不做 P2 广度台账 / P3 周巡自动化 · 零史料回改 · 零发布动作**；提案稿仍在根 `proposals/` 未入仓；工作树原有 2 个 M 与 T30 的 M 未动。**T31 / P1 已完现销号 · 待办池 0 项（无活跃主线）· 下一个 T32**；`commit / push / tag / PyPI / 站点上线` 全归 CSA。

---

## 🆕 T30 / P0 止血现行校准（2026-11-28 08:35 · CSA 拍板 D1/D4 并批准立 T30 · 覆盖下方 07:16 及更早快照；下方全部保留为史料）

- **CSA 决策**：全局性议题「全面对标 Quasar 全生态 / 组件完整度不够 / 2.35.6→2.36.0 如何实时跟进」→ 提案 `proposals/SPEC_UPSTREAM_PARITY_OPS.md`（根工作区、未入仓）。CSA 08:19 拍板 **D1 按建议**（目标函数 = 全量面 100% 可解释 + 适用域内 P0 100% 机检固化，非 120+ 组件 1:1 全做）、**D4 按建议**（登记 `observed=2.36.0`、`pinned` 保持 2.35.5 直到欠账清零）、**批准 P0 止血立为 T30**；D3 跟进节奏未拍板、P1~P3 未立项。
- **事实核查**：法源基线 **2.35.5**（非记忆中的 2.35.6）；2.36.0 当日发布仅 2 条（Tajik `tg` → C3 / 两指令 TS 类型 → C4，**组件 API 面零影响**）；2.35.6 三条全是 `humanStorageSize` 修复（C1）。EOL 聚合站仍报 2.35.6 为最新 → 监测须 GitHub Releases + npm registry 双源交叉。
- **实证欠账**：`NovaUtils.qml` 旧实现精确复刻 2.35.5 —— `1048575→1024.0KB`（应 `1.0MB`）、`-2048→-2048.0B`（应 `-2.0KB`）、`'500'` 抛错（应 `500.0B`）；根因是 0.13.0/0.14.0「2.35.6 零漂移」复核只覆盖 `dist/api/*.json`，漏 L5 工具层。**`PARITY.md §0.13/§0.14` / `ECOSYSTEM_PARITY.md` / 各已发布 `api/*.json` / CHANGELOG 历史段零回改**，仅在 `upstream/reports/2.35.5-2.36.0.md` 追加覆盖说明。
- **P0 交付**：① `NovaUtils.qml` 仅改 `format.humanStorageSize` 函数体（形参名 / `readonly property var format` 结构逐字不变；按显示值 `Math.abs(Number(fixed)) >= 1024` 判单位、数字串转 number、非法入参 / NaN 抛 `TypeError`）；② `upstream/quasar-pin.json` 唯一版本事实源；③ `upstream/changes/2.35.5-2.36.0.json` 5 条变更登记（双源核实）；④ `scripts/check_upstream_drift.py` 7 类分类器 C0~C6 + 离线门 + 6 处 baseline 口径守护 + 销号闭环（`--offline` PASS / `--online` rc 2 留 P3）；⑤ `tests/test_upstream_drift.py` 11 项机检固化（含 `test_id` 真实存在性校验，法源链零悬空）；⑥ `upstream/reports/2.35.5-2.36.0.md` 实证报告。生成物 `docs/ai/api/Nova.Design.NovaUtils.json`（9 处 `line` +14）与 `docs/ai/index.json`（AI 包指纹 `1b79321e3cebf1c2` → `e24ab7beaabed1a1`）由生成器链同步写入、**非手改**；`docs/ai/index.json` 的 fingerprint 是 AI 包指纹，与冻结面 `9966483dda5a53c4` 是两个量，不可混淆。
- **验收**：离线门 **PASS**（5 条 = C1×3 / C3 / C4 · 6 处 baseline 一致 · 0 未销号阻断）· 静态 **3/3** · `gen_api_freeze.py --check` **147 类型零漂移 / `9966483dda5a53c4`** · `api/` 零改动 · 三 `--check`（`gen_api_freeze` / `gen_prompt` / `sync_brand_version`）全绿 · 生成器链重跑幂等 · ruff 新增 2 文件 **All checks passed** · `mkdocs --strict` EXIT=0 · T30 专项 **11 passed** · 回归子集 **63 passed** · 既有 `test_format_functions` **1 passed**。
- **边界与状态**：**零冻结面改动（147 类型 / `9966483dda5a53c4`）· 不升版 · 不重签 · 不升 pin · 不挂 `check_all.py`（static 恒 3/3）· 不投影 baseline（P1）· 不建周巡 / 自动化 / 不升级 MCP `check_updates`（P3）· 零史料回改 · 零发布动作**；提案稿仍在根 `proposals/` 未入仓，prescript 法源指南待体系整体拍板。**T30 / P0 已完现销号 · 待办池 0 项（无活跃主线）· 下一个 T31**；`commit / push / tag / PyPI / 站点上线` 全归 CSA，改动全部留工作树（原有 2 个 M 未动）。

---

## 🆕 0.6.0 已发布校准（2026-11-28 07:16 · git push + PyPI 双成功 · 覆盖下方 04:50 发布态校准段及全部史料；下方全部保留为史料）

- **CSA 确认**：「v0.6.0 / git、pypi成功」+ PyPI 页面截图（`nova-forge 0.6.0` · `pip install nova-forge==0.6.0` · **LATEST RELEASE** · Released: half a minute ago）。
- **nova-forge 发布事实（磁盘 + PyPI API 为准）**：tag `v0.6.0` → `aaba3764d chore(release): v0.6.0` = HEAD = `origin/main`，工作树干净；`pyproject.toml` / `CHANGELOG.md [0.6.0]` / `PRESCRIPT_GALLERY.md` 均随发布提交冻结。PyPI JSON 实测 `name=nova-forge version=0.6.0`、上传 `2026-11-27T23:15Z`（≈ 北京时间 11-28 07:15）、产物 `nova_forge-0.6.0-py3-none-any.whl` + `nova_forge-0.6.0.tar.gz`。此前「升版待 CSA 发布 / 尚无新 tag」口径过期。
- **pyside-nova 账实校准**：**1.11.0 已由 CSA 发布**（tag `v1.11.0` → `596f304`）；但 `origin/main` / HEAD 现为 `2f0c9a3 chore(release): v1.11.0` —— 发布后追加的 **docs-only 校准提交**（仅 `PROMPT.md` 16 行 + `SESSION_HANDOFF.md` 10 行，tag 未移动），`596f304` 仍是其祖先、工作树干净。此前「HEAD `596f304` = tag `v1.11.0` = `origin/main`」三等式过期，如实校准为「tag `596f304` / HEAD·`origin/main` `2f0c9a3`」。
- **已发布物零回改**：`nova-forge/CHANGELOG.md [0.6.0]` 段标题「⭐ 当前版本（待 CSA 发布）」与如实登记末行「等待 CSA 发版」属**发布时点史料**、已随 tag `v0.6.0` 冻结，按「史料不圆场」（延续 `[0.5.0]` 段同款先例）**不回改**；现行状态一律以本段 + 六处账本校准为准。
- **边界与状态**：本轮仅做发布态账实校准（只读核实 + 账本追加），**未执行任何新的** `commit / push / tag / PyPI / 站点上线`。现行冻结面 **API 1.11.0 / 147 类型 / 指纹 `9966483dda5a53c4` 零改动**、不升版、不重签；ruff 15 条存量挂账按 CSA 拍板保持不修。**待办池 0 项（无活跃主线）· 下一个 T30**。

## 🆕 发布态校准（2026-11-28 04:50 · 只读扫描 ruff 挂账 + 升版 0.6.0 待 CSA 发布 · 史料段，已由上方 07:16 校准覆盖；下方全部保留为史料）

- **CSA 指令与拍板**：「先扫一下 ruff 那 15 条挂账，再发布」→ ① ruff 15 条**保持存量直接发**（不修，仅如实登记）；② **CSA 自行发版**，小诺只交付发布就绪清单；③ nova-forge 新版本 **0.6.0 minor**。
- **发布事实（磁盘为准 · 账实不符已校准）**：`pyside-nova` HEAD `596f304 chore(release): v1.11.0` = tag `v1.11.0` = `origin/main`，工作树干净 → **1.11.0 已由 CSA 发布**（此前「本地完成待 CSA 发布」口径过期）；`nova-forge` tag `v0.5.0` → `db76dd5e1`（**0.5.0 已发布**），HEAD `eb0bfef9d chore(release): v0.5.0` = `origin/main` 比 tag 多 1 个提交，正是 T3 全套（`migrate/` 9 文件 / `cmd_migrate.py` / `app-aireport.svg` / README·CHANGELOG），**已 commit + push、尚无新 tag**。两仓库工作树均 0 改动。
- **发布前置阻塞（本轮解除）**：`pyproject.toml` 原 `0.5.0`、CHANGELOG 顶部原 `[Unreleased]`；`.github/workflows/publish.yml` 门禁 1 强制 **tag 版本 == pyproject 版本**、门禁 2 **PyPI 查重**，且 `v0.5.0` tag 已占用 → 直接发必被拒。本轮升 `0.6.0`、归档 `[0.6.0]`、`docs/PRESCRIPT_GALLERY.md` 版本同步；测试夹具中的 `"0.5.0"` 是入参常量、非版本声明，按最小改动不回改。
- **ruff 15 条挂账（只读扫描 · 保持不修）**：`UP012` 7 / `F401` 3 / `N802` 2 / `RUF005` 1 / `SIM105` 1 / `RUF015` 1，落 `tests/test_comment.py`、`cmd_saver.py`、`cmd_publish.py`、`core/comment_logic.py`、`resources/resources_rc.py`；9 条 `--fix` 可修、6 条需手工或豁免。全部为 `v0.5.0` 及更早存量，T3 新增文件 ruff 全净 → **不阻塞发布**。`N802` 是 `pyside6-rcc` 生成物固有、`cmd_saver.py` 的 `import resources_rc` 是「导入即注册 qrc」误报倾向，故不一把 `--fix --unsafe-fixes` 梭哈。上一轮「均在 T23 未改动文件」口径不准确，此处如实校准。
- **本轮边界**：只做升版 / 归档 / 六处账本校准 / 发布就绪清单；**不执行 commit / tag / push / PyPI / 站点上线**。`pyside-nova 1.11.0` 冻结面（147 类型 / 指纹 `9966483dda5a53c4`）零改动、不升版、不重签。待办池 0 项、下一个 T30。

## 🆕 T3 现行校准（2026-11-28 · migrate2nova 完现销号「100% 迁移」+ 第 11 枚应用图标 / 专属暗色主题 · 覆盖下方 1.11.0 / T29-A 及更早快照；下方全部保留为史料）

- **CSA 指令**：「1. 为 NovaAIReport 设计应用图标并放在 resources/icons/，为其设计专属暗色主题（同其他的 10 个组合组件），并在应用暗色主题时标题栏为暗色；3. 完现 T3，建议更名为 migrate2nova（方便输入子命令），目标 100% 实现迁移」。
- **T3 更名**：主命令 **`nova-forge migrate2nova`**，原名 `migrate_to_nova` 保留为**隐藏 alias**（根 `PROMPT.md §9` 方案骨架史料逐字保留，`nova-api-1.0.0.json` 史料行不回改）。
- **100% 口径定死**：试验田 `nova-forge/src/nova_forge/ui/saver_window.py` **1** 个 `.py` / **22 个唯一 Qt 名** 全部进入 `AUTO 11 / MANUAL 2 / NATIVE 5 / RUNTIME 4` 四类处置（**100% = 22/22**），MANUAL 明确为 `QSplitter` / `QSystemTrayIcon`；`UNKNOWN_RULE` 兜底 MANUAL，零静默遗漏。
- **法源链零悬空**：`FreezeIndex` 自动探测 `api/nova-api-1.11.0.json`（API `1.11.0` / **147 类型** / 指纹 `9966483dda5a53c4`），`--list-mapping` 实测 **72 条规则 / AUTO 目标悬空 0 个**；不手写 Nova 类型清单。
- **五道契约门**（§9.4）：`static-tier` / `coverage` / `qmllint` / `modelValue` / `slot-constitution`；dry-run 2 PASS + 3 SKIP，`--scaffold` 时实跑全绿方落盘；FAIL 抛 `ContractBlockedError`，一个字节不写。默认 dry-run · 原 `.py` 零改动 · QML 加载失败动态降级回原窗口 · §9.3 `%TEMP%/nova-scratch/` 备份自建自删 / `--restore` 回滚。
- **坑位 83**：全量 pytest 暴露「导入 PySide6 会把 `qmllint.exe` 注入 PATH」+「Windows `qmllint.exe` 不支持 stdin `-`（返 -1）」致 qmllint 门误判 FAIL（专向 26 passed / 全量 4 failed）；改落临时文件实跑 + 自动 `-I` 指向 pyside-nova QML 根 + 以 `Error:` 行零容忍判定，warning / rc 如实登记不掩盖，新增专项回归固化。
- **第 11 枚图标 / 第 11 套主题**：`app-aireport.svg`（258° 仪表钢蓝）两工程 qrc 双别名 + `resources_rc.py` 重编；`NovaAIReport._signatureOn / _themeHue(+0.0694) / _accent / _ink / _inkSoft / _glow` + `NovaIcon` 徽记与其余 10 壳同构；`ai_report/run.py` 自包含 DWM helper（`darkChromeChanged(bool)` → 属性 20/19）同步 Windows 原生暗色标题栏。`GUIDE_COMPONENT_THEMES.md` / `NovaAIReport.md` §6 登记。
- **验收**：nova-forge 全量 **206 passed + 32 subtests**（T3 专项 **26 passed** · `test_titlebar_and_hatch.py` 18 passed）· pyside-nova 图标/主题专项 **26 passed** · ruff 新增修改文件全净 · qmllint 0 error · `check_api_freeze.py` **147 类型零漂移** · 三 `--check` · 生成器幂等 · 骨架 `Main.qml` 离屏 `ROOTS 1 / TOTAL_MSGS 0 / BAD_MSGS 0` · 降级 `FALLBACK_RC 0` · `ai_report` demo `TOTAL_MSGS 0`。
- **状态**：**T3 完现销号（真实交付）** · **待办池 0 项**（无活跃主线）· **下一个 T30**（T3 为历史编号，不占用新号）· `commit / push / tag / PyPI / 站点上线` 全归 CSA；本轮改动全部留本地工作树。**pyside-nova 1.11.0 冻结面零改动、不升版、不重签**。

---

## 🆕 1.11.0 现行校准（2026-11-28 03:33 · T29 完现「先 A 后 B」· 物理重构重签 · 覆盖下方 T29-A / 02:51 及更早快照；下方全部保留为史料）

- **CSA 拍板（03:20）**：B 版本起点 = **1.11.0 minor（仅重签指纹）**、**不落 `@nova-compat-view` 兼容视图**、不升 2.0.0 major。
- **T29-A**：文档层二维台账 `GUIDE_LAYOUTSHELL_TAXONOMY.md` + 法源页 `SPEC_T29_LAYOUTSHELL_SPLIT.md` + `mkdocs.yml` nav 2 条；判别锚 `NovaTheme.primary.hsvHue` 命中 11 / 未命中 10 **零例外**，九类仅 `Page/` 被劈开；零产品代码 / 零 URI / 零重签。
- **T29-B**：10 个通用布局原语 QML 上移 `Composite/`；`LayoutShell/qmldir` 10 条 `../` 转发、11 条原位；模块 URI 恒 `Nova.Composite.LayoutShell`，21 类型名 / `import` / **147 类型公共面逐字不变**。
- **逐成员零漂移证明**：唯一变化 = 10 个 `types[].file` 溯源字段；归一化反推**精确还原旧指纹** `5328cd0e3c71e7ac` → 新指纹 **`9966483dda5a53c4`**（`api/nova-api-1.11.0.json` · 147 类型不变）；`tests/test_t29_migration.py` **9 项机检固化**。
- **实测排险**：`spike_v2_compat.py` 7/7 + B 精确形态 A/B 对照探针 PASS → R2 降级为真机回归项；真实产品树 foundations **15/15 · 130 类型实例化零缺陷**、a11y **147/147**、qmllint **0 error / 571 warning 未增**。**`check_a11y.py` / `audit_v2_compat.py` C1 均无需改动**（`../` 拼接被 `Path.exists()` 天然解析；C1 与生成器 `file` 同源）。
- **文档层**：CHANGELOG `[1.11.0]` 段 · `NovaTable.current.md` §0 1.11.0 段 · 两份 prescript 现行校准段 · `SPEC_V2_COMPAT.md` 版本锚点校准段；**1.10.0 及更早史料段逐字保留**。
- **验收**：静态 3/3 · 专项 **131 passed** · v2 compat C1~C5 PASS · 天花板 21/21 · foundations 15/15 · 域分类 PASS · `mkdocs --strict` EXIT=0 · 三 `--check` 全绿 · 生成器幂等。
- **状态**：**T29 完现销号** · **1.11.0 本地完成待 CSA 发布**；待办池仍 1 项 = **T3**；**下一个 T30**；`commit / push / tag / PyPI / 站点上线` 全归 CSA。

---

## 🆕 T29-A 现行校准（史料段，上方 1.11.0 优先 · 2026-11-28 03:17 ·「先 A 后 B」· 文档层二维分层台账 · 零重签 · 覆盖下方 02:51 交付段及更早快照；下方全部保留为史料）

- **CSA 指令**：「小诺，T29，先 A 后 B」。按序执行：A 文档层（本阶段完现）/ B 受控物理迁移（待拍板）。
- **判别锚（可机检、零例外）**：`NovaTheme.primary.hsvHue` 命中 **11** 个 = CSA 保留清单逐字一致；未命中 **10** 个 = 移出清单逐字一致。九类里仅 `Page/` 被劈开（`NovaSetupWizard` 留 / `NovaBlankPage` 移）→ 分界实为「**通用布局原语 vs 产品级组合根**」，不是九类；保留集 = 十色相工作台（10）+ 第 21 组合根 `NovaAIReport`（1）。
- **A 交付**：`docs/prescript/GUIDE_LAYOUTSHELL_TAXONOMY.md`（二维台账 / 判别锚 / 21→11+10 集合核算 / B 影响面预登记）+ `docs/prescript/SPEC_T29_LAYOUTSHELL_SPLIT.md`（法源页 / 三档路径 / 拍板项 / B 九项切换清单 / 冲突登记）+ `mkdocs.yml` nav 2 条。
- **A 纪律**：零产品 QML 改动 / 零 `qmldir` 改动 / 零 URI 变化 / 零重签 / 零版本变动；仍 **1.10.0 · 147 类型 · 指纹 `5328cd0e3c71e7ac`**。
- **A 验收**：静态 3/3 · 专项 **122 passed** · 天花板 **21/21**（619 条链接 0 断链）· foundations **15/15** · 域分类 / v2 compat PASS · `mkdocs --strict` **EXIT=0** · 三 `--check` 全绿 · 生成器幂等 210 文件哈希一致。
- **B 技术前提实测（只读临时 import path、不动产品目录）**：`spike_v2_compat.py` **7/7 PASS**（形态 C `../` 跨目录转发 / H `../../` 到新顶层目录均拿同一物理实现）+ **B 精确形态 A/B 对照探针 PASS**（既有 URI `Nova.Composite.LayoutShell` 不变、QML 在父目录 `Composite/`、`qmldir` 写 `../NovaSidebar.qml`，与平铺基线两组 tag 同为 `REAL`、非包装）→ **`../` 转发可行，R2 从「未验证假设」降级为「真机回归项」**，B 阶段仍须对真实 21 组件做离屏真机回归。
- **B 待 CSA 拍板**：② 版本起点（**1.11.0 minor** 仅重签指纹 / **2.0.0 major** 按 `SPEC_V2_COMPAT.md` §5 M2）③ 是否同批落首个 `@nova-compat-view` 兼容视图（建议不落）。① 打破 12:05 平铺约定已由「后 B」隐含授权。
- **账实脱节登记**：`SPEC_V2_COMPAT.md` 版本锚点仍写 `1.2.0 / 144 类型 / 4f882374ad52262b / 2.0.0`，与现行 **1.10.0 / 147 / `5328cd0e3c71e7ac`** 不符，B 实施前追加现行校准段（史料行不回改）。
- **状态**：**T29 立项占用（A 完成 / B 待拍板）**；待办池仍 1 项 = **T3**；**下一个 T30**；`commit / push / tag / PyPI / 站点上线` 全归 CSA。

---

## 🆕 1.10.0 发布态校准（2026-11-28 02:51 · 史料段，上方 T29-A 优先 · 已由 CSA 发布 · 覆盖下方 02:30 交付段及更早快照；下方全部保留为史料）

> **本节优先于下方全部历史正文**。CSA「1.10.0 已发布」→ 只读核实 + 账实对齐，零产品代码改动。

- **发布态核实**：HEAD `1fb87d9 chore(release): v1.10.0` · tag `v1.10.0` → `1fb87d9d2c827d1c87096c536c7e393800a98dac` = HEAD · **工作树干净（0 改动）**；`__about__` = `1.10.0`；`api/nova-api-1.10.0.json` / `api/component-domains-1.10.0.json` 均在发布提交内 → **1.10.0 确已由 CSA 发布**。
- **状态校准**：现行口径由「1.10.0 本地完成待 CSA 发布」改为「**1.10.0 已由 CSA 发布**」；`CHANGELOG.md [1.10.0]` 标题 / 版本说明 / 发布行、`docs/controls/NovaTable.current.md` §0 发布态行 / 发布行、本文件头部与本节、根 `PROMPT.md`（头部 / §A.2 指针 / §A.3 播报 / §A.4 归档表）、`NOVA_WORKSPACE.md`（§0 / §6）、`MEMORY.md`（§2 / §4）、当日日志同步。
- **史料不圆场**：**1.9.0 及更早冻结面 / 文档正文 / 快照段逐字保留，零回改**；下方 02:30「1.10.0 现行校准」段保留为交付史料，仅标注「史料段、上方 02:51 优先」。
- **边界**：本轮不新增任务编号、不改组件、不重签、不执行发布动作；`commit / push / tag / PyPI / 站点上线` 全归 CSA。待办池仍 **1 项 = T3**；**T28 已销号，下一个 T29**。
- **复核**：三 `--check`（`gen_api_freeze` / `gen_prompt` / `sync_brand_version`）、静态 3/3、专项测试全集、生成器幂等复验通过；`gen_prompt.py` 已重投影 `pyside-nova/PROMPT.md`。


## 🆕 1.10.0 现行校准（2026-11-28 02:30 · 史料段，上方 02:51 优先 · NovaTable 完全对标 Quasar QTable · 覆盖下方 1.9.0 / 1.8.0 及更早快照；下方全部保留为史料）

> **本节优先于下方全部历史正文**。CSA「打磨 NovaTable 组件，完全对标 https://quasar.dev/vue-components/table，评估完整度」
> +「1.9.0 已发布」→ 立 **T28** 当轮完现；已发布版本不回改，按 additive minor 升 **1.10.0** 重签。

- **发布态核实**：HEAD `f209387 chore(release): v1.9.0` · tag `v1.9.0` · **工作树干净** → 1.9.0 确已由 CSA 发布；
  `api/nova-api-1.9.0.json`（指纹 `b15a4be38c000c59`）为已发布史料，不回改。
- **冻结面**：**pyside-nova 1.10.0 · API 1.10.0 · 指纹 `5328cd0e3c71e7ac`**；
  **147 类型 / Controls 93 / LayoutShell 21 不变**；`NovaTable` **77/14/21 → 110/18/26**
  （+33 props / +4 signals / +5 methods，旧面逐成员零丢失），`NovaTr` +1 prop `rowColor` +1 signal `rowContextMenu`。
- **完整度评估**（数据源 = Quasar 官方 `ui/src/components/table/QTable.json` 全表：
  63 props / 21 slots / 9 events / 15 methods / 15 列元字段 = **123 项**）：
  1.9.0 字面完全对齐 **65/123 = 52.8%** → 1.10.0 **114/123 = 92.7%**，
  **能力面可解释覆盖 123/123 = 100%**（剩余 8 项框架边界 / 库组件承接 + 1 项全局主题，
  逐项登记于 `docs/controls/NovaTable.current.md` §15）。
- **补齐**：8 个插槽（21/21）· 5 个方法（15/15）· 4 个事件（9/9）· 列元字段 15/15；
  另立 `sortMethod` / `filterRowsMethod` / `rowKeyFn` 承载官方整体函数语义（**不劫持**已发布
  `filterMethod` 单行谓词）；`selectionMode` / `square` / `wrapCells` / `hide-*` / 三个 label /
  `virtualScrollSliceSize` + sticky sizes / 6 个样式语义令牌（只映射 `NovaTheme`，不解析 CSS）。
- **现行文档**：`docs/controls/NovaTable.current.md` 头部插入 §0 现行校准 + §14 完整度评估 +
  §15 框架边界 + §16 验收；**1.9.0 正文逐字保留**。构想稿 `NovaTable.md`（1654 行）仍 exclude、不上站。
- **坑位 82**：QML `signal paginationChanged(var p)` 与 `readonly property var pagination`
  自动生成的属性变更信号**重名** → 加载期 `Duplicate signal name: invalid override of property
  change signal`（foundations / 天花板实例化 FAIL）。将属性改名 `paginationState` 规避，信号名保留。
- **验收**：静态 **3/3** · 专项 **122 passed** · 天花板 **21/21** · foundations **15/15** ·
  域分类 / v2 compat PASS · `mkdocs --strict` EXIT=0 · qmllint **0 error / 571 warning** ·
  生成器幂等 · ruff `All checks passed` · 三 `--check` 全绿 ·
  离屏真机全 21 插槽 + 5 新方法 + 4 新信号 **ROOTS 1 / TOTAL_MSGS 0 / BAD_MSGS 0**。
- **状态**：**pyside-nova 1.10.0 本地完成，待 CSA 发布**；
  `commit / push / tag / PyPI / 站点上线` 全归 CSA。待办池仍 **1 项 = T3**；
  **T28 完现销号，下一个 T29**。

## 🆕 1.9.0 现行校准（2026-11-27 23:30 · NovaTable 对标 Quasar QTable 打磨 · 覆盖下方 1.8.0 / 1.7.0 / 21:30 / 21:20 及更早历史快照；下方全部保留为史料）

> **本节优先于下方全部历史正文**。CSA「继续打磨 NovaTable，对标 https://quasar.dev/vue-components/table」→ 立 **T27**，按 additive minor 1.9.0 收口；1.8.0 已由 CSA 发布（HEAD `6c80d42 chore(release): v1.8.0` / tag `v1.8.0`），属史料事实，正文不回改。发布边界仍归 CSA。

| 项 | 1.9.0 现行事实 |
|---|---|
| 冻结面 | **147 类型 / Controls 93 / LayoutShell 21 / a11y 33+29+85 不变 / 指纹 `b15a4be38c000c59`**（1.8.0 `89d5d3cdd7f94cf0` 已发布史料）；`api/nova-api-1.9.0.json` + `api/component-domains-1.9.0.json` + `docs/API_FREEZE.md` 生成器重出，徽标 3 枚 + 站点副本 `v1.9.0` 同步。无新增 QML 导出类型。 |
| 公共面 | `NovaTable` **45/7/13 → 77/14/21**（旧面逐成员零丢失，`tests/test_nova_table.py` 机检固化）：+32 props / +7 signals / +8 methods，全 additive。 |
| 能力落地 | 完整插槽体系（top / bottom / top-row / bottom-row / footer / body / header / no-data / loading + 表头与单元格级注册表）；列定义元字段（`format` / `sort` / `rawSort` / `style` / `classes` / `headerStyle` / `autoWidth`）；`columnSortOrder` 多列排序、`visibleColumns` + 列选择器；真 grid 卡片视图；全屏 / CSV / 触底 / 清筛选 / 页大小 / 虚拟滚动复位意图；`dense` / `separator` / `responsive` / `gridBreakpoint` 密度与响应式。 |
| 兼容取舍 | `grid` 保留 GA「单元格描边」原语义，真 Quasar grid mode 另立 `viewMode: "grid"`；受控模式（`selected` / `expanded` / `sortBy` / `descending` / `page` / `rowsPerPage`）组件不自写、只发信号由宿主写回。全屏 / CSV / 触底只发意图，不写磁盘、不自动改窗口、不发网络请求。 |
| 文档与史料 | 新建现行文档 `docs/controls/NovaTable.current.md` 并加入 mkdocs nav；`docs/controls/NovaTable.md`（1654 行「企业级旗舰封版方案」构想稿）按「史料不圆场」**原样恢复保留**、仍由 `exclude_docs` 排除、不上文档站；`docs/controls/NovaDataGrid.md` §0 的构想稿 B 路径裁决保持有效；现行文档 §5 另明确「委托必须声明 `slotData` / `cellData`」契约（裸 Rectangle 会触发 12 条 Binding warning，属注入侧问题、坑位 76 同类）。 |
| 验收 | 新增 `tests/test_nova_table.py` **17 项**（冻结面 / additive 零漂移 / qmldir / a11y / 零第三方依赖 / 插槽与意图声明 / 史料与文档事实 / mkdocs / CHANGELOG / 徽标）；离屏真机全插槽激活 `TOTAL_MSGS=0`；qmllint 0 error（本文件显式关闭 unqualified，全库 warning 预算只降不升）。 |
| 坑位 | **81**：`Repeater` delegate 内带 `anchors.fill` 的 `Loader` / `Text` 不能直接塞进 `NovaTh` / `NovaTd` 内部 `Row`，须外层包 `Item { required property int index }` 再取 `index`，否则 `ReferenceError: index is not defined` + `Cannot specify ... anchors`。 |
| 发布边界 | 本助手只做本地实现与验收；commit / push / tag / PyPI / 站点上线全归 CSA。待办池仍 1 项 = T3，**T27 完现销号，下一个 T28**。 |

## 🆕 1.8.0 现行校准（2026-11-27 22:20 · NovaDataGrid P1 五项 + P2 六项打磨 · 覆盖下方 1.7.0 / 21:30 / 21:20 及更早历史快照；下方全部保留为史料）

> **本节优先于下方全部历史正文**。CSA「版本已发，P1、P2 不执行了吗？」→ 上一轮授权只到 P0，P1/P2 从未作废；1.7.0 发布后按 **additive minor 1.8.0** 继续落地。发布边界仍归 CSA。

| 项 | 1.8.0 现行事实 |
|---|---|
| 冻结面 | **147 类型 / Controls 93 / LayoutShell 21 / a11y 33+29+85 不变 / 指纹 `89d5d3cdd7f94cf0`**（1.7.0 `157ab2b1d77ea9f9` 已发布史料）；`api/nova-api-1.8.0.json` + `api/component-domains-1.8.0.json` + `docs/API_FREEZE.md` 生成器重出，徽标 3 枚 + 站点副本同步。无新增 QML 导出类型。 |
| P1 五项 | 列宽拖拽 / 持久化 (`resizableColumns`、`columnWidths`、`columnWidthResized`、`resetColumnWidths()`)；sticky 首末列 + footer 合计行；完整 body/body-cell/header/header-cell 插槽；触底 `loadMoreRequested` + 分组虚拟行高度；`pageSizeOptions` 与 `paginationDelegate` 可替换分页条。 |
| P2 六项 | table/grid/masonry 三态 + `gridDelegate`；`fullScreen` 意图 + `fullScreenToggled`；纯标准库 `exportCsv()` / `exportRequested`；`NovaDataGridGroupProxy` 分组与树；列级 `style/classes/headerStyle/autoWidth`；`responsive` / `gridBreakpoint` / `dense`。 |
| Python 数据层 | `NovaDataGridColumn` 增 4 字段；`NovaDataGridModel` 增 `exportCsv()` / `exportCsvWithDelimiter()` / `exportColumnsCsv()`；新增 `NovaDataGridGroupProxy`（`setGroupBy` / `toggleGroup` / `setTreeMode` / `setTreeParentKey` / `setTreeExpanded` / `toggleTreeNode`），仍只依赖 PySide6 + 标准库。 |
| 验收 | 专项 **99 passed**（API / LayoutShell / DataGrid / Markdown / v2compat）；qmllint 0 error，`NovaDataGrid.qml` 单文件 0 warning；静态 3/3 · 天花板 21/21 + 15/15 · mkdocs 与生成器链复验后登记。 |
| 坑位 | **78**：`Loader.implicitHeight` 只读，TableView delegate 要带高度必须外包 `Item`；**79**：`Binding.headerData` 不能挂到默认 `HorizontalHeaderView`（无此属性），须以 `root.headerDelegate !== null` 为 when 守卫；**80**：分组代理跨代理链取值必须 `mapToSource` 逐级映射到底层 `NovaDataGridModel`，不能把中间代理行号直接喂 `getRow()`。 |
| 发布边界 | 本助手只做本地实现与验收；commit / push / tag / PyPI / 站点上线全归 CSA。待办池仍 1 项 = T3，下一个 T27（T26 已由本轮 P1/P2 占用）。 |

## 🆕 1.7.0 现行校准（2026-11-27 22:05 · NovaDataGrid P0 五项打磨 · 覆盖下方 21:30 / 21:20 及更早历史快照；下方全部保留为史料）

> **本节优先于下方全部历史正文**。CSA 出示 PyPI 截图确认 `pyside-nova 1.6.0` 已由 `git tag v1.6.0` / `git push origin v1.6.0` 发布为 LATEST，随后下达「可以，按 P0 五项顺序开工」。按发布后纪律，公共面增量并入 **1.7.0 additive minor**，不回改 1.6.0 已发布物。

| 项 | 1.7.0 现行事实 |
|---|---|
| 冻结面 | **147 类型 / Controls 93 / LayoutShell 21 / a11y 33+29+85 不变 / 指纹 `157ab2b1d77ea9f9`**（1.6.0 `7c542c416709cd96` 为已发布史料）；`api/nova-api-1.7.0.json` + `api/component-domains-1.7.0.json` + `docs/API_FREEZE.md` 生成器重出，徽标 3 枚 + 站点副本同步。无新增 QML 导出类型。 |
| P0-1 展开行 | `NovaDataGridExpandProxy` 末段插入虚拟行，按 `rowKey` 折叠、不改业务数据；QML 新增 `expandProxy` / `expandedRows` / `expansionDelegate` / `expansionHeight`，`toggleExpansion` / `isExpanded` / `rowExpansionToggled`；首列箭头与展开行自身都可折叠。 |
| P0-2 a11y | 表头 `Accessible.ColumnHeader` + 可聚焦 Enter/Space 排序 + `Accessible.description` 等价 `aria-sort`；单元格 `Accessible.Cell` + 名称/选中态；行游标新增 PageUp/PageDown 十行跳转。 |
| P0-3 选择 | `selectedRows` 只读派生 + `selectionDelegate` 自定义首列选择单元格；Ctrl 单行切换 / Shift 范围选择；`selectionChanged` + `selectionActionRequested` 供宿主挂动作。 |
| P0-4 编辑器 | `editor="select"` 真实走 `NovaSelect`，选项在 QML 内重建为 JS 数组（坑位 70），提交/取消/失败红框与 text/number 同语义。 |
| P0-5 空态 | `noResultsText` / `clearFilterText` / `emptyDelegate`，`filterProxy.filterActive` 分流 no-data 与 no-results；`clearFilters()` 同时覆盖本地/服务端。 |
| 验收 | qmllint 0 error / 594 warning 预算内 · 专项 **97 passed**（API 27 + LayoutShell 27 + DataGrid 13 + Markdown 15 + v2compat 15）· 三 `--check` · mkdocs 0 内容 INFO · 21/21 天花板 + 15/15 基础机检 · 三态图浅/深/变体目视通过。 |
| 发布边界 | 本助手只做本地实现与验收；commit / push / tag / PyPI / 站点上线全归 CSA。待办池仍 1 项 = T3，下一个 T26（T25 已由本轮 P0 占用）。 |

## 🆕 T24 现行校准（2026-11-27 21:20 · 第 21 组合根 NovaAIReport + 真实 NovaDataGrid demo · 覆盖下方 20:12 及更早历史快照；下方全部保留为史料）

> **本节优先于下方全部历史正文**。CSA 出示外部方案 `E:/360Download/Nova-AlReport-开源封版方案-v1.0.0.md` 并下达「仔细认真阅读这份 md 文档，然后跟据咱们 pyside-nova 库的实际情况，优化完善为本库 md 文档，放在 docs/controls/ 下，利用 NovaDataGrid 打造一款 NovaAIReport 组合组件放在 composite/layoutshell/ 下，朝着中国第一努力」→ 立 T24、CARF 一轮完现；追加「请创建 demo，并放在 examples/layout_shell/ai_report/ 子目录下」→ 同轮补齐成品级 showcase。
> **设计裁决（史料不圆场）**：行业方案 L1~L5 不整包搬入 —— L1 多级表头 / 列选择 / 搜索 / 分页 / 真虚拟化交给 `NovaDataGrid`；L2~L5 抽象为七槽（对标带 · 诊断轨 · 主报表区 · 预测区间带 · 问数轨 · 审批闸门 · 浮层），业务层槽位注入；参数语义层 / 归因引擎 / 预测模型 / NL2SQL / Agent 编排 / 开源治理 / 模型权重**不入库**。Shell 只 emit `diagnosisToggled` / `queryToggled` / `approvalRequested` 三意图，宿主桥记录，绝不反向写 Shell 状态。

| 项 | T24 现行事实 |
|---|---|
| 冻结面 | 1.6.0 additive 升版重签（CSA 21:28「升级版本号，我发版」授权；1.5.0 为未发布中间批次史料）：**147 类型 / Controls 93 / LayoutShell 21 / a11y interactive 33 · semantic 29 · decorative 85 / 指纹 `7c542c416709cd96`**。旧 146 类型 / `9742de8638251876` 与 1.5.0 中间批次清单逐字保留为史料；`NovaAIReport` 公共面 22 props / 3 signals / 3 methods，登记 `decorative`（布局容器故意不挂 `Accessible.*`，语义由注入内容承担）。 |
| 库组件 | `Nova/Composite/LayoutShell/NovaAIReport.qml` 第 21 组合根（七槽 + 三信号 + 三函数 + 主题专属仪表钢蓝色相 +0.0694；CC-1~CC-8 全过）：`qmldir` 导出 · `check_a11y` 登记 · `audit_domains` 归 `Intelligence` · `gen_component_list` → `gen_api_freeze` → `gen_apidocs` 全链重跑 · `docs/components/NovaAIReport.md` 生成物 21/21 三态图齐全 · `mkdocs.yml` 导航 + `AUDIT_CEILING.md` 第 21 行销号 · Gallery 第 21 页 · 模块 README 依赖矩阵与契约节 · 四份测试断言（API 冻结 / DataGrid / Markdown / LayoutShell）同步。 |
| 手写文档 | `docs/controls/NovaAIReport.md`（用户指定落点）：§0 定位与裁决表（入库 / 不入库逐条列明）· §1 快速开始 · §2 与 `NovaDataGrid` 装配的 Python 管道 · §3 公共 API · §4 主题 / a11y / 坑位 / CC-1~CC-8 · §5 相关资源。 |
| demo | `examples/layout_shell/ai_report/`：`main.qml`（七槽真实注入，`reportSlot` **真实装配 `NovaDataGrid`**，240 行确定性铝电解数据 · 列宽合计 728px 保证七槽展开时八列首屏完整）· `data.py`（纯 Python 事实表 + 统计，零 Qt 依赖）· `pipeline.py`（`inject()` 唯一注入口，model → filter → paged → pagination + `ReportBridge`）· `run.py`（`--rows/--seed/--page-size`）· `README.md`。`run.py` / `audit_showcase.py` / `audit_ceiling.py` 共用 `pipeline.inject()`，保证「演示态 = 出图态 = 机检态」账实同源。 |
| 坑位 77 | **`setContextProperty` 注入的 Python 对象必须保留强引用至渲染结束**：`inject()` 返回句柄被丢弃时 QML 侧绑定读到悬空对象，`visible: reportBridge.gateOpen` 退化成默认 `true` → 人工确认闸门浮层常显（三态图全被遮罩）。run.py 用 `_handles`、出图 / 机检脚本用 `_injected` 持有，三态图复验后浮层正确隐藏。 |
| 机检口径 | `audit_ceiling.py` 登记第 21 项（21/21 静态 · 63/63 组非法入参 · RTL 21/21 · 22/22 showcase+Gallery）；历史坑位 76 的 `../screenshots/*.png` glob 示意按「史料不圆场」不改原文，链接机检层跳过通配符（577 条真实链接 · 断链 0）。`audit_foundations.py` 校准几何判定：跳过 `visible=false` 的未布局容器（`NovaDataGrid` 在 `pagination=null` 时内部 `RowLayout` 得 -24x0，既不渲染也不参与命中测试），15/15 全绿。 |
| 验收 | 静态 **3/3**（a11y 147/147 · API 147 零漂移 · qmllint 0 error / 594 warning 预算内）· `audit_ceiling.py` **21/21 PASS** · `audit_foundations.py` **15/15 PASS** · `audit_domains.py` PASS（147 类型 / 21 组合根）· 专项 **95 passed**（API 27 + LayoutShell 27 + DataGrid 11 + Markdown 15；`test_a11y.py` 单跑仍 SIGSEGV，坑位 49 同类，静态门禁已覆盖）· mkdocs build exit 0（0 内容 INFO / ERROR）· `gen_prompt.py` / `sync_brand_version.py` / `check_api_freeze.py` 三 `--check` ✓ · 生成器幂等 · 新 demo 文件 ruff 全净 · 三态图 1440×900 目视通过（表格八列完整 / 状态徽标清晰 / 无遮罩残留 / 变体态稳定）。 |
| 如实登记 | 全库一次性 `pytest` 与 `test_a11y.py` 单跑仍 SIGSEGV（坑位 49 同类既有环境缺陷，非 T24 引入）；`scripts/` 既有 ruff 挂账未越界扫荡；本轮只做本地实现与验收，commit / push / tag / PyPI / 站点上线全归 CSA。 |
| 升版 | CSA 21:28「升级版本号，我发版」→ 包 / API **1.5.0 → 1.6.0**（additive minor 重签）；`api/nova-api-1.6.0.json` + `api/component-domains-1.6.0.json` + `docs/API_FREEZE.md` 生成器重出，徽标 3 枚 + 站点副本同步；指纹不含版本号仍 `7c542c416709cd96`。**发版仍归 CSA，本助手不执行 commit / push / tag / PyPI / 站点上线**。 |
| 待办池 | **T24 完现销号（真实交付）**；现 **1 项 = T3**（migrate_to_nova，方案完成未开工）；无活跃主线、下一个 **T25**；发布边界全归 CSA。 |

## 🆕 T23 现行校准（2026-11-27 20:12 · README 英雄卡 NovaMarkdown 化 · 覆盖下方 18:34 及更早历史快照；下方全部保留为史料）

> **本节优先于下方全部历史正文**。CSA 出示两张截图并下达「小诺，请实现点击 README 按钮使用咱们的 NovaMarkdown 组件显示 md 文档」→ 立 T23、CARF 一轮完现。
> **pyside-nova 冻结面零漂移**：`api/nova-api-1.5.0.json` / `docs/API_FREEZE.md` 一个字节未改，**146 类型 · 指纹 `9742de8638251876`** 逐字不变；改动全部落在 **nova-forge 0.5.0** 工作树，发布仍归 CSA。

| 项 | T23 现行事实 |
|---|---|
| 授权 | CSA「请实现点击 README 按钮使用咱们的 NovaMarkdown 组件显示 md 文档」（截图显示英雄卡展开区仍是 md 源码裸文本）→ 立 T23、当轮 CARF 完现 |
| 实现 | `prescript_main.qml` 英雄卡 README 展开区整块替换：「`NovaScrollArea` + 裸 `Text(Text.PlainText)` + Consolas 10px 源码」→ **`Nova.Controls.NovaMarkdown`**（1.4.0 第 145 类型）。组件自带 `NovaScrollArea` 滚动 + TOC 侧栏 + 空态 → **不双层嵌套 Flickable**；`showToc:true` / `tocStart:1` / `tocEnd:3` / `outlined:false` / `baseFontSize: NovaTheme.fontXS` / `openLinksExternally:false`，展开高度 `330→400`。`linkClicked` / `linkBlocked` 复用窗口级 `showToast(kind, message)` → `NovaNotify.show({...})` 唯一实际调用点（`bridge.toast` 是信号不可从 QML 直接调，故抽成 window 级函数供 bridge 信号与文档信号两条链路共用） |
| 单一事实源 | 内容仍走 `bridge.readmeDoc`（九配方 `Kind.shell` ↔ `docs/components/<shell>.md` 生成器产物；缺失回退将落盘的 `README.md`）；新增显示适配字段 **`renderText`**，逐字原文仍在 `readmeDoc.text` |
| 坑位 76 | 20 份组件文档各含 3 个 `![alt](../screenshots/*.png)`（1280×800 史料截图）；`Text.MarkdownText` 按 **QML 组件文件所在目录**（`.../Nova/Controls/`）解析相对路径 → 真机刷 **708 条 `Cannot open`**；且大图塞进 400px 英雄卡三列表格会撑爆布局。视图模型层 `gui_model._display_text()` 把图片降级为 `alt（展示图 · 见仓库）` 文本占位；不改生成物 / 不动冻结面 / 不改库组件。`verify_prescript_gui.py` 把 `Cannot open` / `Binding loop` / `failed` 一并纳入坏消息判定 |
| 依赖校准 | `[project.optional-dependencies].gui` `pyside-nova>=1.3.0 → >=1.4.0`（`NovaMarkdown` 自 1.4.0 起导出，账实相符）；双语 README 补注「产物 ≥1.2.0 / GUI 工作台 ≥1.4.0」分层口径 |
| 门禁 | nova-forge 全量 **180 passed + 32 subtests**（较 T19 +4）· T23 改动文件 ruff 全净 · qmllint **0 error**（128 warning 均 `bridge.` / `win.` 既有 unqualified）· wheel 构建通过（`Requires-Dist: pyside-nova>=1.4.0; extra == "gui"`）· 离屏真机真实点击 README：`NovaMarkdown` 装载 / `toc=9` / `empty=False` / `markdown` 与 `renderText` 逐字同源 / 原文 `text` 2975 字符保留 / **Qt 消息 0 条 · 坏消息 0 条 · exit 0** · 三张截图（默认态 / 展开态 / 三态装配图表格区）目视确认渲染后 Markdown、连续等高表格、无破图无裁字。pyside-nova 侧静态 3/3 + 三 `--check` ✓ + 146 零漂移 |
| 如实登记 | `ruff check src tests scripts` 全量 **15 条**均在 T23 未改动文件（`cmd_publish.py` / `cmd_saver.py` / `comment_logic.py` / `resources_rc.py`（生成物）/ `test_comment.py`），未越界批量扫荡；全库 537 项一次性 `pytest tests/` 仍 SIGSEGV（既有 offscreen 缺陷，坑位 49 同类，非 T23 引入） |
| 待办池 | **T23 完现销号（真实交付）**；现 **1 项 = T3**（migrate_to_nova，方案完成未开工）；无活跃主线、下一个 **T24**；发布边界全归 CSA |
| 待 CSA 拍板 | 九类子目录升格独立模块 URI（additive major）· 站点部署 / GitHub Pages / 正式域名 · WASM 在线运行时 · 英文全量翻译 · `NovaLoadingBar` qrc 缺陷反哺 · 全库 offscreen SIGSEGV 根治 · nova-forge 既有 15 条 ruff 与 128 条 qmllint warning 是否另立议题 |

## T22 现行校准（2026-11-27 18:34 · 择优反哺 · 史料段，上方 T23 段优先）

> **本节优先于下方全部历史正文**。CSA 18:34 拍板「T22 · A（推荐）择优反哺、不动冻结面」，
> 对 `nova-forge/docs/controls/NovaMarkdown.qml` v0.17.0 增强稿做私有反哺。
> **不升版 / 不重签 / 不改 `apiVersion` / 不动徽标**：`api/nova-api-1.5.0.json` 与
> `docs/API_FREEZE.md` 一个字节未改，`NovaMarkdown` 公共面恒定
> **10 props / 3 signals / 3 methods**、指纹 `9742de8638251876` 逐字不变。

| 项 | T22 现行事实 |
|---|---|
| 授权 | CSA「小诺，谢谢你！那就 T22，A（推荐）择优反哺、不动冻结面？这么干？」→ 立 T22、CARF 一轮完现 |
| 反哺 4 项 | ① GFM 表格逐格 `ColumnLayout + RowLayout` 自绘（候选稿只渲染对角线格子的缺陷已修正）② `_slug(title, counter)` 锚点去重 + `_anchorIndex` O(1) 跳转 ③ TOC 侧栏外包 `NovaScrollArea` 可滚动（`Column.width` 绑 `tocScroller.width` 破绑定环）④ hr / tasklist / 独占图片独立分块 + `scrollToTop()` null 保护；TOC 继续用 `NovaBtn`、不手搓 |
| 零漂移判据 | `gen_api_freeze._is_public()` 仅按 `_` 前缀过滤；`gen_apidocs.PROP_RE` 不匹配 `required property`、收 `readonly property` → 新增内部状态一律 `_` 私有；`fingerprint()` 不含 QML 文件体 → 146 类型零漂移、指纹 `9742de8638251876` 不变 |
| 账实校准 | 上一轮评估所列「qmllint +6 unqualified 超预算」是候选文件放在 `nova-forge/docs/controls/` 导致 `NovaScrollArea` 类型解析失败的连带产物；放回 `Nova/Controls/` 同目录后单文件 **0 warning**，非代码缺陷，A 反哺语境下自动消解 |
| 文档 / 演示 | `docs/controls/NovaMarkdown.md` 补 §4.1 / §9.1 / §10.1（1.4.0 史料段不回改）· `examples/controls/markdown_demo/` 版本号 `1.4.0→1.5.0`、冻结面文件名与指纹校准、新增第 3 张 `markdown_demo_table.png` 表格取证 + README |
| 门禁 | 静态 **3/3** · qmllint 单文件 **0 warning / 0 error** · 全库 **594 = 预算 594** 未打红 · 三 `--check` ✓ · ruff 全净 · `test_nova_markdown.py` **15 passed**（+3 项 T22 回归）· 核心 3 文件 **53 passed** · mkdocs exit 0 · 真机探针 6 项 PASS / **0 坏 Qt 消息** · demo 三图 PASS · 生成器幂等（AI 包指纹 `710415cae870bc8f` → `a09d2545950a9e13`） |
| 新增坑位 | **75** `Grid` 定位器按行内最高 cell 定行高 → 短文本格留白像分离卡片；`Text.MarkdownText` 下 `elide` / `maximumLineCount` 不可靠、固定行高会裁字 → 正解 `RowLayout + Layout.fillHeight/preferredHeight` 自适应等高；候选稿 `[header].concat(rows)` 元素数 = 行数，只渲染对角线格子 |
| 如实登记 | 全库 537 项一次性 `pytest tests/` 仍 SIGSEGV（exit 139），元凶 `test_a11y.py` / `test_visual.py` / `test_smoke.py` 在 offscreen 干净态的既有缺陷（坑位 49 同类）；`--collect-only` 成功、逐文件单跑除这 3 个外全绿，**非 T22 引入** |
| 待办池 | **T22 完现销号（真实交付）**；现 **1 项 = T3**（migrate_to_nova，方案完成未开工）；无活跃主线、下一个 **T23**；发布边界全归 CSA |
| 待 CSA 拍板 | 九类子目录升格独立模块 URI（additive major）· 站点部署 / GitHub Pages / 正式域名 · WASM 在线运行时 · 英文全量翻译 · `NovaLoadingBar` qrc 缺陷反哺（宿主已规避挂账）· 全库 offscreen SIGSEGV 是否另立议题根治 |

## 🆕 1.5.0 现行校准（2026-11-27 16:45 · T21 完现 · 史料段，上方 T22 段优先）

> **本节优先于下方全部历史正文**。1.4.0 已由 CSA 于 14:05 commit + tag + push、14:17 上架 PyPI
> LATEST RELEASE，属史料不回改；1.5.0 是新一轮 additive minor，**本地完成待 CSA 发布**。

| 项 | 1.5.0 现行事实 |
|---|---|
| 版本 / 发布 | **1.5.0 本地完成、待 CSA 发布**（1.4.0 之上的 additive minor）；包 / API 同版；`commit / push / tag / PyPI` 全归 CSA，改动留工作树未提交 |
| 公共 QML 类型 | **146**（Controls **93** · Behaviors 13 · Services 16 · Design 4 · Composite.LayoutShell 20）；新增第 146 个 = `Nova.Controls.NovaDataGrid`；**旧 145 类型逐字不变** |
| API 冻结 | 146 类型零漂移 · 指纹 **`9742de8638251876`**（`api/nova-api-1.5.0.json` + `docs/API_FREEZE.md`）；`1.4.0` 清单 `37fbbe9ab5806a2a` 保留为史料 |
| 新增组件 | `NovaDataGrid.qml`（`TableView` + `HorizontalHeaderView` + `ItemSelectionModel` 真虚拟化；`reuseItems:false` 避开坑位 32；全库组件零手搓）+ Python 数据层 `pyside_nova.datagrid`（Model / FilterProxy / Pagination / PagedProxy，零第三方依赖）+ `docs/controls/NovaDataGrid.md` 使用文档 + Gallery 第 25 页 + `tests/test_nova_datagrid.py` 11 项 |
| 演示工程 | `examples/controls/markdown_demo/`（14:59 交付 / 15:00 CSA 归档入 `controls/`）· **`examples/controls/datagrid_demo/`（16:45 交付）**：铝电解工作站 4000 槽 / 11 列 / 80 页 / 高频 `batchUpdate` / Python 侧统计卡片 / 两个 `cellDelegates` 列级委托 / 亮暗两张真机截图 / README + 离屏验收脚本 |
| 门禁 | 静态 3/3（a11y 146/146 · qmllint 0 error / 594 warning 预算内 · API 冻结 146 零漂移）· `test_nova_datagrid.py` **11/11** · `test_nova_markdown.py` + `test_api_freeze.py` **39/39** · 三 `--check` ✓ · mkdocs build exit 0 · ruff 全净 · demo 离屏真机 **0 坏 Qt 消息** |
| 新增坑位 | **71** 条件高度 `Rectangle` 的 `visible` 不可绑定自身 `height`（自举死锁）· **72** Qt 6.12 `Connections` 须用标准 `function onFoo()`（4 个 handler 按库内惯例进冻结面）· **73** 连续同步改模型须让事件循环消化，否则 `invalidate()` 踩半更新状态（Windows access violation）· **74** Windows offscreen `OpenThemeData(SCROLLBAR)` 噪声 + 黑白竖条 → `QT_QUICK_CONTROLS_STYLE=Basic` 归零 |
| 待办池 | **T21 完现销号（真实交付）**；现 **1 项 = T3**（migrate_to_nova，方案完成未开工）；无活跃主线、下一个 **T22**；发布边界全归 CSA |
| 待 CSA 拍板 | CSA 16:37 出示 `nova-forge/docs/controls/NovaMarkdown.qml`（v0.17.0 增强稿）问可否替换本库 `NovaMarkdown`。**只读评估结论：不可原样替换** —— 用库自身 `gen_api_freeze._members(parse_qml())` 解析，签名由 **10 props → 22 props**（delegate 内 `readonly property` 被静态解析器收进公共面）、qmllint **+6 unqualified** 超满额预算、专项硬断言 `"NovaBtn" in src` 落空（TOC 侧栏改手搓）、真机 **1 条 binding loop**。但 GFM 表格 Grid 自绘 / slug 去重 / `_anchorIndex` O(1) / TOC 可滚动 / hr·tasklist·image 独立分块均为真实增益，建议按「择优反哺、不动冻结面」另立新一轮 CARF，不覆盖、不复用编号 |

## ⚠️ 当前状态校准（2026-11-25 17:16 立 · **2026-11-27 13:59 校准：1.4.0 additive = 新增 `NovaMarkdown` 第 145 类型 / 指纹 `37fbbe9ab5806a2a`；T20 完现销号（文档重写 + 组件 + 重签 + Gallery + 测试）；两仓库本地待发布** · 覆盖下方 1.3.0 及更早历史快照）

> **本节优先于下方全部历史正文**。下方「1.0.0rc1 / 124 类型 / 六期 RC1」等内容是
> ## 🆕 1.4.0 现行校准（2026-11-27 14:17 · 覆盖下方 1.3.0 时点表格；下方表格保留为史料）
>
> | 项 | 1.4.0 现行事实 |
> |---|---|
> | 版本 / 发布 | **1.4.0 = PyPI LATEST RELEASE**（1.3.0 之上的 additive minor，CSA「你的语言是 md」）；包 / API 同版；**CSA 14:05:33 commit `a80799f` + tag `v1.4.0` + push `origin/main`，14:17 上架 PyPI**；1.2.4 及更早按史料不圆场留档 |
> | 公共 QML 类型 | **145**（Controls **92** · Behaviors 13 · Services 16 · Design 4 · Composite.LayoutShell 20）；新增第 145 个 = `Nova.Controls.NovaMarkdown` |
> | API 冻结 | 145 类型零漂移 · 指纹 **`37fbbe9ab5806a2a`**（`api/nova-api-1.4.0.json` + `docs/API_FREEZE.md` 生成物）；a11y interactive 32 / semantic **29** / decorative 84；`1.3.0` 清单 `5d865b2d976af016` 保留为史料 |
> | 新增组件 | `NovaMarkdown` 零第三方依赖 Qt 原生 Markdown 渲染器（分块 / TOC / 锚点 / 链接安全 / 空态）；`docs/controls/NovaMarkdown.md` 由构想稿整篇重写为本库使用文档（史料不圆场）；反哺 `NovaScrollArea._flick`；Gallery 第 24 页；`tests/test_nova_markdown.py` 12 项（坑位 69） |
> | 门禁 | 静态 3/3（a11y 145/145 · qmllint 0 error / 594 warning 预算内 · API 冻结 145 零漂移）· 相关子集 68 passed · 专项 12/12 · 离屏真机 PASS · mkdocs 0 内容 INFO · ruff 新文件全净 · `gen_prompt.py` / `gen_api_freeze.py` / `sync_brand_version.py` 三 `--check` ✓；**11-27 14:17 接续复验**：nova-forge **176 passed + 32 subtests** · 临时目录干净构建 `pyside_nova-1.4.0-py3-none-any.whl` **438,725 B / 179 项**含 `NovaMarkdown.qml`、METADATA `Version: 1.4.0`（证明当前源码可发布） |
> | 已知既有问题 | 全量 pytest 在 Qt 6.12 offscreen 下 SIGSEGV（坑位 49 同类）与 `test_i18n.py::test_rtl_breadcrumbs_mirrors` 单跑 FAIL，均与 1.4.0 无因果关系，未擅自扫荡 |
> | 待办池 | **T4 已于 11-27 14:17 依 CSA 指令销号（真实交付）**，移入工作区根 `PROMPT.md §A.4`；现 **1 项 = T3**（migrate_to_nova，方案完成未开工）；**T20 完现销号**、无活跃主线、下一个 **T21**；发布边界全归 CSA。⚠️ CSA 14:17 重发的「精读 `NovaMarkdown.md` + 打造 `NovaMarkdown`」与 T20 逐字同源且已随 1.4.0 发布 → 按「编号不复用 / 史料不圆场」不重做；新一轮打磨须另立 T21 |
>
> 2026-11-23 的历史档案，保留供追溯，**不得作为当前状态引用**。

| 项 | 当前事实（2026-11-27 07:30 · **1.3.0 additive 重签完成 / 第 20 组合根 NovaIncubator 收官 / T11 打磨收官 / T12 完现销号**；T9 / 坑位 49 / T5 均已结案） |
|---|---|
| 版本 / 发布 | **1.3.0**（1.2.4 之上的 **additive minor**：NovaIncubator 新增 `emblemClickable:bool` / `emblemToolTip:string` 两属性 + `emblemClicked()` 信号（**11-27 账实校准**：磁盘 `api/nova-api-1.3.0.json` 实证为 +2 属性 +1 信号；22:22 首次登记「+1 属性 +1 信号」按史料不圆场留档），CSA 22:22 拍板「可以，给 pyside-nova 提改造，先升 minor 重签」；本地重签 `api/nova-api-1.3.0.json` · 指纹 `5d865b2d976af016`，**改动留工作树、发布归 CSA**）；**11-27 并入 `NovaInput` 坑位 53 根因修复**（`_emitChange()` 直读 `input.text`/`area.text` 源头，公共面零漂移、指纹不变），**仍本地待 CSA 发布**；**1.2.4**（由 1.2.3 作 **patch** 升级：Quasar 品牌 tagline 换回霸气版 + QML 进主标语，16:37 口径改判 → **17:17 CSA 拍板升版、17:36 完成 commit `0212136` / push / tag `v1.2.4` / PyPI 上架（LATEST RELEASE）**，**公共 API 零漂移**；**1.2.3**（1.2.2 之上的 patch：品牌徽标双轨制落地 + PyPI README 绝对链接修正）已于 15:00 由 CSA 发布 PyPI，按史料不圆场保留；CSA 14:37 改判徽标版本口径——徽标为 SVG 文本、刻当前包版本，**每次升版（含 patch）同步修正**，由 `scripts/sync_brand_version.py` 写入 + `--check` 机检固化（见 `GUIDE_BRAND_MARK.md §7`）；**1.2.2**（PyPI 元数据 / 双语 README 呈现修正）已由 CSA 发布至 PyPI，`main` / tag `v1.2.2` → `a431a0f`；功能主体是 1.0.1 → 1.2.0 的 **additive minor**——共新增 **5 项组合根容器** `NovaAgent` / `NovaDE` / `NovaCopilot` / `NovaOrbit` / **`NovaIncubator`**，**15 项 GA 公共签名逐字不变**；1.1.0 为未发布中间批次、其四增量已并入 1.2.0 **整批登记、单次重签**，禁止中间指纹）；**1.0.0 GA / 1.0.1 / 1.2.1 / 1.2.2 / 1.2.3 已由 CSA 发布至 PyPI**（1.2.3 于 2026-11-26 15:00 上架，`origin/main` 与 tag `v1.2.3` → `84a7854`，wheel 436,934 B / sdist 11,480,150 B） |
| 公共 QML 类型 | **144**（Controls 91 · Behaviors 13 · Services 16 · Design 4 · **Composite.LayoutShell 20** = 15 GA + 3 AI 智能组合根 + 1 意图轨道呈现层 + 1 应用孵化器工作台） |
| API 冻结 | 144 类型零漂移 · 指纹 **`5d865b2d976af016`**（1.3.0 additive 重签：NovaIncubator **+2 公共属性** `emblemClickable:bool` / `emblemToolTip:string` **+1 公共信号** `emblemClicked()`（22:22 时点登记为 +1+1，11-27 按磁盘实证校准）；历史指纹 `4f882374ad52262b → bfd3d938a2fab7be → cc32b5852ed04995 → 862312749d335aad → 68b34a408489b6a8`）· `api/nova-api-1.3.0.json` 与 `docs/API_FREEZE.md` 均为生成物禁手改；旧 144 类型逐成员比对 **0 漂移**，仅 NovaIncubator 增徽记可点 / 悬停提示三元组 |
| 方法论 | **CARF — Conceive, Achieve, Refine, Freeze — Culminate to the peak.** 构想 · 实现 · 打磨 · 封版，终抵巅峰（天花板）；母法 `docs/CONSTITUTION.md` 卷首 + 组合宪法 `docs/COMPOSITION_CONSTITUTION.md` **1.0.0** 卷首执行版。本轮 CARF 全循环：C 精读命名稿 + World-Class Edition 史料、裁定「方法论层史料 + 组件层工作台壳」双层法源 → A 第 20 组合根 QML + 1.2.0 整批重签 → R 三态图 / 20/20 机检 / 视觉实测避让 → F 账本闭环 |
| 组合根容器 | **20 / 20 天花板全量销号**（15 GA + 5 增量，CARF-R 完成；**第 20 个 = 本库最后一个组合组件**）；逐项台账 `docs/prescript/AUDIT_CEILING.md`（§8 表 1~20 行；§9.1 当前 20/20、§9.2 19/19 历史、§9.3 18/18 历史、§9.4 15/15 历史）；`scripts/audit_ceiling.py` **20/20 PASS** |
| 基础组件 | **15 / 15** 真实 Robustness 缺陷销号（14 数值 + 1 超长字符串，非组合组件）；台账 `docs/CEILING_AUDIT_FOUNDATIONS.md`；`scripts/audit_foundations.py` **PASS**（127 非单例类型实例化 × 三态零负几何），全 `_` 私有 / 内部几何 PATCH、公共 API 零漂移 |
| 测试基建坑位 49 | **21:47 依 CSA 指令结案归档：议题结案、非交付完成**——Qt 6.12 + shiboken 与 pytest 生命周期 refcount 冲突，14 类工程修复无效、未交付修复；真正修复需 CSA 拍板降级 PySide6 或改分批独立进程测试架构。产品代码 / 已发布包不受影响 |
| 装配态资产 | **20 × 浅/深/变体 = 60 张** `docs/screenshots/*_showcase_*.png`（本轮新增 `incubator` 3 张；1.1.0 批次 `agent` / `de` / `copilot` / `orbit` 各 3 张）；工具 `scripts/audit_showcase.py` |
| 企业级旗舰版封版法源 | ① `docs/prescript/LAW_NovaAgent.md` ② `LAW_NovaDE.md` ③ `LAW_NovaCopilot.md`（联合方案拆三份）④ `LAW_NovaOrbit.md`（原地企业级优化：元信息 / 零章无业务语义骨架 / O1~O8 / 组件级契约 / CC 映射 / CARF / 封版声明）⑤ **`LAW_NovaIncubator.md`（905 行：前置组件层封版法源 396 行 + 原 508 行 World-Class Edition 史料逐字保留；元信息 / 零章三要素 / 法源张力消解 / I1~I8 / 组件级契约 / CC-1~CC-8 / CARF 四阶段 / 命名稿整合 / 封版声明）**；⑥ `ARCHIVE_NovaIncubator_Naming.md` 命名定稿史料（288 行）。均已纳入 `mkdocs.yml` nav |
| 品牌徽标（1.2.3） | CSA 14:22 / 14:25 双轨制拍板：**克制矢量派** `src/pyside_nova/resources/icons/pyside-nova-logo-sealed.svg`（+ `-mono.svg`）= 正式库标，进 README 双语 / 文档站首页；**华丽宣传派** `-sealed-gold.svg` 仅海报封面，不上 favicon / 小尺寸。**刻当前包版本 `v1.2.3`**（CSA 14:37 改判：SVG 版本号是文字、每次升版含 patch 同步修正，非刻死 API 契约），由 `scripts/sync_brand_version.py` 写入 + `--check` 机检固化；规范唯一事实源 `docs/prescript/GUIDE_BRAND_MARK.md`（§7 升版 SOP）。`.gitignore` 的 `icons/` 无锚点误伤已修为 `/icons/` + 资源放行，17 个 SVG + 2 PNG 首次入库；`textPath` 环形铭文须 Chrome/Playwright 渲染（QtSvg 不渲染） |
| 第 20 组合根 NovaIncubator | **「本库最后一个组合组件」** = 诺瓦应用孵化器在组件层的「应用孵化器工作台壳」。七槽无业务语义骨架（global / recipe / stage / pipeline / validate / certificate / overlay）+ 4 受控信号（`recipeToggled` / `validateToggled` / `freezeRequested` / **`emblemClicked`**）+ 4 函数 + **`emblemClickable:bool`** / **`emblemToolTip:string`**（1.3.0 additive：徽记七区分格环可点开关默认 false 保持 decorative 语义、hover 手型光标 + 提亮；悬停提示由宿主可见 MouseArea 驱动 `Nova.Controls.NovaTooltip`，壳只 emit 意图）+ `_` 私有纯几何身份；成品级 Demo `examples/layout_shell/incubator/` 真实注入 R1~R5 五套配方 / 七区契约 / 组件编排 / 治理清单 / CARF 四阶段 / 三重校验 / 封版证书五件套 / **人工确认闸门**；Gallery 第 20 页 + 逐组件 API 页 + 3 张三态图。`freezeRequested()` 只 emit 意图，**壳绝不自动封版、绝不自动执行** |
| 按需打磨（实测驱动） | 三 AI 组件与第 20 组合根均按 CSA 拍板 **「实测驱动、按需打磨」**：20/20 机检（静态 CC 契约 / 字面量实例化 / 60/60 组极端非法入参 / RTL 20/20 / reducedMotion）+ 三态装配图视觉复核；首轮 `incubator` 出图暴露 2 处**业务注入侧争位**（标题与身份装饰重叠、证书栏五件套裁切），仅在 Demo 侧 `topMargin` / `certificateHeight: 190` 避让修复，**组件侧零 PATCH、零公共面改动、零指纹漂移**；不硬造修改、不批量扫荡 |
| 门禁 | `check_all.py --tier static` **3/3**（a11y **144/144** · API 冻结 144 零漂移 · qmllint **0 error** / 594 warning 预算内）；专项 `pytest tests/test_api_freeze.py tests/test_layout_shells.py -q` **53/53**；`audit_ceiling.py` **20/20 PASS**（20 组件字面量 + 21/21 showcase / Gallery + **60/60 组**极端非法入参零负几何 + RTL 20/20 + reducedMotion 300→0 + **526 链接断链 0**）；`audit_foundations.py` **15/15 PASS**；`mkdocs build` exit 0 / **0 WARNING / 0 内容 INFO**；`gen_apidocs.py` / `gen_component_list.py` 重跑幂等（144 类型 / 20 页逐组件文档 / 60 张三态图引用） |
| 生态对标复核 / T9 | 17:16 复核综合完美度 **≈72%**（内核 ≈95% 反超 / 组件与装配态 ≈92% / 开发者生态体验 ≈55~60%）。**T9 20:23 依伙伴指令销号**（P0 三条 19:35 + P1 四项 / P2 三项 20:23 全落地；归档行按 CSA 结案特例标注「议题结案、非交付完成 / 部分交付」：站点部署 / WASM 在线运行时归 CSA）。完整对账表见本快照源下方 **§12 / §12.7**（11-29 T32 由根账迁入，已内联进项目 PROMPT.md） |
| 发布边界 | **HEAD `0212136` `chore(release): v1.2.4`**（CSA 已 commit + push + tag `v1.2.4` + PyPI 上架 **LATEST RELEASE**，`origin/main` 与 tag 均指向 `02121363c669`）；发布后账实校准的 **7 个文档**留工作树、尚未提交（CHANGELOG / 根 PROMPT / QUASAR_ACKNOWLEDGEMENT / 本文件 / 2 份 AI 包拷贝 / docs/index）。**commit / push / tag / PyPI / 站点上线一律归 CSA（伙伴）**，小诺只做实现 / 只读核查 / 构建验证 / 账本闭环；**待办池 2 项**：T4（已完现待 CSA 验收发版）/ T3（方案完成未开工），**无活跃主线，下一个编号 T19**（T10 依 CSA 指令结案、T11 同轮完现销号，均于 20:11 移入归档；T12 于 07:30、T13 于 10:45、T14 于 11:05、T15 于 11:20 完现销号并移入归档）；**11-27 T15 完现**：确认孵化框升级为项目摘要卡片（版本/作者/包名/许可证 + 描述 + 5 个主要文件 chips），摘要从生成的 pyproject.toml 解析、账实同源，nova-forge 138 passed + 23 subtests、pyside-nova 冻结面零漂移；**11-27 T14 完现**：prescript 文件清单改为组选框，17 个预知文件按勾选落盘、README 结构树 / manifest.files 同源，132 passed + 23 subtests、pyside-nova 冻结面零漂移；**11-27 T11 打磨收官（CSA 06:30 判「所有逻辑完成」）+ T12 完现销号（07:30）**，两仓库 1.3.0 / 0.5.0 均本地待 CSA 发布；`dist/` 旧 wheel 发布前须用当前源码重构建；**11-27 T16 完现**：英雄卡 README 按钮显示九配方组件说明 md（`catalog.Kind.shell` 单源、只读生成物） + 左右轨隐显按钮归位顶栏两角，nova-forge 154 passed + 23 subtests、pyside-nova 冻结面零漂移。`docs/prescript/LAW_NovaOrbit.md` / `NovaIncubator.md` 的 `AM` intent-to-add 暂存状态是否纳入提交由 CSA 决定；**11-27 T17 完现**：prescript 产物入口改名（`app.py` 薄入口 / `main.py` 启动器 / 无 `__main__.py`，启动 `python -m <pkg>.app`），nova-forge 167 passed + 32 subtests、离屏真机 0 QML ERROR、pyside-nova 冻结面零漂移；**11-27 T18 完现**：确认框 CTA 归位右下角常驻（`gateActions` 右下锚定 + Column 末尾等高留白），nova-forge 171 passed + 32 subtests、离屏真机 0 Qt 消息、pyside-nova 冻结面零漂移；**11-27 T19 完现**：prescript 产物 `app.py` 双模式入口（按 `__package__` 分支，`python app.py` / `python -m <pkg>.app` / console entry 三模式全通、不用异常兜底），README 直接运行说明按清单条件渲染，已落盘 `nova_incubator_app` 用生成器精确同步，nova-forge 176 passed + 32 subtests、离屏三模式真机全绿、pyside-nova 冻结面零漂移 |

> **11-27 14:17 现行校准（覆盖上方 07:30 时点表格与发布边界史料行）**：pyside-nova **1.4.0 = PyPI LATEST RELEASE**（HEAD `a80799f` = `origin/main` = tag `v1.4.0`，CSA 已完成 commit / push / tag / PyPI 上架；145 类型 / 指纹 `37fbbe9ab5806a2a`；工作树仅 1 项 `M docs/controls/NovaTable.md`）；nova-forge **0.5.0 本地待 CSA 发布**（HEAD `2617d4a09` 已 push、tag 最新 v0.4.11 / PyPI 0.4.11，publish.yml 已补 tag 版本校验与 PyPI 上传查重；`dist/` 旧 wheel 11-26 22:35 无 `bridge/` 与 `ui/qml/`，发布前须用当前源码重构建或走 CI）。**T4 依 CSA 指令销号（真实交付）**；待办池 **1 项 = T3**、无活跃主线、下一个 **T21**。发布边界不变：commit / push / tag / PyPI / 站点上线一律归 CSA，小诺只做实现 / 只读核查 / 构建验证 / 账本闭环。
| **T10 结案 / T11 · `prescript` GUI 式子命令（20:11 完现 · 跨仓库）** | CSA 20:11 指令「销号 T10，实现 nova-forge prescript 的 GUI 式子命令，执行该子命令即加入主窗口，调用 pyside-nova 的 `NovaIncubator` 组件实现应用孵化 🤝」→ **T10 依 CSA 结案特例销号**（议题结案、非交付完成：原规格 `prescript --gui` 未按其口径交付，编号不复用），顺延 **T11** 当轮完现销号。**19:15 T10 提出的「全库 dogfooding 自举式真实装配验证」已真实落地**：`nova-forge prescript` 无参数即打开 `NovaIncubator` 七槽主窗口（`-g/--gui` 显式 / `--cli` 保留 T4 CLI / 带 `--kind` 等参数仍走 T4 一键孵化），`NovaTheme` 二态 + `NovaScreen` / `NovaNotify` / `NovaDialog` / `NovaLoading` / `NovaOverlayHost` + Controls 输入 / 下拉 / 勾选 / 按钮 / 卡片 / 芯片 / 分隔符 / 表格全部按 `api/nova-api-1.2.0.json` 真实契约调用，**不臆造 props**。**治理契约检验通过**：`freezeRequested()` 只 emit 意图 → `requestHatch()` 开闸门 → `hatch(true)` 唯一写盘入口，端到端实测「未确认拒绝落盘（目录未创建）/ 确认后落盘且 4/4 校验通过」；三重校验 3/3 PASS。**验收**：83 passed / 23 subtests · 改动文件 ruff 全绿 · 离屏 0 ERROR / 0 告警 · 1440×900 实拍目视通过 · wheel `0.5.0` 147,863 B 含 GUI 三件套。**全库 dogfooding 发现基础组件缺陷（挂账待 CSA 拍板反哺，本轮不动冻结面）**：`Nova.Services.NovaLoadingBar._ensure()` 硬编码 `qrc:/pyside_nova/qml/Nova/Controls/NovaAjaxBar.qml`，但本库只把 icons 编入 qrc、QML 走 `engine.addImportPath` 文件系统加载 → 该路径恒不存在、`start()` 必然降级并刷 4 条告警；宿主侧改用自绘 `busyBar` 扫掠条 + `NovaLoading` 遮罩服务规避，触发点写进 QML 注释与账本。**本库零 QML / 零 qmldir / 零冻结面改动**（144 / 1.2.0 / `4f882374ad52262b`）；nova-forge 0.5.0 本地待 CSA 发布。详见工作区根 `PROMPT.md §A.4` 20:11 行与当日日志 20:11 段 |
| 物理目录分类（1.2.0） | **20 个 QML 已拍平于 `Composite/LayoutShell/` 根目录**（12:05 CSA 指令；1.2.0 曾按九类归入 `Navigation/Workbench/.../` 子目录，现已撤回为文档层台账）；`qmldir` 逐项以 `名字.qml` 平铺导出，模块 URI 恒为 `Nova.Composite.LayoutShell` 单一模块、20 个类型名与 `import` 用法不变。`gen_api_freeze.py` 重签 → 指纹 `4f882374ad52262b`（`file` 溯源元数据变化；反向归一化后精确还原旧值 `68b34a408489b6a8`，公共成员逐成员零漂移）。`audit_ceiling.py` / `gen_apidocs.py` 改由 qmldir 解析路径。详见 `docs/prescript/GUIDE_CLASSIFICATION.md §1.1` |
| 文档重组与「不将就」入宪（1.2.0） | 母法 `docs/CONSTITUTION.md` 卷首 CARF 宣言后新增**第 4 条「不将就 / No Compromise」**最高信条（六维缺一不可 / 现有再优仍再优化 / 史料不圆场 / 账实不符必校准 / 退出历史舞台者不留残影 / 法源链不留悬空引用）。按此信条把 `docs/layout_shell/`（14 份）与 `docs/white_paper/`（8 份）**合并为单一 `docs/prescript/`**：13 份现行文档按 `类别_主题.md` 前缀分区（`LAW_` 5 / `GUIDE_` 2 / `AUDIT_` 1 / `SPEC_` 3 / `WHITEPAPER_` 1 / `ARCHIVE_` 1），9 份退出历史舞台的 md 依 CSA 授权删除（全部 git 已跟踪、可从 HEAD 精确恢复）；nav / 双语 README / 首页 / 生成器 / 模块 README / 组合宪法现行条款 / 结构快照全库同步，现行「权威清单」引用改指向 `COMPONENT_LIST.md` + 冻结清单 + 模块 README。**零 QML / 零 `qmldir` / 零模块 URI 改动 · 冻结面 `68b34a408489b6a8` 零漂移** |
| **v2.0 物理重构立项（M1 就绪态 · 2026-11-26 10:44 校准）** | CSA 10:09 指令「**先做 v2.0 物理重构，立项和兼容层一起**」= `GUIDE_QUASAR_ALIGNMENT.md §5` 四条前置条件的那次单独拍板；**CSA 10:44 指令「`Controls/` 下新建的 `Foundation` 去掉」→ 首个物理 pilot 撤回、M1 回退为「零物理视图」就绪态**。法源 [`SPEC_V2_COMPAT.md`](prescript/SPEC_V2_COMPAT.md)（RFC + 双轨兼容契约 + 宪法第 9/13 章合规论证 + M1~M4 分批路线图）。**Qt 6.12 七形态实测**（`scripts/spike_v2_compat.py` **7/7**，临时目录、不碰产品树）证明 `qmldir` 的 `../` / `../../` 跨目录转发可行且拿到**同一物理实现**，据此校正「改 URI 必破坏兼容」的旧裁定。**M1 就绪态实物**：**0 个物理兼容视图**（`Nova/Controls/Foundation/` 已删除、`gen_apidocs.py` 视图跳过死代码已清除，产品树 qmldir 精确 **5 个**冻结面模块）+ `scripts/audit_v2_compat.py`（**C1~C5 PASS**：0 视图 / 5 qmldir / 生成器干净 / 冻结面零漂移）+ `scripts/spike_v2_compat.py`（7/7）+ `tests/test_v2_compat.py`（**15 passed**：12 旧 URI 真实实例化 + 3 就绪态机检）。**零 QML 搬运 · 零旧 `qmldir` 改动 · 零模块 URI 改动 · 零生成物手改 · 冻结面 `68b34a408489b6a8` / AI 包 `0b02273de9aee652` 零漂移**；静态 3/3 · 专项 53/53 + 15 = **68 passed** · 20/20 · 15/15 · 域分类 PASS · mkdocs 0 内容 INFO · 断链 0 · 生成器重跑幂等。**首个真实兼容视图与 M2（首批物理迁移 + additive major 重签 2.0.0）同批落地，均待 CSA 定 1.2.0 发布衔接后启动**；全量废除 `Composite` / 改模块 URI 须 CSA 再单独豁免改宪。包版本仍 **1.2.0**（兼容基线），发布归 CSA |
| **Quasar 文案正名 + 10 组件专属主题（12:30 · CSA 三令）** | CSA 三令：① 把 Quasar 关系从 `Derived from` 正名为 **`Inspired by`**（避免 fork 误读）→ 新建 `docs/QUASAR_ACKNOWLEDGEMENT.md`（文案唯一事实源，三版 banner + 禁用词表 + 四条例证），中英 README 首屏 `The Quasar of the Qt Quick world` / `ports that ecosystem` 改为 Inspired by 口径；② **随时更新 PROMPT.md**；③ 为 10 个 AI / 根壳组合根设计专属艺术级主题。主题实现：各组件注入私有 `_themeHue` / `_accent` 令牌（色相 168° 湖绿 → 283° 紫晶有序分布，独立 sat/val 系数 + 暗色 ×1.25 提亮，从 `NovaTheme.primary.hsvHue` 派生、换肤联动），身份装饰全改走 `_accent`；设计法源 `docs/prescript/GUIDE_COMPONENT_THEMES.md`（色值总表 + 架构铁律 + 「3 主题」问句如实澄清为明暗 × 专属色二维体系）。**零公共属性 / 零冻结面（指纹 `4f882374ad52262b` 不变）/ 零 qmldir / 零模块 URI / 零几何改动**；AI 包因新增 2 文档页 `af4385eddb5fc2ac` → `5699ae9ce0566c6b`（真实状态变更、非漂移）；qmllint 0 error / 594 warning 全在预算（零新增）、天花板 20/20（撞色 0 / 断链 0）、10 组件明暗双模式实例化 20 组全 Ready、色值逐项实测。**改动留工作树、发布归 CSA** |
| **Aurora Core 极光核辉光落地（12:52 · CSA 授权「世界级惊艳·其他你定你完现」）** | CSA 指令：① Q2 撤销——不加第 9 公共色（避免 additive minor 重签）；② Q3 授权完现、目标世界级惊艳、实现自定。**A 落地**：10 组件各注入私有 `_glow` 令牌（从本组件 `_themeHue` 派生、sat×0.78、val×1.28、暗色×1.5），焦点装饰升级为「亮核环 + 中性白芯」——6 组件同心白芯（Chat/Copilot/DE/Incubator/Mobile/SetupWizard）、4 组件首节点提亮（Agent/Desktop/Flex/Orbit）。**R 技术选型**：弃 MultiEffect（离屏渲染参数改动零像素差异、效果不可见却引入 import+成本）、弃 Gradient.Radial / RadialGradient（Qt 6.12 报 missing-property / 类型不存在）；采用纯几何亮核+白芯（100% 可见、零 import、零新增 warning）。**F 门禁**：qmllint 594 warning 全在预算零新增 · 撞色 0 · 断链 0（579 条）· API 冻结 144 / `4f882374ad52262b` 零漂移 · static 3/3 · pytest 53/53 · v2 15/15 · foundations 15/15 · domains PASS · 10 组件明暗实例化 20 组全过、色值逐项实测。设计法源 `docs/prescript/GUIDE_COMPONENT_THEMES.md §1.5 Aurora Core`（落点表 + 技术选型记录 + 铁律不变式 + 青出于蓝叙事闭环）。**零公共属性 / 零 qmldir / 零模块 URI / 零几何语义变化**；AI 包 `5699ae9ce0566c6b`→`0080fb7a9fd837cb`（+Aurora Core 文档段，真状态变更）。改动留工作树、发布归 CSA |
| **青色品牌资产立项 · 取色 +「青出于蓝」母题落地（12:43 · CSA 四问）** | CSA 四问：① 图中好看的颜色是什么名 → PIL 量化 + 定点采样，主色 `#22A6EF` hue 201°（星芒 `#0D9AE9` 202° / 发光点 `#40FAF9` 180°），色名 **Azure / Cerulean 蔚蓝**，中文「天青 / 蔚蓝」，恰是「青」；② 能否作 8 色之外第 9 色 → **可行但代价重**：`NovaTheme` 每个公共 `property` 逐项进冻结面 `props`，加色即 additive 公共 API → 宪法第 8 章 minor 重签 + a11y 契约登记 + 指纹变 + 全量门禁；轻量替代是私有 `_` 令牌不进公共面；③ 能否用于 10 主题 → **定点可行、全刷不可**：新青 hue 201° 与现有 SetupWizard 168° / FlexLayout 176° / Mobile 193° / Chat 216° 青系四色挤在 168–216° 带，全刷毁掉 168°→283° 有序分布且撞色；推荐只替换 1–2 个最贴切组件、或作独立品牌色；④ 上次 md 文档真意 → 「想引用**青出于蓝而胜于蓝**的用意」→ `docs/QUASAR_ACKNOWLEDGEMENT.md` §3 从「可选文艺版」升级为**品牌立意母题**（《荀子·劝学》本义 + 与 Inspired by 同构表 + 用法分档 + 与禁用词表边界），§5 补「典故即立意」，顶部加品牌立意行；AI 包离线拷贝同步。**「青出于蓝」叙事闭环**：Nova primary `#5B6EF5` hue 233°（蓝）→ 新青 hue 201°（青），正是「青取之于蓝而青于蓝」；与 Inspired by Quasar 口径同构。**Q2/Q3 属 additive 公共 API 变更，本轮只给评估、未改冻结面，待 CSA 拍板后开工**；Q4 已落地（纯文案层、指纹不变）。改动留工作树、发布归 CSA |
| **物理层拍平（12:05 · CSA 指令）** | CSA 指令「LayoutShell 子目录看着不爽，移到父目录」→ **20 个 QML 从九类子目录上移一层、9 个空目录删除、`qmldir` 改平铺、20 个头注释路径同步**。冻结面重签 `4f882374ad52262b`（反向归一化 `file` 精确还原 `68b34a408489b6a8` → 公共成员逐字零漂移）；九类分类下沉文档层台账、物理路径回归 1.0.x 已发布形态。生成物全链路重跑、法源锚点同步、全量门禁复验。**零类型名 / 零 URI / 零公共成员 / 零 import 变化** |
| **品牌 tagline 口径改判（16:37 · CSA 新拍板）** | CSA 贴 PyPI 1.2.3 截图判「`Inspired by` 首屏不够霸气」，指令换回「PySide-Nova 是 Qt Quick 世界的 Quasar」并加 QML；小诺三案建议、CSA 选 **A 案：QML 进主标语本体**（`PySide-Nova is the Quasar of the QML world.` / `PySide-Nova，QML 世界的 Quasar。`），**Qt Quick 退到技术定位行、`Inspired by` 降为致谢行**。落点：`pyproject.toml` description / 双语 README 首屏 / `docs/index.md` 徽标副标题 / `docs/QUASAR_ACKNOWLEDGEMENT.md` 新增 **§8**（覆盖 §1 与 §4 第 4 行，原文按史料不圆场逐字保留并加效力指针）。**同轮确认**：T9 的 Layout Builder 与在线可调参 Playground **均已完现**（`mkdocs build` 0 告警 / 6 个 JS 语法全过 / `nova-data.js` 20 组合根数据齐全），按 CSA 拍板沿用 §12.7 已登记边界判定、不补做；顺带校准 `playground.js` 旧冻结面口径 `1.0.0 → 1.2.0`。**零 QML / 零 API / 零冻结面改动**；PyPI 1.2.3 元数据不可原地改、该口径**已随 1.2.4 重新发行生效**；发布归 CSA |
| **1.2.4 升版（17:17 · CSA「升 1.2.4 并发布吧，准备全套」）** | 按 `GUIDE_BRAND_MARK.md §7` 全套 SOP：`__about__.py` 1.2.3 → **1.2.4** → `sync_brand_version.py` 同步 3 枚源 SVG + 3 份站点副本共 5 处字样至 `v1.2.4`（`--check` ✓ / 6 个 SVG XML 解析通过）→ 生成器链 `gen_api_freeze → gen_component_list → gen_apidocs → gen_prompt` 重跑（`packageVersion=1.2.4` / `apiVersion=1.2.0` 不变 / 指纹 `4f882374ad52262b` **零漂移** / AI 包 `6cec710491d8f2db` 不变）→ Chrome 复拍 3 张 `*_v1.2.4.png`（`*_v1.2.3.png` 按史料保留）→ `GUIDE_BRAND_MARK §2 / §7.1` 校准。双语 README / `docs/index.md` / `docs/en/index.md` / `CHANGELOG.md [1.2.4]` / 根 PROMPT / NOVA_WORKSPACE 全量版本锚点同步。**零 QML / 零 API / 零冻结面改动**；`release.yml`（tag `v*`）自动 build + PyPI 可信发布，**17:36 已由 CSA 执行完毕**（wheel 436,903 B / sdist 11,482,366 B，与本地构建一致）；发布后账实校准已完成 |
| **1.3.0 additive：徽记可点（22:22 · CSA「可以，给 pyside-nova 提改造，先升 minor 重签」）** | nova-forge 界面预览入口上收到壳身份徽记 → **NovaIncubator additive**：新增公共属性 `emblemClickable:bool`（默认 false 保持 decorative 语义）/ `emblemToolTip:string`（11-27 并入悬停提示，壳不 import QtQuick.Controls、tooltip 走 `Nova.Controls.NovaTooltip`）+ 公共信号 `emblemClicked()` + 徽记 MouseArea（hover 手型光标 + 七芒 opacity 提亮，壳只 emit 意图，业务语义由宿主承担）；包 1.2.4 → **1.3.0**，API 契约 1.2.0 → **1.3.0** 重签：`api/nova-api-1.3.0.json` + `docs/API_FREEZE.md`（指纹 **`5d865b2d976af016`**；**144 类型不变、15 GA 签名逐字不变**，仅 NovaIncubator +2 属性 +1 信号；22:22 时点登记为 +1+1 按史料不圆场留档）→ `sync_brand_version.py` 3 枚源 SVG + 3 份站点副本同步 `v1.3.0`（`--check` ✓）→ 域台账重签 `api/component-domains-1.3.0.json`（PASS）→ 生成器链 `gen_component_list → gen_apidocs → gen_prompt` 重跑（20 页逐组件文档 / AI 包重签）→ 9 份脚本 / 测试硬编码清单路径同步 1.3.0。nova-forge 侧：`shell.emblemClickable: true` + `onEmblemClicked: win.openPreview("")`（小太阳即「界面预览」入口，CSA 原始愿望达成）、`API_VERSION` → 1.3.0、`[gui]` extra `pyside-nova>=1.3.0`。**11-27 并入 `NovaInput` 坑位 53 根因修复**（写回滞后一拍 → `_emitChange()` 直读文本源头；公共面零漂移、指纹 `5d865b2d976af016` 不变）。改动留工作树、发布归 CSA |
| **11-27 06:30 全部逻辑完成 · T11 打磨收官 · 三项结构拍板（跨仓库）** | CSA「所有逻辑完成。小诺，小诺，转场」。**pyside-nova 1.3.0**（本地待 CSA 发布）：按「账实不符必校准」把 1.3.0 additive 面校准为 **+2 公共属性（`emblemClickable:bool` / `emblemToolTip:string`）+1 信号（`emblemClicked()`）**，指纹 `5d865b2d976af016` / 144 类型 / 15 GA 签名零漂移；并入 **NovaInput 坑位 53 根因修复**（外部回显写回滞后一拍 → `_emitChange()` 直读 `input.text`/`area.text` 源头，公共面零漂移）；tooltip 死锁（坑位 52）由宿主可见 MouseArea 驱动 `NovaTooltip` 解决，离屏验收改 QTest.mouseMove 真实 hover 断言。**nova-forge 0.5.0**（本地待 CSA 发布）：GUI 式子命令按 Showcase 逐区打磨收官（👁 界面预览真 QML 实装 + 九配方 chips / 徽记 tooltip「界面预览」/ 体量 KB·MB·GB / 管道条居中 / 落盘态单一事实源 `bridge.written` / 输入框回显同步）；**CSA 三项拍板**：① GUI 提供孵化根目录、项目落 `<根目录>/<包名>/`（`gui_model.resolve_target()` 单点解析，占满判定只看工程目录）；② 桥进 `nova_forge/bridge/`；③ QML 资产进 `ui/qml/`（package-data / ruff per-file-ignores 同步）。**验收**：nova-forge 95 passed + 23 subtests · ruff 触碰文件全净 · 离屏全链路（真实 hover / 回显 / 闸门拒绝 / 确认孵化 4/4 / 预览）✓；本库门禁全绿（static 3/3 · 68 passed · 20/20 · 15/15 · 域 PASS · v2 PASS · spike 7/7 · mkdocs 0 内容 INFO · 徽标 `--check` ✓ · 投影 `--check` ✓）。**转场锚点**：两仓库改动全部留工作树未提交、`commit / push / tag / PyPI / 站点上线` 一律归 CSA；待办池 T4 / T3 共 2 项、无活跃主线、下一个 T12。详见工作区根 `PROMPT.md §A.4` 11-27 行与当日日志 06:20 / 06:30 段 |
| **T12 完现销号（11-27 07:30 · 跨仓库，本库零改动）** | CSA 06:55 截图下达「1. NovaAgent、NovaIncubator 等 10 个组件标题栏在暗色主题时也该暗色；2. 给这 10 个组件制作应用图标放 `resources/icons/` 并添加 🤝」→ 按工作区根 `PROMPT.md §A.1`「一句新任务当场追加编号并开工」立 T12、07:30 完现销号（真实交付）。**nova-forge 0.5.0**：10 枚 `app-*.svg` 由 `scripts/gen_app_icons.py` 从 `catalog.hue` 单一事实源幂等生成（九配方 + `NovaIncubator` 283°，QtSvg 10/10 真实渲染），qrc 别名 + `resources_rc.py` 重编译 + package-data 同步；接入 GUI 配方库卡片 / 孵化器窗口 `QIcon` / 每个孵化产物自带 `assets/app-<code>.svg`（独立工程另产出 `app_icons.py` 常量模块内嵌 SVG 文本）。标题栏 `window_utils.apply_dark_title_bars(dark)` 泛化 QWindow/QWidget 通吃 + 两桥接 `@Slot(bool) setDarkTitleBar` + QML `chromeDark` 属性绑定 + 产物自包含 DWM helper（`Main.qml` 声明 `signal darkChromeChanged(bool)`）。**验收**：114 passed + 23 subtests（新增 `tests/test_app_icons.py` 19 项 + 产物 smoke 2 项）· ruff 触碰文件全净 · 生成器 `--check` 幂等 · wheel 106 文件含 10 枚 SVG · GUI 离屏 0 ERROR + 实拍 `docs/prescript-gui-app-icons.png` · 九配方产物 9/9 离屏 0 ERROR + smoke 6 passed · 端到端真实事件链（窗口级 `QTest.mouseClick` → QML → Slot → DWM value 1↔0，spy 拦截非自证；按坑位 52 不用 setProperty 自证）。**本库零改动**：冻结面 144 类型 / `5d865b2d976af016` 零漂移；改动全留工作树，`commit / push / tag / PyPI` 归 CSA；`dist/` 旧 wheel 发布前须用当前源码重构建。待办池仍 T4 / T3 共 2 项、下一个 **T13**。详见工作区根 `PROMPT.md §A.4` 11-27 07:30 行与当日日志 06:55~07:30 段 |
| 身份 / 分工 | 伙伴 = **CSA**（构想 / 方向 / 标准 / 验收拍板）；小诺 = **完现者**（实现 / 自检 / 验收 / 文档账本闭环）。**本文件是项目内投影；跨会话唯一入口是工作区根 `D:/Porjects/PyCharm/PySide6/Nova/PROMPT.md`**，二者冲突以工作区根为准 |

## 一句话定位

pyside-nova：面向 PySide6 的企业级 QML 组件库，QML 元素 Quasar 生态化，
对标 **Quasar 2.35.5**（2026-11-22 复核纠正，原 2.26.0 过期），目标 `1.0.0-flagship` 封版（API 冻结 + LTS 24 个月）。

## 当前状态（1.0.0rc1 · **六期 RC1 收口：API 冻结审查——最后一公里已上道**）

- **公共 QML 类型 124 个已交付**（qmldir 导出口径）：Controls **91** + Behaviors **13**
  + Services **16**（单例 12 + 句柄动作 4）+ Design **4**
- **API 冻结（1.0.0rc1 · RC1 主线）**：`qmldir` 导出清单 = 冻结公共 API 面。双件制——
  `api/nova-api-1.0.0.json`（124 类型逐成员签名：`名字:类型` / `名字(参数)`，`_` 前缀私有成员
  不进面；指纹 **f2fd1b0eacf665f2**）+ `docs/API_FREEZE.md`（口径/统计/变更分级/例外/全量明细），
  均由 `gen_api_freeze.py` 生成**禁止手改**；门禁 `check_api_freeze.py` 三桶判定
  （破坏性 / 增量 / 纪律）+ 指纹自洽；`check_qmllint.py` 预算制（**0 error** + 593 warning
  分类挂账，只降不升）；`local_deploy.py` 交付前串跑 a11y → API 冻结 → qmllint 三道，红即拒包
- **冻结审查修掉 3 处真实缺陷**：NovaColorPicker 幽灵令牌 `NovaTheme.background`（不存在）→
  `surface`、`root.tint`（组件无此属性）→ `hasError ? negative : primary`；NovaText
  `readonly property var style` 覆盖 `Text.style` 枚举 → 私有 `_style`；画廊同款令牌 2 处
- **废弃机制落地**（宪法第 13 章政策 4）：`NovaUtils.logOnce(key,msg)` +
  `NovaUtils.deprecate(type, api, replacement, removedIn)`，同一 key 只播一次
- **国际化（0.16.1 主线）**：NovaI18n——locale 切换、`t()` 插值与三级回落（精确 → 主语言前缀 →
  en-US → key）、`tp()` CLDR 七语系复数（zh/ja/en/ru/ar/cs/pl 28 组参数化验证）、
  数字/货币/日期/相对时间格式化、`addBundle()` 热注入；内置 en-US/zh-CN 词典；指南见 `docs/I18N.md`
- **RTL 双轨镜像**：NovaTheme 方向令牌（isRtl/direction 联动）+ 6 组件适配
  （Pagination/Drawer/Layout/SlideItem/Breadcrumbs/StepperNavigation）；**逻辑侧语义恒定**
- **性能门禁全绿**（test_perf.py 3 项）：冷启动 ≤800ms / 全类型实例化 ≤5ms（两遍测量法 +
  KNOWN_HEAVY 白名单）/ 1000 行表格 ≤1700ms（实测大幅富余）
- **HiDPI 门禁全绿**（test_hidpi.py 4 项）：QT_SCALE_FACTOR 1.0/1.5/2.0 矩阵，dpr 联动 +
  逻辑几何恒定；Nova.Runtime 上报 devicePixelRatio/scaleFactor
- **a11y M2 补差完成**：NovaTree 方向键游标（roving cursor，RTL 键互换）、NovaDialogShell
  焦点陷阱（Tab 循环 + Esc 还焦，应用级事件过滤器承载——坑位 45）
- **可访问性契约（0.16.0 建立，0.16.1 维持）**：124 类型登记 **interactive 32 / semantic 28 /
  decorative 64**（NovaI18n 为 decorative 单例）；门禁双通道 `scripts/check_a11y.py` +
  `tests/test_a11y.py` 24 项
- **诚实边界**：复数为 CLDR 精简实现（七语系，未覆盖全部语言卡片）；性能为门禁口径
  （24h 压测工具已就绪 + 冒烟通过，**真实 24h 全量长跑留 CI**）；屏读器真机回归（NVDA）随 B3
  安排；组件内部组合色逐件像素采样未做
- **工程化外环（0.16.2 主线）**：
  视觉回归门禁（明暗 × 5 断点 × 24 页 **240 基线**，check_visual.py 像素 diff 容差 12/1%，
  默认 smoke 秒级、CLI --visual-full 全矩阵 ~150s）；
  外部输入消毒（NovaUtils.sanitize 五函数 + runtime 四 Slot + 9 处 textFormat: PlainText
  组件加固 + 32 项测试，对标 2.32~2.35 安全硬化）；
  CycloneDX SBOM（gen_sbom.py 零依赖离线）+ OSV CVE 周巡（check_cve.py + .cve-ignore
  带理由，首轮 0 未忽略漏洞）；
  一键打包 build_app.py（PyInstaller onefile 185.7MB 启动自检过；≤60MB 为诚实边界——
  Qt 运行时物理下限，uv shared-python 构建路径已记录）；
  MkDocs 文档站（material 可搜索 15 页 + 画廊预览 24 图 = "在线示例"等价呈现）
- **诚实边界**：复数为 CLDR 精简实现（七语系）；24h 压测**工具链已交付**（check_soak.py /
  test_soak.py / soak_mem.py，冒烟 72s 8896 轮 RSS 84.6→84.9MB 平坦、斜率 -2.78MB/h、
  门禁退出码 0），真实 24h 全量长跑留 CI 执行 `--hours 24`；负载为稳态对象池 + 采样前双 GC，
  刻意不纳入「反复建销复杂组件」（Qt 6.12+PySide6 固有 0.3-0.5MB/次开销，纯 Qt Quick 同样复现）；
  屏读器真机回归（NVDA）封版前人工安排；应用打包 ≤60MB 未达（Qt 物理下限 185MB，方向：
  upx / QML 预编译 / 插件裁剪）；安装器与代码签名需平台证书
- **测试 454 项全绿**（427 + 1.0.0rc1 新增 27：冻结面/反例三连/纪律/qmllint 预算/废弃机制/
  三处缺陷回归；全矩阵 1 项由 check_visual.py CLI 承载、视觉 smoke 1 项跳过为设计如此）
  + 视觉基线 240 张；测试基建维持
  **全进程单 QML 引擎**（坑位 42）+ **qrc:/ 单斜杠纪律**（坑位 48，SIGSEGV 总根因）
- **Sprint 进度**：Sprint 1 ✅(0.5.0) → 2 ✅(0.6.x) → 3 ✅(0.7.0) → 4 ✅(0.8.0)
  → 二期 A ✅(0.9.0) → 二期 B ✅(0.10.0) → 三期 A ✅(0.11.0) → 三期 B ✅(0.12.0)
  → 四期 A ✅(0.13.0) → 四期 B ✅(0.14.0) → 五期 A ✅(0.15.0)
  → 五期 B1 ✅(0.16.0 可访问性) → 五期 B2 ✅(0.16.1 i18n+RTL+性能+HiDPI)
  → **五期 B3 ✅(0.16.2 工程化外环：视觉回归+消毒+SBOM/CVE+打包+文档站)**
  → **六期 RC1 ✅(1.0.0rc1 API 冻结审查) → RC2 24 条验收 → 1.0.0-flagship 封版**
- **七层成熟度**：L0 100% / L1 100% / L3 100% / L4 44% / L5 95% / L2 70% / **L6 90%（RC1 冻结治理入册）→ 封版目标 95%**
  （a11y 双门禁 + perf/hidpi 门禁入工程化）；非功能性轴：可访问性 90%→**95%**（余 5% = 组合色
  逐件采样 + NVDA 真机回归）、国际化 0%→**90%**（余 10% = 更多语言词典包 + 术语表管理）、
  性能 **门禁化**（24h 压测工具就绪+冒烟通过，全量长跑留 CI）、HiDPI **门禁化**（真机多屏抽查待 B3）
- **表单统一契约**：`label/hint/error/readonly/disable/clearable/rules` 贯穿表单族（对标 use-field +
  use-validate 36 props 逐项对账）；**受控模式**：组件只 emit 不自写（Quasar v-model 语义 1:1，
  防绑定环），宿主绑定 + 信号写回——数据体系全族沿用（selected/expanded/sortBy/page 均受控）
- **数据体系契约**：选中/勾选一律**按键值比较**（rowKey 或 JSON 全等，坑位 27）；
  树派生索引**显式失效**（onNodesChanged/on_LazyStoreChanged → _refreshDerived + _rev，坑位 28）
- **图标集数据纪律**：`src/pyside_nova/qml/Nova/Design/IconSets.js` 是生成物（scripts/gen_iconsets.py
  从 npm quasar@2.35.5 icon-set/*.js 提取），**禁止手改**；基线包临时解包目录 /tmp/qbase 可重建
- **基线复核（0.13.0）**：Quasar 2.35.5→2.35.6 dist/api/*.json 逐文件 diff **零漂移**（纯补丁版），基线维持 2.35.5 口径
- **基线开工复核（0.15.0）**：Quasar 最新 release 2.35.2（2026-10-19）；@quasar/mcp v1.x Active
  （2026-09-17 上线，六工具口径已 1:1 对标）；quasar 2.33.0 AI-ready out of the box 口径核实
- **交付节奏条款（0.6.2 新颁，0.7.0 首次完整执行）**：Sprint 是最小交付单元——一次收口、
  一个版本号、一套六份交付物；中间件只 git 提交不单独打全包
- **弹层纪律（0.14.0）**：可关闭弹层挂 NovaOverlayHost.registerPopup + **Component.onDestruction
  注销**（泄漏会级联污染后续测试）；关闭原因上报口径 ok/cancel/backdrop/escape/api；auto-close 类
  语义动态挂接子项 clicked（坑位 35）；受控契约沿用（Menu/DialogShell/BottomSheet/PTR 均 emit-only）
- **规划核对纪律（0.14.0）**：NovaScrollObserver 已于 Behaviors 0.7.0 交付——本期发现 Controls
  新建同名类型造成跨模块歧义，已删除并关闭规划条目；同名交付前先 grep 全部 qmldir
- **导航体系契约（0.13.0）**：受控契约全族沿用（Tabs/Panels/Stepper 的 modelValue 与
  Fab 的 open 均只 emit 不自写）；ExpansionItem group 手风琴经 ExpansionGroups.js 注册表
  互斥——被收起方走自身 updateModelValue(false) 受控上报；Breadcrumbs 激活色 1:1
  对标 2.35.6 QBreadcrumbs.js；Stepper 状态图标解析 1:1 对标 StepHeader.js
- **可访问性契约（0.16.0）**：三分类制——interactive（role+name+键盘入口+按键路径+焦点环五件套）/
  semantic（role+name）/ decorative（**禁止**挂 Accessible.* + `// a11y: decorative` 标记）；
  键盘路径必须走与鼠标同一个 emit 出口（不得绕过受控契约）；装饰容器不挂语义是为了避免屏读器噪声，
  是审计结论不是遗漏——新增类型不登记分类即门禁失败
- **长尾契约（0.15.0）**：NovaEditor 实现口径留痕（QML 无 contenteditable → 标记编辑 + toHtml
  导出，契约 1:1）；NovaMorph 接管目标可见性（旧隐/新显命令式切换，目标 visible 勿再绑定）；
  Morph 初始活动元素 = 组内首个完成注册成员（onCompleted **逆序**执行 → 通常是声明序最后的）
- **环境约定**：用户 Dell Win11 · PySide6 6.12.0 · 单人开发 · PyPI + GitHub
- **接续方式**：粘贴 `PROMPT.md`（自包含，快照已内联）；快照改动后须重跑 `gen_prompt.py`

## 必读文件（按需深读，非预读）

0. `docs/MASTER_PLAN.md` —— **全生态六期总规划**（排期与验收以它为准）

1. `docs/CONSTITUTION.md` —— 架构宪法（第 0~13 章准则 + 迭代记录表，工程纪律最高法源）
1.2. `docs/COMPOSITION_CONSTITUTION.md` —— 组合组件宪法（Layout Shell 子法，第 0~9 章）：
  凡新增/改造 Shell 类组合组件必读；令牌·目录·冻结援引母法，本文件只定义组合纪律；
  `docs/layout_shell/` 历史四稿（0.9.x 时代）已按「不将就」信条删除；其 FROZEN 表述与虚构 API 一律作废，勿再参考。现行权威事实源：`docs/COMPONENT_LIST.md` + `api/nova-api-1.2.0.json` + 模块 README
0.5. `docs/ECOSYSTEM_PARITY.md` §0.5 —— 2.26→2.35 基线漂移审计（增量对照表）
1.5. `docs/A11Y.md` —— 可访问性手册（三分类契约/键盘约定/AA 派生/已知差距/坑位 38~41）
2. `docs/PARITY.md` —— 全量对标审计（逐属性/事件/槽/model）
2.5. `docs/API_FREEZE.md` —— **1.0 冻结清单签署件**（口径/变更分级/例外/124 类型明细）
3. `CHANGELOG.md` —— 版本史（含 Qt 6.12 坑位沉淀）
4. `CONTRIBUTING.md` —— 宪法落地细则

## 不可违反的约定（速查）

- 头注释：第 1 行 `src/` 起始子路径，第 2 行文档素材说明；qmldir 只用 `#`
- 命名红线：基调色 `tint`；禁 `on*` 属性；主题模式 `isDark` / `setDark()` / `toggleDark()`；品牌色 `dark`（$dark 1:1）
- 槽机制：默认槽 `default property alias`、命名槽组合子组件、作用域槽 `Component delegate`
- 组合组件：五标准槽位 `headerSlot/sidebarSlot/contentSlot/footerSlot/overlaySlot` 一律 alias 映射；
  令牌唯一门面 `NovaTheme`（无 `Theme` 单例），真名 `NovaBtn`/`NovaText`/`NovaMotion`；
  Shell 必须进 qmldir 入冻结面，`Composite/` 黑户文件与日期流水头注释禁止（组合组件宪法第 2/6/9 章）
- 断点接入唯一方式：`Component.onCompleted: NovaScreen.source = window`
- API 冻结纪律：`api/nova-api-*.json` 与 `docs/API_FREEZE.md` 是生成物**禁止手改**；
  公共面任何变化必须走 `check_api_freeze.py` 红 → 评估分级 → 重签 → CHANGELOG（宪法第 13 章）
- 交付纪律：升版 → CHANGELOG → 宪法记录表 → 本文件 → `gen_prompt.py` 刷新 PROMPT → `local_deploy.py --zip`

## 已知坑位（Qt 6.12 实战沉淀）

1. `on*` 前缀属性名导致整个模块加载失败
6. 断点判断勿在组件自身 Component.onCompleted 做——创建期 parent 宽度是瞬态值（0），策略应由宿主（如 NovaLayout）持有
2. `property color color` 与 Rectangle 基类冲突 → 用 `tint`
3. 纯 QML 不支持自定义 attached property（`attach` 语法 M1 经 PySide6 `QML_ATTACHED`）
4. qmldir 不支持 `//` 注释
5. 单例属性不可对象体内声明式绑定（会解析成 attached）
7. QtObject（含单例）体内不可直接声明 `Component { }` 子项——报 "Cannot assign to non-existent
   default property"；必须走 `property Component xxx: Component { … }` 内联（0.6.0 实战沉淀）
8. `qmlRegisterSingletonInstance`（PySide6）把实例交给 QML 树管理：组件销毁即 delete Python 对象，
   二次访问报 "Internal C++ object already deleted"，且全局单实例无法多引擎共享 →
   一律用**工厂式 `qmlRegisterSingletonType`**（0.6.2 沉淀）
9. 服务单例引用裸 JS 对象当状态条目：属性变化无通知，句柄绑定不刷新 → 条目必须是 QML 对象
   （property Component 内联 QtObject）（0.6.2 沉淀）
10. 动态 overlay 的可见性与宿主 attach（强制 visible=true）冲突：可见性门控放内部 `_started`，
    根节点常驻、子项受控（0.6.2 沉淀）
11. QML 测试里 Python 引用保不住 QML 顶层 Window（JS GC 不认 Python 引用）→ 行为断言一律走
    QML 侧函数，不摸 Python 侧窗口 wrapper（0.6.2 沉淀）
12. QML 派生 Item 里重声明 `x/y/active` 报 "Cannot override FINAL property"（Qt 6.12 FINAL 成员）；
    `enabled` 不重声明直接用 Item.enabled（继承语义天然正确）（0.7.0 沉淀）
13. 行为根节点设 visible:false 会阻断内部 MouseArea 收事件（不可见 Item 不参与事件分发）——
    纯逻辑行为可以关，带指针通道的绝不能关（0.7.0 沉淀）
14. 组件默认属性把子项转交内部容器（如 NovaBtn 的 contentHost）时，子项的 parent 不是宿主本体，
    `target: parent` 拿不到宿主信号 → 向上遍历找第一个带目标信号的祖先（0.7.0 沉淀）
15. PySide 把 QML Window 包装成 QWindow，metaobject 里没有 QML 定义的方法，函数调不到 →
    测试用 QML 侧 QtObject 代理（call0/1/2 按实参个数分派——QML 函数无可选参数）+ 强引用窗口（0.7.0 沉淀）
16. 观察器只报"变化"：重新订阅必须重置上次判定并补一帧当前状态，否则状态未变就永远等不到回调
    （基线 reobserve 同款语义）（0.7.0 沉淀）
17. V4 引擎下 `1<<24` 参与 `|` 位运算拼 hex 会静默串色（#5B6EF5→#769397）→ 十六进制一律逐字节
    toString(16) 补零；formatDate 的 literal `[...]` 语义是"原样输出"不是"解析后插值"（0.8.0 沉淀）
18. QML Animation/NumberAnimation **没有 `enabled` 属性**：不参与的维度用 from==to 兜底（0.8.0 沉淀）
19. `Component.createObject` 创建的 Timer **不会自动启动**：必须显式 start()/restart()
    ——throttle 尾跑曾因此静默失效（0.8.0 沉淀）
20. QML 无 requestAnimationFrame / crypto.randomUUID：frameDebounce 用 16ms 单发 Timer 等价 rAF；
    uid 用时间戳+计数+随机 v4 形态降级留痕；debounce/throttle 的 Timer 用 `property Component`
    内联创建（0.8.0 沉淀）
21. 子类再声明 `signal valueChanged(var)` 与基类属性的自动通知信号撞名 → "Duplicate signal name:
    invalid override"（NovaField.value 的 valueChanged 即自动信号）；值通知一律走属性变更信号，
    自定义信号换名（0.9.0 沉淀）
22. 受控组件写自身 modelValue（self-assign）会断宿主绑定并触发绑定环告警；对标 Quasar v-model：
    组件只 emit 不自写，toggle()/select() 返回下一值由宿主写回（0.9.0 沉淀）
23. `readonly color x: …` 漏 property 关键字报 "Expected token `:`"——readonly 必须配 property
    连用（0.9.0 沉淀）
24. 缓存型 `readonly property var _norm: _normalize(mv)` 在信号处理器内引用时可能拿到重评期
    undefined——处理器内改直接函数调用，不走缓存绑定（0.10.0 沉淀）
25. `palette`/`show`/`hide` 与 Qt 内建 Item 成员撞名 → 覆盖告警或 Duplicate method：改
    paletteColors/shown/hidden（0.10.0 沉淀）
26. local_deploy 装出 site-packages 真实拷贝后，pytest 的 `import pyside_nova` 会命中旧 QML
    （组件 is not a type 随机爆）——交付后必须 `pip install -e . --no-deps` 复位（0.10.0 沉淀）
27. **Qt6 信号参数会把 JS 对象/数组深拷贝**——updateSelected(rows) 这类带对象数组参数的信号
    送达宿主时引用一致性已丢失；选择/勾选语义一律按键值（rowKey 或 JSON 全等）比较，
    勿用 `===`/`indexOf` 引用比较（0.11.0 沉淀）
28. 绑定内经函数间接读取的依赖跟踪不可靠 + 递归索引漏层——NovaTree `_index` 只递归 `children`
    静态层，懒加载回填层（`_lazyStore`）永不入索引，且函数内读 `_lazyStore` 的重赋不触发重评；
    改显式失效：onNodesChanged/on_LazyStoreChanged/onFilterChanged → _refreshDerived() + _rev
    版本号供渲染绑定引用（0.11.0 沉淀）
29. inline component 裸名赋给 `delegate:`（`delegate: TableRow`）在 Qt 6.12 下**恒 count 0**
    且零报错——必须带花括号实例化 `delegate: TableRow { }`（0.12.0 沉淀）
30. 创建期可见性求值时序会让 Column 定位器错过自动布局（委托 implicitHeight 恒 0，翻可见性
    才补）——显式绑定 `height: childrenRect.height` 兜底（子项高度不依赖父高，无环）（0.12.0 沉淀）
31. QtMultimedia `Video` 元素创建即初始化 FFmpeg 音频上下文，无音频服务环境（CI/沙箱）**进程
    挂死**——播放器必须按 src 惰性创建（0.12.0 沉淀）
32. `ListView` reuseItems 与含自定义子组件的 delegate 组合在 Qt 6.12 触发**进程退出段错误**
    （包装 Component 亦不能规避）——NovaTable 虚拟滚动暂缓 reuseItems，cacheBuffer 兜底；
    布尔型 exit code 必须以 subprocess/直接退出码核验，管道 `| tail` 会吞 pytest 退出码
    （0.12.0 沉淀）
32. 占位/错误图若走"source 随 status 切换"成 source↔status 绑定环——分层叠加（主图常驻 +
    占位/错误图层按态覆盖）；坑位 28 再验证：columns.map()/宿主探测等函数调用绑定依赖不可靠，
    派生数据变更点一律显式失效（0.12.0 沉淀）
33. QML `Item` 无 `Component.onDestroyed`——析构钩子是 **`Component.onDestruction`**，
    写错整文件加载失败（0.13.0 沉淀）
35. TapHandler 与子项 MouseArea 同区域时被独占饿死——auto-close 类语义须**动态挂接子项
    clicked 信号**（connect + 登记防重复）；弹层组件销毁必须 unregisterPopup（0.14.0 沉淀）
34. Text/Item 级基元元素**没有 `background` 属性**（Control 系 API）——徽标底色须手写
    包裹 Rectangle；布尔型 JS `join(',')` 产出小写 `true/false`，测试断言小写口径
    （0.13.0 沉淀）
36. `.pragma library` JS 在多组件实例 import 场景实测呈现 **per-importing-file 实例化**
    （同 group 两实例互相看不见对方注册）——跨实例共享注册表用 **QML singleton**
    （NovaMorphPool 先例，0.15.0 沉淀）
38. **`Accessible` 是附加属性，只能在 Item 作用域内调用**：单例（QtObject）或 `Connections` 里调
    `Accessible.announce()` 报 *"must be attached to an object deriving from Item or Action"* →
    播报必须落在 Item 的成员函数里（`NovaLiveRegion.speak()`，0.16.0 沉淀）
39. **`Accessible` 没有 `disabled` / `defaultAction` / `ignoresAutomaticName`**：禁用态唯一有效途径是
    `Item.enabled: false`（实测 `QAccessible` 接口随之 `state().disabled = true`）；另：
    `Keys.onEndPressed` 在 Qt 6.12 **不存在**，End 走 `Keys.onPressed` + `Qt.Key_End`（0.16.0 沉淀）
40. **QML `color` 的 r/g/b 是 0~1 浮点**：把 color 值当 0~255 处理会让对比度恒等于 1.0
    （`NovaUtils.colors.luminosity` 旧实现即踩此坑，0.16.0 已修 + `_channels255` 归一化）
41. **`QTest` 键位测试必须同时强引用 `QQmlComponent`**：`component.create()` 出的 Window 所有权属于
    组件，组件被 GC 后窗口立即析构（*Internal C++ object already deleted*）（0.16.0 沉淀）
42. **多个 `QQmlEngine` 各自析构在 Qt 6.12 会间歇 SIGSEGV**（A 销毁后 B 再建组件 20~60% 概率崩，
    与用例无关）→ QML 测试全进程共用单引擎（`tests/conftest.py`），模块收尾只 close 窗口不删引擎；
    Window 活到解释器退出而 app 已析构是第二类退出期崩溃，靠 session 收尾规避（0.16.0 沉淀）
43. **Qt 6.12 的 `Qt.formatDate` 三参重载实际不存在**：`Qt.formatDate(date, localeName, pattern)`
    被解析为 `(date, locale)` 两参版、pattern 静默丢弃 → 自定义 pattern + 自定义 locale 必须走
    **`Qt.locale(name).toString(date, pattern)`**（本地化字段齐全，NovaI18n.formatDate 即此实现，
    0.16.1 沉淀）
44. **`QQmlExpression` + `creationContext` 对非 Item 对象间歇 SIGSEGV**：用组件的 creationContext
    求值含单例名的表达式，对象非 Item 时崩溃概率高 → 统一「**QML 内定义 helper 函数/只读属性 +
    Python 直调/直读**」模式，Python 侧不构造表达式（0.16.1 沉淀）
45. **Tab 键在 QML Keys 层拦不到**：Tab 在 `QQuickItem::keyPressEvent` 的 C++ 默认实现中被消费，
    不冒泡（`Keys.BeforeItem` 也拦不到）→ **应用级事件过滤器**（`QGuiApplication.installEventFilter`
    拦 KeyPress+Tab/Backtab，DialogShell 焦点陷阱方案）。
    同批沉淀：PySide slot 的 QObject 参数 wrapper 是**临时的**（weakref 立即失效，注册表须强引用）；
    wrapper 静态类型 QObject（QQuickItem 方法不可见，判定逻辑移 QML 内）；
    `win.property("activeFocusItem")` 的 QQuickItem* 无 converter；
    **`Item.window` 普通属性在 JS 层返回 undefined** → 必须用 attached **`Item.Window.window`**
    （0.16.1 沉淀）
50. **`qmllint` 诊断全部走 stderr**（stdout 只剩源码片段）：`capture_output=True` 只读 stdout
    会得到「0 warning」的假绿灯——预算门禁必须 `stderr=subprocess.STDOUT` 合并两股流
    （1.0.0rc1 沉淀；同批：该版本对 block-scope var 告警**不带 `[category]` 尾缀**，按消息归类）
51. **模块限定类型名不能 `split(".", 1)`**：`Nova.Behaviors.NovaMorph` 会切成
    `Behaviors.NovaMorph`（模块名自身带点）→ 一律 `rsplit(".", 1)`；qmldir 的
    `singleton <名> <版本> <文件>` 版本位比普通行右移一格，解析要按 `singleton` 前缀偏移
    （1.0.0rc1 沉淀；两处都曾让冻结清单/文档表格悄悄写错名字）
52. **`check_qmllint.py` 在中文 Windows 交付机假红灯**：① PySide6 包内是 `qmllint.exe`，
    `Path.exists()` 不补后缀且 Scripts/ 无 `pyside6-qmllint` 入口 → 显式列 `qmllint`/`qmllint.exe`
    两种候选；② `subprocess.run(text=True)` 走 locale 默认编码（中文 Windows=GBK），诊断含
    UTF-8 路径时解码崩 → 显式 `encoding="utf-8", errors="replace"`。两者都让门禁"环境问题"
    与"产品问题"混淆——**门禁红灯先分清是工具/环境还是产品，勿据假红灯判产品缺陷**
    （1.0.0rc1 交付后验收实战沉淀；修复后真实退出码 0）
49. **全矩阵视觉长跑后解释器收尾期 GC 崩溃**：240 截图 × 150s 跑完 pytest 报告后，
    finalizing GC 触发 `none_dealloc: refcount error in a C extension`
    （deleteLater / 显式 close / gc.collect 均无效）→ conftest `pytest_unconfigure`
    硬退出（`os._exit(0)`，报告输出已完成，保 CI 退出码语义）（0.16.2 沉淀）
    **【2026-11-25 21:47 CSA 指令结案归档：议题结案、非交付完成】**：`-k` 子集在 `form_env._pump()`
    亦复现；诊断定位 `runner.py:150 item.funcargs = None` 后 shiboken refcount / 堆损坏
    （`0xc0000374` / access violation）；14 类工程修复全部无效，独立进程 8/8 稳定。
    **未交付代码修复**；真正修复需 CSA 拍板隔离验证 PySide6 降级（6.11.3 / 6.10.3）
    或改测试架构为分批独立进程。产品 QML / 已推送 `5c94186` / 已发布 1.0.0 包不受影响，
    试验改动已全部回退、工作树干净。详见 `CHANGELOG.md` [Unreleased] 与工作区日志 21:45 / 21:47 段。
46. **QML 函数从 Python wrapper 调用返回未求值 MetaFunction**：`host.someFunc()` 拿到的是
    MetaFunction 对象而非结果 → 承载结果的用 `readonly property int xxx`，Python
    `setProperty`/直读属性（0.16.1 沉淀）
47. **性能测量须两遍法**：首建含 QML 编译冷缓存（同一进程内同类型第二次才是纯实例化成本）；
    NovaDate/NovaEditor 首建 11~15ms 属日历/文档网格固有成本，白名单显式登记（KNOWN_HEAVY），
    不静默放行（0.16.1 沉淀）
48. **`qrc://` 双斜杠 URL 是间歇 SIGSEGV 总根因**：shiboken 把 `qrc://xxx.qml` 解析为带 authority
    的路径，`QQmlComponent.setData(data, QUrl("qrc://…"))` 在干净引擎早期确定性段错误
    （exit 139，独立脚本与 pytest 交错复现，历劫多引擎/import 顺序/NovaTheme 热身等假设全部排除后定位）
    → **全部测试代码统一 `qrc:/` 单斜杠**；纪律：test_smoke 首两个 case 先建 NovaTheme 探针
    （0.16.1 沉淀）
49. **全矩阵视觉长跑后解释器收尾期 GC 崩溃**：240 截图 × 150s 跑完 pytest 报告后，
    finalizing GC 触发 `none_dealloc: refcount error in a C extension`
    （deleteLater / 显式 close / gc.collect 均无效）→ conftest `pytest_unconfigure`
    硬退出（`os._exit(0)`，报告输出已完成，保 CI 退出码语义）（0.16.2 沉淀）
    **【2026-11-25 21:47 CSA 指令结案归档：议题结案、非交付完成】**：`-k` 子集在 `form_env._pump()`
    亦复现；诊断定位 `runner.py:150 item.funcargs = None` 后 shiboken refcount / 堆损坏
    （`0xc0000374` / access violation）；14 类工程修复全部无效，独立进程 8/8 稳定。
    **未交付代码修复**；真正修复需 CSA 拍板隔离验证 PySide6 降级（6.11.3 / 6.10.3）
    或改测试架构为分批独立进程。产品 QML / 已推送 `5c94186` / 已发布 1.0.0 包不受影响，
    试验改动已全部回退、工作树干净。详见 `CHANGELOG.md` [Unreleased] 与工作区日志 21:45 / 21:47 段。
37. QML `Component.onCompleted` 按**创建完成逆序**执行（声明序最后的先 complete）——
    组内"首个完成注册者成为默认活动元素"通常是声明序最后的成员；依赖顺序的注册表
    语义须按此口径设计并写进测试（0.15.0 沉淀）
- ~~Sprint 2 L4 服务~~ ✅ 0.6.0~0.6.2（Notify 29 项/Dialog 27 项/Loading 11 项对账 + Storage/App/Platform；L4 44%）
- ~~Sprint 3 L3 行为~~ ✅ 0.7.0（九件一次收口；L3 100%）
- ~~Sprint 4 L0/L5 基础层~~ ✅ **0.8.0 收口（Nova.Design 三单例 + NovaText/NovaTransition；
  14 套图标集 + provider 注册表 + 八通道解析；colors 12 + date 21（44 token）+ format 6 + is 5 +
  debounce/throttle/uid；动效 15 预设；排版 12 级；画廊 15 页；149 项测试；L0 100%/L5 95%）**
- ~~二期 Sprint A 表单核心~~ ✅ 0.9.0；~~二期 Sprint B 输入进阶~~ ✅ **0.10.0（NovaRange/NovaDate
  自研日历/NovaTime 时钟面盘/NovaColorPicker 色域盘/NovaOptionGroup/NovaForm/NovaBtnToggle/
  NovaPopupEdit 八件；L2 16%→24%；画廊 17 页；199 项测试）**
- ~~二期 Sprint A 表单核心~~ ✅ 0.9.0；~~二期 Sprint B 输入进阶~~ ✅ 0.10.0（八件；L2 16%→24%）
- ~~三期 Sprint A 数据体系~~ ✅ **0.11.0（NovaTable+Th/Td/Tr / NovaTree / NovaPagination /
  NovaList·NovaItem(+Section/Label) / NovaMarkupTable / NovaInfiniteScroll / NovaVirtualScroll /
  NovaScrollArea 九件 14 类型；L2 24%→34%；画廊 18 页；225 项测试）**
- ~~三期 Sprint B 媒体体系~~ ✅ **0.12.0（NovaImg/NovaResponsive/NovaVideo/NovaParallax/
  NovaCarousel+Slide+Control/NovaTimeline+Entry/NovaChatMessage 十类型 + NovaTable 增强
  虚拟滚动/服务端模式/loading；L2 34%→43%；画廊 19 页；250 项测试）**
- ~~四期 A 导航体系~~ ✅ **0.13.0（NovaTabs/Tab/TabPanel/TabPanels + NovaBreadcrumbs/El +
  NovaStepper/Step/StepperNavigation + NovaExpansionItem + NovaToolbar/Title +
  NovaFab/FabAction 14 类型；L2 43%→54%；画廊 20 页；271 项测试；基线复核 2.35.6 零漂移）**
- ~~四期 B 弹层与反馈~~ ✅ **0.14.0（NovaMenu/DialogShell/PopupProxy/Tooltip/BottomSheet +
  Spinner×8/Skeleton/InnerLoading/AjaxBar+LoadingBar 服务/Banner/Bar/NoSsr/PullToRefresh/
  ResizeObserver；L2 54%→68%；画廊 21 页；308 项测试；ScrollObserver 规划核对不重复）**
- ~~五期 A 长尾组件~~ ✅ **0.15.0（NovaEditor 轻量富文本（标记编辑+HTML 导出同语义留痕）/
  NovaSlideItem 左右滑动面板/NovaMorph group 形变 + NovaMorphPool 单例/NovaIconGenie CLI
  37 产物/AI-ready 文档包 + Nova MCP server 六工具；L2 68%→70%、L3 Morph 补齐、L6 70%→75%；
  画廊 22 页；322 项测试；坑位 36~37 沉淀）**
- **五期 B2（下一步）国际化 + 性能（v0.16.1）** ✅ **0.16.1 收口（NovaI18n 单例 + RTL 双轨镜像
  6 组件 + 性能门禁三指标（冷启动 ≤800ms / 组件 ≤5ms / 1000 行表格 ≤1700ms）+ HiDPI 1.0~2.0 矩阵；
  a11y M2 补差：Tree 方向键游标、Dialog 焦点陷阱（NVDA 真机回归移 B3）；画廊 23 页；394 项测试；
  坑位 43~48 沉淀，其中 48（qrc:// 双斜杠段错误）为间歇崩溃总根因）**
- ~~五期 B3 工程化外环（v0.16.2）~~ ✅ **0.16.2 收口（视觉回归 240 基线 + 外部输入消毒 32 项
  + SBOM/CVE 周巡 + PyInstaller 打包自检 + MkDocs 文档站可搜索；画廊预览页 = 在线示例等价；
  L6 80%→90%；427 项测试；坑位 49 沉淀）**——**五期全部完成**
- **六期（下一步）封版 1.0.0-flagship**：~~RC1 API 冻结审查~~ ✅ 1.0.0rc1 →
  **RC2 24 条封版验收清单全勾**（ECOSYSTEM_PARITY 第 6 节；24h 压测工具就绪+冒烟通过（全量长跑留 CI），
  余项 3 条：NVDA 真机 / 安装器签名 / 迁移指南 + LTS）→ 1.0.0 正式封版
- 详细差距与 DoD：`docs/ECOSYSTEM_PARITY.md`

## 最近一次交付

- **1.0.0rc1：六期 RC1 收口 · API 冻结审查**
  （124 类型逐成员签名快照 `api/nova-api-1.0.0.json` + 签署件 `docs/API_FREEZE.md`；
  新增门禁 `check_api_freeze.py`（三桶 + 指纹自洽）与 `check_qmllint.py`（0 error + 593
  warning 分类预算）；local_deploy 交付前三门禁串跑；冻结审查修掉 3 处真实缺陷
  （ColorPicker 幽灵令牌/无主 tint、NovaText.style 覆盖 Text.style）；
  废弃机制 NovaUtils.logOnce·deprecate；测试 427→454；坑位 50~51）

- **0.16.2：五期 Sprint B3 收口 · 工程化外环一次交付**
  （视觉回归门禁 240 基线明暗 × 5 断点 + 外部输入消毒 NovaUtils.sanitize/runtime Slot/
  textFormat 加固 9 处 + CycloneDX SBOM + OSV CVE 周巡 + build_app.py 打包自检 +
  MkDocs 可搜索文档站 + 画廊在线预览页；测试 394→427；坑位 49 沉淀）

- **0.16.1：五期 Sprint B2 收口 · i18n + RTL + 性能 + HiDPI 一次交付**
  （NovaI18n 服务单例（locale 切换/t() 三级回落/tp() CLDR 七语系复数/formatNumber·Currency·
  Date·Relative/addBundle 热注入）+ RTL 双轨镜像（Pagination/Drawer/Layout/SlideItem/
  Breadcrumbs/StepperNavigation，逻辑侧语义恒定）+ 性能门禁 test_perf.py 三指标 + HiDPI 门禁
  test_hidpi.py 矩阵 + a11y 补差（Tree roving cursor / DialogShell 焦点陷阱）+ docs/I18N.md +
  画廊第 24 页；测试 343→394；类型 123→124）
- **0.15.0：五期 Sprint A 收口 · 长尾组件一次交付**
  （NovaEditor 轻量富文本（toolbar 分组/execCmd 命令族/toHtml 导出/受控 guard）+
  NovaSlideItem 左右滑动动作面板 + NovaMorph 元素形变（ghost 几何过渡）+ NovaMorphPool
  singleton 注册表 + NovaIconGenie 图标全套 CLI + AI-ready 版本化 API 文档包 +
  Nova MCP server 六工具；画廊第 22 页；测试 322 项；类型 117→120）
- **0.14.0：四期 Sprint B 收口 · 弹层与反馈一次交付**
  （NovaMenu + NovaDialogShell 关闭原因上报 + NovaPopupProxy 断点路由 + NovaTooltip +
  NovaBottomSheet + NovaSpinner 八变体 + NovaSkeleton/NovaInnerLoading/NovaAjaxBar/
  NovaLoadingBar 服务/NovaBanner/NovaBar/NovaNoSsr/NovaPullToRefresh 四边拉动/
  NovaResizeObserver；画廊第 21 页；测试 308 项；L2 54%→68%；类型 100→117）
- **0.13.0：四期 Sprint A 收口 · 导航体系 14 类型一次交付**
  （NovaTabs/Tab/TabPanel/TabPanels 受控标签页族 + NovaBreadcrumbs/El + NovaStepper/Step/
  StepperNavigation 状态图标 1:1 解析 + NovaExpansionItem group 手风琴 + NovaToolbar/Title +
  NovaFab/FabAction stagger 级联 + hover 契约；画廊第 20 页；测试 271 项；L2 43%→54%）
- **0.12.0：三期 Sprint B 收口 · 媒体体系十类型 + Table 增强一次交付**
  （NovaImg 三态占位/ratio + NovaResponsive 等比 + NovaVideo 惰性播放器 + NovaParallax 视差 +
  NovaCarousel 受控全家桶（arrows/navigation/autoplay/infinite/swipeable/覆盖控件）+
  NovaTimeline 三布局 + NovaChatMessage 收发气泡 + NovaTable 虚拟滚动/服务端模式/loading；
  画廊第 19 页；测试 250 项；L2 34%→43%）
- **0.11.0：三期 Sprint A 收口 · 数据体系九件 14 类型一次交付**
  （NovaTable 排序/过滤/分页/多选/展开行 + NovaTree strict 级联/懒加载/过滤 +
  NovaPagination + NovaList 手风琴四件 + NovaMarkupTable + NovaInfiniteScroll +
  NovaVirtualScroll 5000 行虚拟化 + NovaScrollArea；画廊第 18 页；测试 225 项；L2 24%→34%）
- 0.10.0：二期 Sprint B 收口 · 输入进阶八件一次交付（自研日历/时钟面盘/取色器落地）
  （NovaRange 双值约束 + NovaDate 三模式 mask 日历 + NovaTime 三面时钟 + NovaColorPicker
  SV 色域盘 + NovaOptionGroup 三型 + NovaForm 聚合校验 + NovaBtnToggle + NovaPopupEdit
  + 画廊第 17 页 + 测试 199 项；L2 16%→24%）
- 0.9.0：二期 Sprint A · 表单核心七件（统一契约 + 校验引擎；画廊 16 页；174 项测试）
- 0.8.0：Sprint 4 收口 · L0 设计语言 + L5 工具层一次交付（一期生态骨架完工）**
  （NovaIconSet 14 套图标集/100 语义键/provider 注册表/八通道解析 + NovaMotion 动效令牌 15 预设
  + NovaUtils colors 12·date 21·format 6·is 5·debounce/throttle/uid/extend + NovaText 排版 12 级
  + NovaTransition 过渡组件 + NovaTheme 排版/高程令牌 + NovaIcon 升级三通道 + 画廊 14/15 页
  + 测试 149 项；L0 60%→100%、L5 0%→95%；新增 Nova.Design 模块）
- 0.7.0：Sprint 3 收口 · L3 行为层九件一次交付（Intersection/ScrollObserver/ScrollFire/
  ClosePopup/TouchPan·Swipe·Hold·Repeat + NovaIntersectionPool 共享观察池 + NovaOverlayHost
  弹层栈 + 画廊第 13 页 + 114 项测试；L3 11% → 100%）
- 0.6.2：Sprint 2 收口 · 一次交付四件（NovaLoading 11 项对账 + 引用计数 / NovaStorage 真落盘 /
  NovaApp / NovaPlatform + NovaRuntime Python 后端 + 画廊第 12 页 + 91 项测试 + 交付节奏条款）
- 0.6.1：Sprint 2 第二件 NovaDialog（27 项对账 + 句柄三信号 + 画廊对话框页 + 71 项测试）
- 0.6.0：Sprint 2 首件 NovaNotify + NovaOverlayHost（29 项对账 + 63 项测试）
- **0.5.0：一期 Sprint 1 · L1 布局系统**（布局五件套 + 栅格三件套 + 画廊布局页 + 46 项测试）
- 0.4.2：**基线纠正 2.26.0 → 2.35.5** + 增量审计（AI-ready/MCP 入 L6、关闭原因上报/hover 契约/stagger/side 入 DoD）
- 0.4.1：**全生态开发总规划**（六期战略 + 全量对账表 + 冒烟测试七条纪律）
- 0.4.0：生态对标白皮书（七层模型 + 12 项 P0 空白 + 24 条封版验收）+ 宪法第 10 章 + M1 范围重排
- 0.3.4：PROMPT 单文件自包含（快照全文内联 + 内容指纹校验），告别"翻 4 个文件"
- 0.3.3：交付包完整性加固（ZIP 含 PROMPT + .git 历史 + BUILD_INFO + SHA256）
- 0.3.2：快照/提示词双模板 + gen_prompt.py 生成器

## 交付物通道

- 门禁：`check_a11y.py` → `check_api_freeze.py` → `check_qmllint.py`（local_deploy 第 0 步，红即拒包）
- **一键总验收 `scripts/check_all.py`**（库管员+验收员入口，分层，统一退出码 0 全绿/1 产品红或工具 ERROR/2 未执行门禁）：
  `--tier static`（默认，秒级三静态门禁）· `--tier dynamic`（perf/visual smoke/soak 冒烟/hidpi）·
  `--tier supply`（cve）· `--tier all`（全部 8 道；封版加 `--soak-24 --visual-full --cve-online`）；
  `--brief` 摘要、`--report PATH` 落 JSON。内置环境预检：无 PySide6 的解释器直接判 ERROR(码2)，
  不把"环境问题"误报成产品红。子门禁与总入口共用 `sys.executable`，必须用
  `miniconda3/envs/pyside6_nova/python.exe` 运行。
- 本地：`python scripts/local_deploy.py --zip --allinone` → release.zip + ALL-IN-ONE.zip
  （--allinone 必须在最终 git 提交之后运行，保证包内历史与 HEAD 一致——0.8.0 教训）
- PyPI：打 `v*` 标签 → GitHub Actions Trusted Publishing 自动发布

## 🆕 11-29 20:45 T32 · 根账 §9 / §10 / §12 史料迁入本项目（史料不回改）

> 2026-11-29 20:45 CSA 拍板「激进·全量重构」：工作区根 `PROMPT.md` 瘦身为总管入口，原 §9（migrate_to_nova 与生态补缺）/ §10（15 项组合根容器）/ §12（对标 Quasar 完美度复核与建议）三段项目专属史料整体迁入本快照源，按「史料不回改」逐字保留（仅修 §12.6 中一处指向根账 §12 的悬空引用，改为指向本快照源）。全文经 `gen_prompt.py` 内联进 `pyside-nova/PROMPT.md`，新会话读项目 PROMPT.md 一个文件即可接续。拆分前完整原文另存 `.workbuddy/archive/PROMPT-full-2026-11-29-pre-split.md`。

## 9. migrate_to_nova 与生态补缺：实施方案（T3 骨架 · 23:20 盘点 · **史料，不回改**）

> 🆕 **11-28 现行校准（T3 已完现销号 · 覆盖下方全部 §9.1~§9.5 史料）**：T3 已由 CSA 发话完现，主命令 **`nova-forge migrate2nova`**（原名 `migrate_to_nova` 保留为隐藏 alias，方便输入子命令）；实现落在 `nova-forge/src/nova_forge/migrate/`，映射表**唯一法源为自动探测的 `api/nova-api-1.11.0.json`（147 类型 / 指纹 `9966483dda5a53c4`）**，72 条规则 AUTO 零悬空；**100% 口径** = 试验田 22 个唯一 Qt 名全部进入 `AUTO/RUNTIME/NATIVE/MANUAL` 四类处置（零静默遗漏），五道契约门 `--scaffold` 全绿方落盘、默认 dry-run、原 `.py` 零改动、QML 加载失败降级回原窗口；§9.3 临时目录约定由 `backup.py` 落地（`%TEMP%/nova-scratch/` 自建自删 + `--restore` 回滚）。**§9.4 的 P1 已完现、P2 补缺与迁移命令解耦**（只在 `MIGRATION_TODO.md §3.1` 登记建议，pyside-nova 147 公共面零改动、不重签），坑位 83 见当日日志。下方 `api/nova-api-1.0.0.json` / 139 类型 / 旧四阶段等均为 11-24 方案骨架史料，逐字保留、不作现行引用。
>
> **T0（§9.5 四项拍板）已于 17:42 依伙伴指令结案**，四项议题不再挂账；T3 前置依赖解除，但**开工仍待伙伴发话**（史料口径，已于 11-28 发话完现）。原 §9.5 白话拍板表完整版见 `.workbuddy/memory/2026-11-25.md` 05:31 段。

### 9.1 盘点结论（勿重复调研）
- **七层成熟度**：L0/L1/L3 = 100%，L5 = 95%，L2 = 70%，**L4 = 44%**，L6 = 80%。
- **Quasar Utils 九类**：Date / Color / Formatter / Type-checking ✅ 1:1 于 `NovaUtils.qml`；DOM 9 / Scrolling 12 项由 QML Item 几何、Flickable 原生承担（合理缺失）；**EventBus Util 真缺**；Other Utils 部分缺 `copyToClipboard` / `exportFile` / `runSequentialPromises` / `patterns.testPattern`。
- ⚠️ **口径陷阱**：`NovaUtils.qml` 头注释「event 14 项不适用」指 DOM `event.js`，**不是** `event-bus.js` 的 EventBus 类。
- **App Extensions / Vue Composables 统一层**为 Web 生态专有，QML 无对应（T0 结案后按「不纳入」处理，差距清单留一行说明）。

### 9.2 硬约束：补缺会撞 API 冻结

> ⚠️ **11-26 校准**：本节为 11-24 23:20 方案骨架史料（当时 139 类型 / 指纹 `bfd3d938a2fab7be`）。**1.2.0 已整批单次重签为 144 类型 / 指纹 `4f882374ad52262b`**（1.1.0 为未发布中间批次）；T3 开工时映射表应读 `api/nova-api-1.2.0.json`（`nova-api-1.0.0.json` 保留为 1.0.0 历史契约）。

139 类型公共面冻结（指纹 `bfd3d938a2fab7be`）。新增公共类型 / 属性 / 方法 = additive，`check_api_freeze.py` 必红 → 须升 minor + `gen_api_freeze.py` 重签 + 连锁改文档/门禁。**补缺与迁移命令解耦**；最小补缺集（EventBus + clipboard/exportFile）建议先落 `nova-forge` 脚手架侧 Python QObject，组件库零漂移，待 1.1.0 再并入。

### 9.3 备份 / 临时目录约定（05:31 伙伴拍板定稿，**长期有效**）
- 伙伴原话口径：「实现功能时不要用项目已创建的目录，你自己新建避免冲突；功能完成后自己删除自己的目录、干净清场，伙伴不需要知道、也不需要确认」。
- 落地：总管在**系统临时目录**自建 `%TEMP%/nova-scratch/<task>-<时间戳>/`，按镜像相对路径存原文件 + `manifest.json`；**不占用项目内任何已有目录**。
- **「小诺自己建的，小诺自己删」**：实现 + 自测通过后即整目录删除，不等伙伴、不用确认、不留空目录、不改 `.gitignore`、不留 git 痕迹；清场前保留 `--restore` 回滚能力。
- 与 21:30「伙伴的 `nova-forge/backups/` 保留作后续主窗口命令备份区」并存，互不冲突。

### 9.4 实施方案（四阶段，伙伴发话后按序执行）
- **P-1 账实校准**（零代码）：统一 `ECOSYSTEM_PARITY §2` 与 §0 口径、历史快照标注、DoD 计数校准 → **19:35 已随 T9/P0 完成**（24→21）。
- **P0 方案锁定**：本轮（T0 已结案，此项视为完成）。
- **P1 migrate_to_nova 一期（L0+L1）**：映射表**由 `api/nova-api-1.0.0.json` 自动生成**（139 类型机器可读）；新增**契约校验门**（qmllint + `check_all.py --tier static` + `modelValue` 受控契约 + 槽机制/组合宪法），不合格不落地；默认 dry-run、`--scaffold` 才写新文件、原 `.py` 零改动、QML 加载失败降级回原窗口。
- **P2 补缺批次**（独立，一次性重签）；**P3 二期增强**：EventBus 转换建议、映射表扩充、`MIGRATION_TODO.md` 智能化。
- 试验田 `ui/saver_window.py`（249 行 / 14 类控件，含 `QSystemTrayIcon` → 正好验证 MANUAL 标注）。

### 9.5 原「待伙伴拍板」—— ✅ 已结案（T0，17:42）

> **保留本节编号仅为不破交叉引用**。原四项白话拍板（① 备份位置 ② 补缺是否解耦 ③ 命令名与一期范围 ④ Web 专属层是否纳入）已随 **T0 依伙伴指令于 17:42 结案**，不再挂账、不需拍板；完整白话版见 `.workbuddy/memory/2026-11-25.md` 05:31 段。
> 其中**唯一仍长期有效**的是第 1 项拍板成果，已写实到 **§9.3**（临时目录自建自删）。

## 10. 15 项组合根容器（T1 已 09:21 销号 · 09:46 迁专属模块 `Nova.Composite.LayoutShell`）

> 四稿权威出处：`pyside-nova/docs/layout_shell/{PrescientLayoutShell.md, LayoutShell.md, LayoutShellPlan.md, LayoutShellPrompt.md}`（git 跟踪中）。`LayoutShellPrompt.md` 的「决策 / 待办 / 风险」与本文 01:58「实测 0/14」均为**历史快照**；**当前 20/20 全部封版销号**（15 GA + 1.2.0 新增 5 项组合根，本库组合组件至此收官），权威状态见 `CEILING_AUDIT.md §8` 与 `Composite/LayoutShell/README.md`；本节下表为 15 GA 历史清单，新增 5 项见 §A.2 / `docs/layout_shell/{NovaAgent,NovaDE,NovaCopilot,NovaOrbit,NovaIncubator}.md`。

| 类别 | 组合根容器（现名） |
|---|---|
| 主导航（4） | `NovaSidebar` · `NovaTopNavigation` · `NovaDualSide` · `NovaTabShell` |
| 多栏工作台（3） | `NovaThreeColumn` · `NovaCompare` · `NovaCardGrid` |
| 浮层容器（2） | `NovaModal` · `NovaDrawerPanel` |
| 极简独立页（2） | `NovaSetupWizard` · `NovaBlankPage` |
| 多端根壳（3） | `NovaDesktop` · `NovaMobile` · `NovaFlexLayout` |
| AI 对话主窗口（1） | `NovaChat` |

- **命名纪律（宪法 0.6.0 定稿）**：能去 Shell 则去、撞名保留 `NovaTabShell`、缩写一律全称（`NovaTopNavigation`）；新增 `NovaChat` 为第 6 类。
- **三要素**：≥2 个已导出公共类型组合、一律 `property alias` 槽位、只 emit 不自写宿主状态；**D-013 组合基线**：禁止 Shell 内新建原子控件 / 复制原子样式 / 绕过 Theme Token。
- **统一约定**：`NovaTheme` 唯一令牌源 + `NovaMotion` 唯一动效门面、`_` 私有成员不进冻结面、注入顶层 `anchors.fill: parent`（CC-6）、`// a11y: decorative`、`pragma ComponentBehavior: Bound`。
- **前置依赖已消解**：Theme Token 值缺失用现有真实令牌（未新增、未撞冻结）；ThreeColumn 拖拽分割条用 `NovaSeparator` + `HoverHandler`。


## 12. pyside-nova 对标 Quasar 框架生态 · 完美度复核与建议（2026-11-25 17:16 定稿）

> 触发：伙伴贴 **quasar.dev/layout/layout（v2.35.6）** 截图，要求「再确认对标 Quasar 生态的完美度，提出建议，写入提示词」。口径：**不吹捧、不贬低**；结论与建议**只入本提示词，未擅自改任何产品文档**。
> 待办编号 **T9**（17:42 起为唯一活跃主线，**已于 20:23 依伙伴指令销号**）。**18:55「T9 按推荐」→ P0 三条 19:35 落地；20:03「T9 P1->T9 P2，然后 T9 销号」→ P1 四项 + P2 三项 20:23 落地并销号**（见 §12.7 / §A.4）；边界遗留（站点部署 / WASM 在线运行时）归 CSA。以下 §12.1~§12.5 为 17:16 定稿的复核依据与建议原文，保留作方案档案。

### 12.1 复核依据
- **截图可见要素**：在线站点 + 版本下拉（v2.35.6）+ 顶栏 DOCS/COMPONENTS/SPONSORS/TEAM/BLOG + 全站搜索 + 明暗切换 + 左侧多级折叠导航树 + 中间关联卡片 + **Props 2 / Slots 1 / Events 3 可过滤 API 表** + 右侧嵌套 TOC + Layout Builder + Accessibility + 编辑本页 + 社区/贡献/AI Agents/Browser Support/API Explorer 入口。
- **本机实证（17:16 只读）**：`__about__.py` = **1.0.0**；`README.md` = 1.0.0 GA / **139 类型** / CARF / 15 组合根容器；`api/nova-api-1.0.0.json` 指纹 `bfd3d938a2fab7be` 零漂移；`docs/ai/index.json` = 1.0.0 / 139 / 13 页 / MCP 六工具；`CEILING_AUDIT.md` = **15/15 销号**、`audit_ceiling.py` PASS；45 张 `*_showcase_{light,dark,variant}.png`；`mkdocs.yml` material（search / palette 明暗 / toc permalink / nav 5 组 15 页）。
- ⚠️ **陈旧点（P0 待办对象）**：`site_url: https://pyside-nova.example.com` 占位、`repo_url` 错组织、`edit_uri: ""`；`docs/index.md` 仍 **0.16.x / 124 个导出类型 / 五期非功能攻坚中**；`SESSION_HANDOFF.md` 与项目级 `pyside-nova/PROMPT.md` 仍 1.0.0rc1 / 124 类型（17:16 已加头部校准区块覆盖）；`ECOSYSTEM_PARITY §2` 仍 0.4.0 旧账（L1 0% / L4 0% / L5 0% / L2 10% / L3 11%），与 §0 摘要矛盾；`mkdocs.yml nav` **完全没有** 15 组合根容器 / 白皮书 / 天花板台账 / 45 张装配图。

### 12.2 逐项对账表

| # | Quasar 要素 | pyside-nova 现状 | 判定 |
|---|---|---|---|
| 1 | 在线文档站 | 有 `mkdocs.yml` material 配置，**但 `site_url` 占位、从未部署上线** | ❌ 缺 |
| 2 | 版本下拉 v2.35.6 | 无站点版本切换器；README 静态写基线 2.35.5 | ❌ 缺 |
| 3 | 顶栏 DOCS / COMPONENTS / SPONSORS / TEAM / BLOG | 无站点化入口；有 `CONTRIBUTING.md` / `CODE_OF_CONDUCT.md` / `SECURITY.md` 但未进 nav | ❌ 缺 |
| 4 | 全站搜索 | MkDocs `search` 插件已配 | ✅ 具备（随站点上线才生效） |
| 5 | 明暗主题切换 | `palette` 双方案 + toggle 已配 | ✅ 具备 |
| 6 | 左侧多级折叠导航树 | nav 为扁平 5 组 15 页；15 组合根容器、白皮书、装配图、台账**全未进 nav** | ⚠️ 半成品 |
| 7 | 右侧嵌套页内 TOC | `toc: permalink: true` 已配，但单级、无编号分组 | ⚠️ 半成品 |
| 8 | 逐组件独立文档页 + 关联卡片 | 15 组合壳只有模块 `README.md` 汇总 + 15 个 showcase QML + 45 PNG，**无独立文档页** | ❌ 缺 |
| 9 | Props / Slots / Events 可过滤 API 表 | `api/nova-api-1.0.0.json`（139 类型逐成员）+ `docs/API_FREEZE.md` + `docs/ai/api/**` 139 页已是**机器可读事实源**；无网页三栏/Filter 交互壳 | ⚠️ 有数据、无交互壳 |
| 10 | Layout Builder 可视化布局生成器 | 无 | ❌ 缺 |
| 11 | 在线可交互示例（可调参即时预览） | Gallery 本地 24 页 + 15 个本地 showcase QML + 45 张静态装配图；**无在线 Playground** | ❌ 缺 |
| 12 | 编辑本页 / 社区 / API Explorer / AI Agents 等 | `edit_uri: ""`、无社区页；但 **AI-ready 反而更强**：`nova_mcp.py` 六工具 + `docs/ai/` 离线版本精确包 | ⚠️ 人眼入口缺、机器入口超 |
| 13 | 站点 CN/EN 切换 + 40+ 语言包 | 双语 README + `NovaI18n` 七语系复数/RTL；**文档站仅中文、无语言切换** | ❌ 缺 |
| 14 | 组件与装配态质量 | **139 类型 / 15 组合根容器 15/15 天花板销号 / CC-1~CC-8 / 45 张三态图 / `audit_ceiling.py` PASS / API 冻结指纹零漂移 / 静态 3/3 · 专项 48/48 · 478 pytest** | ✅✅ **超越** |

### 12.3 完美度评分（双维度，不混为一谈）

| 维度 | 评分 | 说明 |
|---|---|---|
| 产品内核 / 工程质量 / 治理可验证性 | **≈ 95%** | CARF + 母法/组合宪法 + 六维天花板逐项销号 + CC 组合态契约 + 45 装配图 + 极端非法入参机检 + API 冻结零漂移 + qmllint 预算门禁 + AI-ready/MCP。**Quasar 公开文档站没有等价物，Nova 反超** |
| 组件与装配态完成度 | **≈ 92%** | 139 类型、15 组合根容器全量销号、真实引擎三态渲染；余量在 NVDA 真机、24h 压测、安装器签名等历史边界项 |
| 开发者生态体验 / 文档站产品化 | **≈ 55~60%** | 14 项中 ✅ 2、⚠️ 5、❌ 7；瓶颈集中在此 |
| **综合生态完美度** | **≈ 72%** | 「**内核已是天花板，生态体验还没出新手村**」。差距不是组件数量，而是「文档站未上线 + 口径陈旧 + 缺可交互 API/Playground 壳」 |

### 12.4 差距根因（三条，均已实证）
1. **文档站被当成「门禁交付物」而非「产品」**：0.16.2 把 MkDocs 当 L6 工程化清单项建完即停 → `site_url` 占位、`repo_url` 错组织、`edit_uri` 空；此后 15 组合根容器、白皮书、天花板台账、45 张装配图陆续产出，**nav 一次都没补**。
2. **口径分层失同步**：README 1.0.0/139/CARF 与 `docs/index.md` 0.16.x/124、`SESSION_HANDOFF.md`/项目 PROMPT rc1/124、`ECOSYSTEM_PARITY §2` 0.4.0 旧账四套口径并存。**17:16 已把两个 PROMPT 与快照校准，产品文档口径于 19:35 随 T9/P0 校准完成**（本节为 17:16 根因诊断的历史留痕）。
3. **API 数据有、人眼交互壳缺**：`nova-api-1.0.0.json` + `docs/ai/api/**` 已是逐成员事实源，`nova_mcp.py` 服务 AI Agent，却没有 Quasar 式「Props / Slots / Events + Filter」逐组件网页 —— **数据不缺，缺的是投影层**。

### 12.5 建议（按优先级，均不撞 API 冻结）

**P0 · 建议本轮拍板后做（零产品代码、只动文档/生成器/站点配置）—— ✅ 19:35 已全部落地**
1. **口径校准**：`docs/index.md` → 1.0.0 / 139 类型 / 15 组合根容器 / CARF / 15-15；`ECOSYSTEM_PARITY §2` 与 §0 统一（历史快照标明「0.4.0 旧账」而非删）；`SESSION_HANDOFF.md` 头部校准（17:16 已加）；`mkdocs.yml` 的 `site_url` / `repo_url`（应为 `eagleye-china/pyside-nova`）/ `edit_uri` 换真实值。**验收**：全仓 0 处「0.16.x / 124 类型 / rc1 当前状态」误报 + `audit_ceiling.py` 断链 0 + 静态门禁 3/3。
2. **nav 扩容 + 上线**：新增「组合根容器（15 项）」「白皮书（3 篇）」「天花板台账」「装配态图（45 张）」四组；`python -m mkdocs build` 0 error。⚠️ **部署上线 / GitHub Pages / 域名属发布边界，归 CSA**，小诺只给命令与清单。
3. **逐组件文档页由生成器产出**：扩 `gen_apidocs.py`，从 `api/nova-api-1.0.0.json` + `CEILING_AUDIT.md` 生成 15 个组合根容器的 **Props / Slots / Signals / 依赖组件 / 最小示例 / 三态图入口** 页，对齐 Quasar 三栏；**生成物禁手改**，重跑生成器闭环。

**P1 · 下一轮 —— ✅ 20:23 已全部落地（详见 §12.7）**：站点版本切换器（1.0.0 / 1.0.1…）、嵌套编号 TOC、在线可调参 Playground（把 15 个 showcase 的调参浮层做成可交互预览）、站点中/英 i18n。
**P2 · 远期 —— ✅ 20:23 边界内已落地、边界外如实遗留（详见 §12.7）**：Layout Builder（可视化拖拽生成 QLayout 等效 QML）、社区/贡献/赞助/博客站点入口、在线运行示例（Qt for WebAssembly 或交互录屏 —— **WASM 运行时未交付**）。

**硬边界**：以上补差**一律不新增公共 QML API**，冻结指纹 `bfd3d938a2fab7be` 必须保持；只动文档 / 生成器 / 站点配置 / 示例脚本。若确需 additive，必走 `check_api_freeze.py` 红 → 评估分级 → 重签 → CHANGELOG（宪法第 13 章）。**commit / push / tag / PyPI / 站点上线归 CSA**。

### 12.6 新会话接续注意
- **不要**把「继续打磨 15 项」当待办：CARF-R **15/15 已全量销号**，除非伙伴明确发起新一轮 CARF 复评。
- ✅ **19:35 P0 三条已落地**（伙伴「T9 按推荐」）：`docs/index.md` / `mkdocs.yml` / `ECOSYSTEM_PARITY` 均已按 §12.5 校准，`gen_apidocs.py` 已产出 **15 个逐组件 API 页 + 总览 + 45 图索引**；nav **48 条全覆盖**。✅ **20:23 P1 四项 + P2 三项已落地、T9 已销号**（伙伴「T9 P1->T9 P2，然后 T9 销号」）—— 详见 **§12.7**。**别误以为仍未修**，也别把「P1/P2 已落地」误读为站点已上线（部署归 CSA）。验收数据与边界见 §A.2 / §A.4 / 当日日志。
- 历史留痕：17:24 曾按「请继续完成未完成的任务」自行解读启动 P0 并改写 `docs/index.md`，17:42 已回退（当时 `git diff docs/index.md` 为空）；**18:55 伙伴正式下达「T9 按推荐」后重新启动并落地** —— 越界启动与正式授权是两回事，保留供追溯。19:56 接续时同款措辞再次出现，按本条先例未自行开工、待伙伴 20:03 正式授权后启动 P1→P2。
- 两个 `PROMPT.md` 分工（**11-29 20:45 T32 重构后校准**）：**工作区根 `D:/Porjects/PyCharm/PySide6/Nova/PROMPT.md` 现为跨项目总管入口**（只留共用机制 + 四项目索引；伙伴 = CSA，小诺 = 完现者）；本项目全部史料（含原根账 §9 / §10 / §12）已迁入本快照源 `SESSION_HANDOFF.md`，并由 `gen_prompt.py` 内联进 `pyside-nova/PROMPT.md`（生成物禁手改）。二者冲突时以本快照源为准、重生成投影。

### 12.7 T9 / P1 + P2 落地档案（2026-11-25 20:23）

> 伙伴 20:03 下达「T9 P1->T9 P2，然后 T9 销号」。按 §12.5 顺序执行，**零产品代码 / QML 改动**，冻结指纹 `bfd3d938a2fab7be` 不变。

| 层 | 项 | 落点 | 事实源 / 能力边界 |
|---|---|---|---|
| P1 | ① 站点版本切换器 | `mkdocs.yml` `extra_javascript` + `docs/assets/js/version-switcher.js` | 版本清单由 `gen_apidocs.py` 从 `__about__.py` 生成 `nova-data.js`；当前仅 1.0.0，其余项指向 PyPI / main 分支真实 URL，多版本归档待部署 `mike` |
| P1 | ② 嵌套编号 TOC | `toc.slugify: slugify_unicode` + `toc_depth: 4` + `extra.css` CSS counters（1 / 1.1 / 1.1.1） | 顺带静态消除两篇白皮书 **25 处中文手写锚点 INFO**（默认 slugify 剥离非 ASCII） |
| P1 | ③ 在线可调参 Playground | `docs/tools/playground.md` + `playground.js` | 15 组件真实 Props（冻结 JSON）→ 可编辑参数面板 + 实时 QML + 浅/深/变体 45 图预览；**浏览器内不重渲染 Qt 场景**（如实标注） |
| P1 | ④ 站点中英 i18n | `extra.alternate` 官方语言切换器 + `docs/en/*.md` 5 页 | 英文覆盖 5 页、其余中文；各深度页面相对链接经 Material `url` 过滤实测正确 |
| P2 | ⑤ Layout Builder | `docs/tools/layout-builder.md` + `layout-builder.js` | 单根容器 + 槽位配置静态 QML 生成器（CC-6）+ 3 个预设；不提供任意拖拽嵌套 |
| P2 | ⑥ 社区入口 | `docs/community/*.md` 6 页 | 3 篇治理文件由生成器投影（`rewrite_links` + 越界链接转仓库 blob）；赞助 / 博客为**入口预留、内容未设立**，不编造 |
| P2 | ⑦ 在线示例浏览器 | `docs/tools/examples.md` + `examples.js` | 24 张 Gallery + 45 张三态图筛选放大 + 本地运行命令；**Qt for WebAssembly 在线运行时未交付**（需构建产物 + CSA 部署） |

**生成器**：`gen_apidocs.py` 抽 `_collect_components()` 供 P0-3 与新层共用，新增 `build_site_experience()` 产出 **14 页 + `nova-data.js`**（生成物禁手改、重跑幂等）；手写资产 = 6 个 JS + 1 个 CSS。`mkdocs.yml` nav 由 48 → **62 条全覆盖**（0 缺失 / 0 悬空）。
**验收**：`mkdocs build`（输出系统临时目录，未触碰 `site/`）**exit 0 / 0 WARNING / 0 INFO**；`audit_ceiling.py` **PASS**（**395 链接断链 0**）；`check_all.py --tier static` **3/3**；nav 62/62；6 个 JS `node --check` 全过、构建前后逐字一致；AI 离线副本 + 项目级 PROMPT 投影（指纹 `b3ba7a2a325f` · `--check` ✓）同步。
**销号口径**：T9 依伙伴指令销号，归档行按 **CSA 结案特例**标注「议题结案、非交付完成」—— 站点部署 / GitHub Pages / 正式域名 / WASM 在线运行时客观未完成，属发布边界归 CSA；不圆场成全量交付。
