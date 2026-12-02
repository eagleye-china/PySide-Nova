# tests/test_appext9.py
# Quasar 官方应用扩展对标 9 项 · 7 个新增公共类型的纯静态契约验收（1.18.0 additive）
"""9 项对标落地的静态契约测试。

**口径声明（坑位 49）**：本文件**不建 QML 引擎、不 create 任何组件**，只做磁盘契约核对，
避免 Qt 6.12 / Windows offscreen 概率性堆损坏。离屏实例化 7/7 由独立进程探针承担
（见 docs/APP_EXTENSIONS_9.md §4），不并入本进程。

四层齐备（每个新公共类型）：
  ① QML 文件存在 + 三处登记（QML / qmldir 导出行 / check_a11y 契约表）
  ② 冻结面元数据 docs/ai/api/<Module>.<Type>.json（生成器链产出）
  ③ 意图信号命名（避开 property 自动派生 xxxChanged 撞名，坑位 86）
  ④ Theme Token 零硬编码色值 + 工业 HMI 安全/意图语义
组合覆盖 2 项（qoverlay / qactivity）范式文档存在性、署名 §9 亦一并核对。

锚点一律从 tests/nova_anchor.py 派生，不硬编码版本号 / 类型数。
"""
from __future__ import annotations

import json
import re

import nova_anchor

ROOT = nova_anchor.ROOT
QML_ROOT = ROOT / "src" / "pyside_nova" / "qml" / "Nova"

# 7 个新公共类型：(模块 URI, 类型名, 物理相对路径, a11y 分类, 必需意图信号)
NEW_TYPES = [
    ("Nova.Controls", "NovaFlashcard", "Controls/NovaFlashcard.qml", "interactive", "revealRequested"),
    ("Nova.Controls", "NovaScroller", "Controls/NovaScroller.qml", "interactive", "valueChangedByUser"),
    ("Nova.Controls", "NovaIconPicker", "Controls/NovaIconPicker.qml", "interactive", "iconSelected"),
    ("Nova.Controls", "NovaCalendar", "Controls/NovaCalendar.qml", "interactive", "dateSelected"),
    ("Nova.Controls", "NovaPdfViewer", "Controls/NovaPdfViewer.qml", "semantic", "linkBlocked"),
    ("Nova.Composite.LayoutShell", "NovaWindow", "Composite/LayoutShell/NovaWindow.qml", "decorative", "geometryChangeIntent"),
    ("Nova.Composite.LayoutShell", "NovaMediaPlayer", "Composite/LayoutShell/NovaMediaPlayer.qml", "decorative", "playRequested"),
]

# 硬编码色值（十六进制）红线；NovaTheme 令牌不算
HEX_COLOR_RE = re.compile(r"#(?:[0-9a-fA-F]{3}|[0-9a-fA-F]{6}|[0-9a-fA-F]{8})\b")


def _read(rel: str) -> str:
    return (QML_ROOT / rel).read_text(encoding="utf-8")


def test_qml_files_exist():
    """① QML 文件全部落盘。"""
    for _mod, _name, rel, _a11y, _sig in NEW_TYPES:
        assert (QML_ROOT / rel).exists(), f"缺 QML 文件：{rel}"


def test_qmldir_registration():
    """① qmldir 导出行登记（第二处登记）。"""
    controls = (QML_ROOT / "Controls" / "qmldir").read_text(encoding="utf-8")
    layout = (QML_ROOT / "Composite" / "LayoutShell" / "qmldir").read_text(encoding="utf-8")
    for _mod, name, _rel, _a11y, _sig in NEW_TYPES:
        qmldir = layout if name in ("NovaWindow", "NovaMediaPlayer") else controls
        assert re.search(rf"^{name}\s+1\.0\s+\S+\.qml\s*$", qmldir, re.MULTILINE), \
            f"{name} 未在对应 qmldir 登记"


def test_a11y_contract_registration():
    """① check_a11y 契约表登记（第三处登记）+ 分类正确。"""
    table = (ROOT / "scripts" / "check_a11y.py").read_text(encoding="utf-8")
    for _mod, name, _rel, a11y, _sig in NEW_TYPES:
        const = {"interactive": "INTERACTIVE", "semantic": "SEMANTIC", "decorative": "DECORATIVE"}[a11y]
        assert re.search(rf'"{name}":\s*\({const}', table), \
            f"{name} 未在 check_a11y 契约表登记为 {const}"


def test_freeze_manifest_contains_new_types():
    """冻结面（api/nova-api-<version>.json）含全部 7 个新公共类型且模块归属正确。"""
    man = nova_anchor.manifest()
    types = man["types"]
    for mod, name, _rel, _a11y, _sig in NEW_TYPES:
        key = f"{mod}.{name}"
        assert key in types, f"冻结面缺 {key}"
        assert types[key]["file"].endswith(f"{name}.qml"), f"{key} file 字段异常"


def test_api_metadata_generated():
    """② docs/ai/api/<Module>.<Type>.json 元数据（生成器链产出）。"""
    api_dir = ROOT / "docs" / "ai" / "api"
    for mod, name, _rel, _a11y, _sig in NEW_TYPES:
        p = api_dir / f"{mod}.{name}.json"
        assert p.exists(), f"缺 API 元数据：{p.name}"
        data = json.loads(p.read_text(encoding="utf-8"))
        assert data, f"{p.name} 内容为空"


def test_intent_signals_and_no_collision():
    """③ 意图信号存在 + 无 property/signal 自动派生 xxxChanged 撞名（坑位 86）。"""
    for _mod, name, rel, _a11y, sig in NEW_TYPES:
        text = _read(rel)
        assert re.search(rf"signal\s+{sig}\s*\(", text), f"{name} 缺意图信号 {sig}"
        # 不得声明与 property 自动派生同名的 signal xxxChanged(...)
        collisions = re.findall(r"signal\s+(\w+Changed)\s*\(", text)
        assert not collisions, f"{name} 存在撞名风险 signal：{collisions}"


def test_no_hardcoded_hex_colors():
    """④ Theme Token 零硬编码色值。"""
    for _mod, name, rel, _a11y, _sig in NEW_TYPES:
        text = _read(rel)
        # 头注释允许举例；只查代码行（去掉 // 注释行）
        code_lines = [ln for ln in text.splitlines() if not ln.strip().startswith("//")]
        hits = [ln.strip() for ln in code_lines if HEX_COLOR_RE.search(ln)]
        assert not hits, f"{name} 存在硬编码色值：{hits}"


def test_industrial_hmi_semantics():
    """④ 工业 HMI 增强与安全意图语义落地。"""
    expectations = {
        "NovaFlashcard": ["requireConfirm", "revealRequested"],          # 二次确认
        "NovaScroller": ["Math.max(48", "alignToStep"],                   # 触控热区 + 班次定位
        "NovaWindow": ["EGLFS", "minWidth"],                              # EGLFS 约束 + 几何钳制
        "NovaIconPicker": ["category"],                                    # 语义分类过滤
        "NovaMediaPlayer": ["alarmPriority", "alarmRaised"],             # 声光报警分级
        "NovaCalendar": ["severity", "events"],                           # 排班事件分级
        "NovaPdfViewer": ["_isAllowedSource", "linkBlocked", "urlWhitelist"],  # PDF 安全白名单
    }
    for _mod, name, rel, _a11y, _sig in NEW_TYPES:
        text = _read(rel)
        for kw in expectations[name]:
            assert kw in text, f"{name} 缺工业 HMI / 安全语义关键字：{kw}"


def test_composition_guides_and_acknowledgement():
    """2 组合范式文档 + 聚合文档 + 示例 + 署名 §9 存在。"""
    docs = ROOT / "docs"
    assert (docs / "prescript" / "GUIDE_OVERLAY.md").exists()
    assert (docs / "APP_EXTENSIONS_9.md").exists()
    ack = (docs / "QUASAR_ACKNOWLEDGEMENT.md").read_text(encoding="utf-8")
    assert "## 9. 设计灵感来源" in ack
    for _mod, name, _rel, _a11y, _sig in NEW_TYPES:
        assert f"`{name}`" in ack, f"署名 §9 缺 {name}"
    demo = ROOT / "examples" / "controls" / "appext9_demo"
    assert (demo / "Main.qml").exists()
    assert (demo / "README.md").exists()
