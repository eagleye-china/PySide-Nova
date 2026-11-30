# tests/test_usage_behavior.py
# T41 / S1-MVP + T42 / S2-FULL：NovaInput 6 个可固化位的「行为固化」机检
"""超越 Quasar · 从名称机检走到行为固化（全量 102 位中的 6 个 WIRABLE 位）。

**为什么用子进程探针**（坑位 42 / 49）：全库 pytest 多引擎串跑会间歇性 SIGSEGV，
`check_visual.py` 独立进程创建组件亦确定性 SIGSEGV；本模块沿用 `test_hidpi.py`
已验证的「单文件 pytest 子集 + 独立子进程 + 单 QQmlEngine + 坑位 48 先热身服务单例」
模式，父进程只解析 JSON，不创建任何 QML 引擎。

**验证的是什么**：T38 注入的 5 个 Design 位（`filledMode` / `outlinedMode` /
`standoutMode` / `borderlessMode` / `squareBorders`）经 `Binding.when` 接到
`NovaField` 既有样式属性后，置位是否真的改变派生渲染状态（`_style` /
`_bodyRadius` / `_isBoxed` / `_bodyColor.a`），而非只有声明与只读镜像。
T42 / S2-FULL 追加第 6 个可固化位 `loadingState → loading`（全量 102 位里
唯一新增可接线位，驱动 NovaField 既有 loadingSpin）；其余 96 位无对应既有
渲染属性，由 `gen_behavior_matrix.py` 逐位如实标为例外，不在此做假行为。

**诚实边界**：`filledMode` 与 `NovaField._style` 默认态（`filled`）重合、无像素差，
按 `STATE_INVARIANT` 如实断言状态不变量，不伪造视觉差异；严格视觉差异口径为 4/5。
默认实例（`base`）同时采集，用于证明 T38 位为 false 时零视觉影响。
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path
from string import Template

import pytest

ROOT = Path(__file__).resolve().parent.parent

# 子进程探针：模板只含 $SRC 占位，QML 的 {} 不会与 str.format 冲突。
_PROBE = r'''
import json
import os
import sys

sys.path.insert(0, $SRC)
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PySide6.QtCore import QUrl
from PySide6.QtGui import QGuiApplication
from PySide6.QtQml import QQmlComponent, QQmlEngine
from pyside_nova import init_nova

app = QGuiApplication([])
engine = QQmlEngine()
init_nova(engine)

# 坑位 48：先热身 NovaTheme 服务单例，再建业务组件
warm = QQmlComponent(engine)
warm.setData(b"import QtQuick\nimport Nova.Services\nQtObject { property color c: NovaTheme.primary }",
             QUrl("qrc:/behavior-warm.qml"))
assert warm.create() is not None

qml = """import QtQuick
import Nova.Services
import Nova.Controls
Item {
    width: 400; height: 400
    NovaInput { id: base; width: 240 }
    NovaInput { id: f; width: 240; filledMode: true }
    NovaInput { id: o; width: 240; outlinedMode: true }
    NovaInput { id: s; width: 240; standoutMode: true }
    NovaInput { id: b; width: 240; borderlessMode: true }
    NovaInput { id: q; width: 240; squareBorders: true }
    NovaInput { id: h; width: 240; outlined: true; outlinedMode: false }
    NovaInput { id: ld; width: 240; loadingState: true }

    readonly property bool baseLoading: base.loading
    readonly property bool ldLoading: ld.loading

    readonly property string baseStyle: base._style
    readonly property real baseRadius: base._bodyRadius
    readonly property bool baseBoxed: base._isBoxed
    readonly property real baseAlpha: base._bodyColor.a
    readonly property bool baseFilled: base.filled

    readonly property string fStyle: f._style
    readonly property bool fFilled: f.filled
    readonly property bool fBoxed: f._isBoxed
    readonly property real fAlpha: f._bodyColor.a
    readonly property real fRadius: f._bodyRadius

    readonly property string oStyle: o._style
    readonly property bool oOutlined: o.outlined

    readonly property string sStyle: s._style
    readonly property bool sStandout: s.standout

    readonly property string bStyle: b._style
    readonly property bool bBoxed: b._isBoxed
    readonly property real bAlpha: b._bodyColor.a
    readonly property bool bBorderless: b.borderless

    readonly property real qRadius: q._bodyRadius
    readonly property bool qSquare: q.square

    readonly property string hStyle: h._style
    readonly property bool hOutlined: h.outlined
}
"""
comp = QQmlComponent(engine)
comp.setData(qml.encode("utf-8"), QUrl("qrc:/behavior-probe.qml"))
host = comp.create()
if host is None:
    print("ERRORS", [e.toString() for e in comp.errors()])
    sys.exit(2)
app.processEvents()

keys = ["baseStyle", "baseRadius", "baseBoxed", "baseAlpha", "baseFilled",
        "baseLoading", "ldLoading",
        "fStyle", "fFilled", "fBoxed", "fAlpha", "fRadius",
        "oStyle", "oOutlined", "sStyle", "sStandout",
        "bStyle", "bBoxed", "bAlpha", "bBorderless",
        "qRadius", "qSquare", "hStyle", "hOutlined"]


def val(v):
    return v if isinstance(v, (str, bool, int, float)) else str(v)


print("NOVA_JSON=" + json.dumps({k: val(host.property(k)) for k in keys}))
'''


@pytest.fixture(scope="module")
def probe() -> dict:
    """一次探针采集全部场景；父进程不创建 QML 引擎（坑位 42 / 49）。"""
    code = Template(_PROBE).substitute(SRC=repr(str(ROOT / "src")))
    with tempfile.NamedTemporaryFile("w", suffix=".py", delete=False,
                                     encoding="utf-8") as f:
        f.write(code)
        path = f.name
    try:
        env = os.environ.copy()
        env["QT_QPA_PLATFORM"] = "offscreen"
        env["PYTHONPATH"] = str(ROOT / "src") + os.pathsep + env.get("PYTHONPATH", "")
        r = subprocess.run([sys.executable, path], capture_output=True, text=True,
                           check=False, env=env, timeout=180)
        assert r.returncode == 0, f"行为探针失败：stdout={r.stdout} stderr={r.stderr}"
        line = next((x for x in r.stdout.splitlines() if x.startswith("NOVA_JSON=")), None)
        assert line is not None, f"行为探针无 NOVA_JSON 输出：{r.stdout} / {r.stderr}"
        return json.loads(line[len("NOVA_JSON="):])
    finally:
        Path(path).unlink(missing_ok=True)


def test_filled_mode_locks_filled_state(probe):
    """filledMode → filled=true + 填充态派生不变量；与默认态无像素差，如实登记。"""
    assert probe["fFilled"] is True
    assert probe["fStyle"] == "filled"
    assert probe["fBoxed"] is True
    assert probe["fAlpha"] > 0
    # STATE_INVARIANT：默认 _style 已是 filled，此位不产生视觉差异（禁虚报）
    assert probe["baseFilled"] is False
    assert probe["baseStyle"] == probe["fStyle"] == "filled"
    assert probe["baseAlpha"] == probe["fAlpha"]
    assert probe["baseRadius"] == probe["fRadius"]
    assert probe["baseBoxed"] is True


def test_outlined_mode_drives_outlined_style(probe):
    """outlinedMode → _style 由 filled 变 outlined；宿主直接设 outlined 不被劫持。"""
    assert probe["oOutlined"] is True
    assert probe["oStyle"] == "outlined"
    assert probe["oStyle"] != probe["baseStyle"]
    # Binding.when 为 false 时不覆盖基类属性：宿主显式设置仍生效
    assert probe["hOutlined"] is True
    assert probe["hStyle"] == "outlined"


def test_standout_mode_drives_standout_style(probe):
    """standoutMode → _style 由 filled 变 standout。"""
    assert probe["sStandout"] is True
    assert probe["sStyle"] == "standout"
    assert probe["sStyle"] != probe["baseStyle"]


def test_borderless_mode_drives_borderless_style(probe):
    """borderlessMode → 无框态：_isBoxed=false 且填充色透明。"""
    assert probe["bBorderless"] is True
    assert probe["bStyle"] == "borderless"
    assert probe["bBoxed"] is False
    assert probe["bAlpha"] == 0.0
    assert probe["baseAlpha"] > 0


def test_square_borders_drive_zero_radius(probe):
    """squareBorders → _bodyRadius 由主题圆角变 0。"""
    assert probe["qSquare"] is True
    assert probe["qRadius"] == 0.0
    assert probe["baseRadius"] > 0


def test_loading_state_drives_loading_spinner(probe):
    """S2 新增：loadingState → NovaField 既有 loading 由 false 变 true（驱动 loadingSpin）。"""
    assert probe["baseLoading"] is False
    assert probe["ldLoading"] is True
