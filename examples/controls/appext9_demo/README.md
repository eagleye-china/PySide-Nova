# Nova · Quasar 官方应用扩展对标 9 项 Demo（1.18.0）

一个自包含的 `Main.qml`，展示 7 个新增公共类型的**意图化接线**：所有组件只发意图
（`*Requested` / `*Intent`），业务动作（真实 PDF 解码、音频服务、二次确认、审计留痕）
由宿主接线，壳不含脑、不写盘、不抢 Qt 服务。

> 与 `docs/APP_EXTENSIONS_9.md`（聚合使用文档）账实同源。
> 7 个组件均已过 qmllint 0 error、a11y 175/175、离屏实例化 7/7 OK。

## 覆盖的 7 个组件

| 组件 | 示例中的位置 | 演示的意图 |
| :--- | :--- | :--- |
| `NovaFlashcard` | 首行左 | `requireConfirm` 二次确认揭示 → `revealRequested` |
| `NovaScroller` | 首行中 | 班次时间滚轮 → `valueChangedByUser` |
| `NovaIconPicker` | 首行右 | `category:"field"` 语义过滤 → `iconSelected` |
| `NovaCalendar` | 次行左 | 维护排班事件 severity → `dateSelected` / `eventClicked` |
| `NovaPdfViewer` | 次行中 | 空态「绝不白屏」+ `sourceRejected` 安全意图 |
| `NovaWindow` | 次行右上 | EGLFS 伪窗口面板 → `geometryChangeIntent` / `closeRequested` |
| `NovaMediaPlayer` | 次行右下 | 声光报警控制条 → `playRequested` / `alarmRaised` |

组合覆盖 2 项（qoverlay / qactivity）见 [`docs/prescript/GUIDE_OVERLAY.md`](../../../docs/prescript/GUIDE_OVERLAY.md)。

## 运行

```bash
# conda pyside6_nova 环境（PySide6 6.12 + 编辑态 pyside_nova）
python -m PySide6.QtQml ...   # 或用工作室/自写 launcher 以 QQuickView 加载 Main.qml
```

`Main.qml` 采用 `ApplicationWindow`，可直接用 `pyside-nova` 工作室或任意 `QQmlApplicationEngine`
宿主加载（需 `init_nova(engine)` 注册模块）。示例不含 Python 主程序，保持纯 QML 可审阅、零依赖。

## 边界

- 功能对标、自研实现，非 Quasar 移植（见 `docs/QUASAR_ACKNOWLEDGEMENT.md` §9）。
- `NovaPdfViewer` 的 `source` 默认为空（走空态），填入本地 PDF 才触发真实渲染；远程来源
  须 `allowRemote:true` 且命中 `urlWhitelist`。
- `NovaMediaPlayer` 不实例化 `QMediaPlayer`（避坑位 49），`src` 由宿主转发给
  `NovaVideo`/`NovaAudio`。
