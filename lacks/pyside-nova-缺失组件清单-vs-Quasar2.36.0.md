# pyside-nova 缺失组件清单 · 对标 Quasar 2.36.0 官方内置组件

> **版本口径**：Quasar v2.36.0（核心 Vue 组件，不含 App Extension 附加包）
> **本地基线**：`project_structure.txt` 中的 `src/pyside_nova/qml/Nova/`（Controls / Behaviors / Services / Composite 四域实体）
> **比对结论**：89 项官方组件中，**已覆盖 74 项 / 其他形态存在 4 项 / 真正缺失 11 项**
> **判定标准**：以 Controls 域是否存在对应 QML 实体为准；命名差异（如 `QColor`→`NovaColorPicker`）视为已覆盖；仅以 Behavior / Service 形态存在的单列为“其他形态”。

---

## 0. 统计摘要

| 状态 | 数量 | 占比 | 说明 |
| :--- | :--- | :--- | :--- |
| ✅ 已覆盖（含命名映射） | 74 | 83.1% | Controls 域有对应实体 |
| ⚠️ 其他形态存在 | 4 | 4.5% | 以 Behavior / Service / Shell 形态实现，非标准 Controls 组件 |
| ❌ **真正缺失** | **11** | **12.4%** | Controls 域无任何对应实体 |
| 合计 | 89 | 100% | — |

---

## 1. ❌ 真正缺失的 11 个组件

### 一、Layout 布局骨架（缺 3）

| # | Quasar 组件 | 说明 | pyside-nova 现状 | 替代方案 |
| :-- | :--- | :--- | :--- | :--- |
| 1 | **QPageContainer** | 页面容器（QLayout 内包裹 QPage 的根容器） | 无 `NovaPageContainer` | 用 `NovaPage` 直接嵌套 / 原生 `Item` 容器 |
| 2 | **QSection** | 内容区块（语义化分区容器） | 无 `NovaSection` | 用 `NovaCardSection` 或原生 `Item` |
| 3 | **QGrid** | 栅格容器（gutter 在此配置） | 有 `NovaRow` / `NovaCol`，**无栅格容器本体** | `NovaRow` + `NovaCol` 组合；gutter 走 Theme Token |

> 📌 专业提示：`QGrid / QRow / QCol / QSection` 在 Quasar 中本质是 **Flex CSS 类系统**，并非严格意义的 Vue 组件。Nova 已用 `NovaRow/NovaCol` 覆盖了行列层，缺的是容器层与区块层。

### 二、基础原子视觉（缺 1）

| # | Quasar 组件 | 说明 | pyside-nova 现状 | 替代方案 |
| :-- | :--- | :--- | :--- | :--- |
| 4 | **QCircularProgress** | 环形进度条 | 有 `NovaKnob`（旋钮输入，**不是进度展示**）；无环形进度组件 | Canvas 自绘 / Qt Quick Shapes |

> 💡 工业 HMI 场景：KPI 环图、电流效率达成率、能耗占比都依赖环形进度——**这是 11 个缺失项里业务价值最高的一个**。

### 四、表单输入（缺 3）

| # | Quasar 组件 | 说明 | pyside-nova 现状 | 替代方案 |
| :-- | :--- | :--- | :--- | :--- |
| 5 | **QFile** | 文件选择器 | 无 `NovaFile` | Qt Quick Dialogs `FileDialog`（Qt 原生） |
| 6 | **QUploader** | 文件上传器 | 无 `NovaUploader`（upstream 缓存有 `QUploader.json`，但 Controls 域未落地实体） | 需自行实现（QML 无原生上传组件） |
| 7 | **QDateTime** | 日期时间联合选择器 | 有 `NovaDate` + `NovaTime`，**无联合组件** | `NovaDate` + `NovaTime` 组合 |

### 六、卡片、面板、折叠容器（缺 1）

| # | Quasar 组件 | 说明 | pyside-nova 现状 | 替代方案 |
| :-- | :--- | :--- | :--- | :--- |
| 8 | **QPanel** | 简易面板容器 | 有 `NovaDrawerPanel`（LayoutShell 域，非通用面板） | 用 `NovaCard` / `NovaDrawerPanel` |

### 七、导航类（缺 1）

| # | Quasar 组件 | 说明 | pyside-nova 现状 | 替代方案 |
| :-- | :--- | :--- | :--- | :--- |
| 9 | **QContextMenu** | 右键上下文菜单 | 有 `NovaMenu`，无专用右键菜单封装 | `NovaMenu` + 鼠标右键信号绑定 |

### 八、浮层、弹窗、提示（缺 1）

| # | Quasar 组件 | 说明 | pyside-nova 现状 | 替代方案 |
| :-- | :--- | :--- | :--- | :--- |
| 10 | **QPopover** | 气泡浮层（锚定元素的轻量浮层） | 有 `NovaPopupProxy` / `NovaPopupEdit` / `NovaTooltip`，无专用气泡浮层 | `NovaPopupProxy` + `NovaMenu` 组合 |

### 九、媒体、富文本、其他（缺 1）

| # | Quasar 组件 | 说明 | pyside-nova 现状 | 替代方案 |
| :-- | :--- | :--- | :--- | :--- |
| 11 | **QAudio** | 音频播放器 | 有 `NovaVideo`，无 `NovaAudio` | QtMultimedia（Qt 原生） |

> 💡 工业 HMI 场景：声光报警的“声音”部分依赖音频播放——`NovaAudio` 应纳入工业 HMI 专项增强项。

---

## 2. ⚠️ 其他形态存在的 4 项（不算真缺失，但需知晓）

| Quasar 组件 | pyside-nova 形态 | 所在域 | 说明 |
| :--- | :--- | :--- | :--- |
| **QRipple** | `NovaRipple.qml` | Behaviors | 以**行为**附着形式实现，非 Controls 组件 |
| **QIntersection** | `NovaIntersection.qml` + `NovaIntersectionPool.qml` | Behaviors + Services | 行为 + 池化服务双形态，功能比原组件更强 |
| **QDialog** | `NovaDialogShell.qml`（Controls）+ `NovaDialog.qml`（Services） | Controls + Services | Shell + Service 组合形态，非单一组件 |
| **QNotify** | `NovaNotify.qml`（Services） | Services | Plugin 对标（用户清单已标注 QNotify 为 Plugin） |

---

## 3. 命名差异映射（已覆盖，勿误判为缺失）

| Quasar | pyside-nova | 备注 |
| :--- | :--- | :--- |
| QColor | **NovaColorPicker** | 命名不同，功能对标 |
| QTable | **NovaTable** / **NovaDataGrid** | 双实现（虚拟滚动表格 + 数据网格） |
| QBtn | **NovaBtn** | 统一缩写前缀 |
| QUploader（缓存有元数据） | 未落地实体 | 属第 1 节缺失项 #6 |

---

## 4. 补齐优先级建议（结合工业 HMI 场景）

| 优先级 | 组件 | 理由 |
| :--- | :--- | :--- |
| **P0 刚需** | `NovaCircularProgress`、`NovaDateTime`、`NovaPageContainer` | KPI 环图 / 班次时间戳 / 布局完整性——工业 HMI 高频必备 |
| **P1 重要** | `NovaAudio`、`NovaFile`、`NovaUploader`、`NovaContextMenu`、`NovaPopover` | 声光报警、配置导入导出、右键操作、气泡提示 |
| **P2 可替代** | `NovaSection`、`NovaGrid`、`NovaPanel` | 现有组件组合即可满足，优先级低 |

### 建议落地顺序

1. **第一步**：`NovaCircularProgress`（Canvas 实现，无外部依赖，最快见效）
2. **第二步**：`NovaDateTime`（`NovaDate` + `NovaTime` 组合封装）
3. **第三步**：`NovaAudio`（对接 QtMultimedia，服务工业声光报警）
4. **第四步**：`NovaContextMenu` / `NovaPopover`（基于 `NovaMenu` / `NovaPopupProxy` 封装）
5. **第五步**：`NovaPageContainer` / `NovaSection` / `NovaPanel`（布局层补全，走 API 冻结流程需重签）

---

## 5. 版本口径 Note

- 项目 `upstream/cache` 当前锁定 **2.35.5**（`changes/2.35.5-2.36.0.json` 记录了差异），而本次比对基准为你提供的 **2.36.0 清单**；
- 本次列出的 11 项缺失中，`QPageContainer / QCircularProgress / QFile / QUploader` 在 2.35.5 缓存中已有元数据，属**“有上游定义、未落地 Nova 实体”**——补齐时可直接复用缓存中的 API 描述，成本最低；
- `QSection / QGrid / QPanel / QContextMenu / QPopover / QAudio / QDateTime` 为 2.36.0 清单口径下的新增对标项，需先确认是否纳入 parity 基线。

---

## 6. 结论

> **pyside-nova 对 Quasar 2.36.0 的组件覆盖率达 83.1%（74/89），另有 4 项以 Behavior/Service 形态等价实现。真正缺失 11 项，其中 3 项（环形进度、日期时间、页面容器）为工业 HMI 高频刚需，建议优先补齐。**

补齐全部 11 项后，pyside-nova 可实现 Quasar 核心组件 **100% 对标**，且保有 Nova 特有的 LayoutShell / Behaviors / Services 差异化层——这将是白皮书与 PARITY 计分的有力弹药。
