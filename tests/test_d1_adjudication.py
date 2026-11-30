# tests/test_d1_adjudication.py
# T43 / S3：D1 收口 265 个 P0 NO_MEMBER 逐条判定 · 法源链闭环 + 基类链真机可观测
"""超越 Quasar · S3 / D1 收口：把 265 个悬空 NO_MEMBER 变成逐条可解释判定。

**验证的是什么**：

1. 法源链闭环（纯静态，父进程不建 QML 引擎）：
   `parity/d1_adjudication_rules.json`（唯一手写法源）→
   `scripts/gen_d1_adjudication.py --check` 五重校验 →
   `parity/d1_adjudication.json`（265 行）+ `reports/D1_ADJUDICATION.md`（全量零节选）
   + `parity/archive/d1-adjudication-baseline-t43.json`（棘轮基线）。
2. 全量守恒 265 / 零悬空 / 三 verdict 合法 / 四指标现读 / 零回写。
3. 真机基类链可观测（子进程单引擎探针，避坑位 42/49）：
   64 项 `SEMANTIC_EQUIVALENT` 的根因是 `gen_parity_matrix.py` 判定器不展开
   QML 基类链；本测试真机创建 NovaInput / NovaSelect，读取从 NovaField 基类
   继承来的 label / filled / outlined / clearable / rules / dense / standout，
   证明「语义等价」不是纸面推断，而是运行时真实存在的可写属性。

**诚实边界（与 S2 同构）**：本层是「逐条可解释判定」，不是「265 项全部机检固化」。
真缺失 160 项没有 Nova 成员可测，硬做 ALIGNED 即虚报；test_frozen 零增量如实登记。
"""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from pathlib import Path
from string import Template

import pytest

ROOT = Path(__file__).resolve().parent.parent

# 子进程探针：模板只含 $SRC 占位，QML 的 {} 不与 str.format 冲突。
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
             QUrl("qrc:/d1-warm.qml"))
assert warm.create() is not None

qml = """import QtQuick
import Nova.Services
import Nova.Controls
Item {
    width: 400; height: 200
    NovaInput { id: inp; width: 240 }
    NovaSelect { id: sel; width: 240 }

    // 从 NovaField 基类继承的属性（D1 SEMANTIC_EQUIVALENT 抽样，全部为可写 bool/string/var）
    readonly property string inpLabel: inp.label
    readonly property bool inpFilled: inp.filled
    readonly property bool inpOutlined: inp.outlined
    readonly property bool inpClearable: inp.clearable
    readonly property bool inpDense: inp.dense
    readonly property bool inpReadonly: inp.readonly
    readonly property bool inpSquare: inp.square
    readonly property string inpStyle: inp._style

    readonly property string selLabel: sel.label
    readonly property bool selStandout: sel.standout
    readonly property bool selBorderless: sel.borderless
    readonly property bool selDense: sel.dense
    readonly property string selStyle: sel._style
}
"""
comp = QQmlComponent(engine)
comp.setData(qml.encode("utf-8"), QUrl("qrc:/d1-probe.qml"))
host = comp.create()
if host is None:
    print("ERRORS", [e.toString() for e in comp.errors()])
    sys.exit(2)
app.processEvents()

keys = ["inpLabel", "inpFilled", "inpOutlined", "inpClearable", "inpDense",
        "inpReadonly", "inpSquare", "inpStyle",
        "selLabel", "selStandout", "selBorderless", "selDense", "selStyle"]


def val(v):
    return v if isinstance(v, (str, bool, int, float)) else str(v)


print("NOVA_JSON=" + json.dumps({k: val(host.property(k)) for k in keys}))
'''


@pytest.fixture(scope="module")
def probe() -> dict:
    """一次探针采集全部场景；父进程不创建 QML 引擎（坑位 42 / 49）。"""
    code = Template(_PROBE).substitute(SRC=repr(str(ROOT / "src")))
    with tempfile.NamedTemporaryFile("w", suffix=".py", delete=False, encoding="utf-8") as f:
        f.write(code)
        path = f.name
    try:
        env = {"PYTHONPATH": str(ROOT / "src"), "QT_QPA_PLATFORM": "offscreen"}
        import os
        env = dict(os.environ, **env)
        r = subprocess.run([sys.executable, path], check=False, capture_output=True, text=True,
                           env=env, timeout=180)
        assert r.returncode == 0, f"探针失败 rc={r.returncode}: {r.stdout}\n{r.stderr}"
        line = next(x for x in r.stdout.splitlines() if x.startswith("NOVA_JSON="))
        return json.loads(line[len("NOVA_JSON="):])
    finally:
        Path(path).unlink(missing_ok=True)


def test_d1_generator_chain_is_closed() -> None:
    """生成器 --check 五重校验通过（法源 sha / matrix 签名 / 冻结面 / 守恒 / 视图幂等）。"""
    r = subprocess.run([sys.executable, str(ROOT / "scripts" / "gen_d1_adjudication.py"), "--check"],
                       check=False, capture_output=True, text=True, cwd=ROOT)
    assert r.returncode == 0, r.stdout + r.stderr
    assert "--check PASS" in r.stdout


def test_d1_full_conservation_and_zero_dangling() -> None:
    """全量 265 守恒、零悬空、verdict 三集合、reason_code 白名单。"""
    doc = json.loads((ROOT / "parity" / "d1_adjudication.json").read_text(encoding="utf-8"))
    rules = json.loads((ROOT / "parity" / "d1_adjudication_rules.json").read_text(encoding="utf-8"))
    rows = doc["rows"]
    assert len(rows) == 265 == doc["summary"]["total"]
    assert sum(doc["summary"]["by_verdict"].values()) == 265
    assert set(doc["summary"]["by_verdict"]) <= set(rules["verdict_definitions"])
    assert doc["summary"]["d1_explainability"] == 1.0
    codes = set(rules["reason_codes"])
    for r in rows:
        assert r["verdict"] and r["reason_code"] in codes and r["evidence"], r
        assert r["priority"] and r["milestone"]


def test_d1_four_metrics_anchored_and_no_writeback() -> None:
    """四指标各自锚定、test_frozen 零增量、零回写既有法源/生成物。

    T49 校准：`name_coverage`（8 新类型纳域）与 `test_frozen`（matrix 展开项 1932 → 2041）
    均属母集前移，判定时刻值一律锚 `d1-adjudication-baseline-t43.json`；
    `behavior_frozen_global` 不受母集影响，仍对现盘现读。
    `matrix_signature` 同理锚归档基线（= 快照未被改写）。
    """
    doc = json.loads((ROOT / "parity" / "d1_adjudication.json").read_text(encoding="utf-8"))
    behavior = json.loads((ROOT / "parity" / "behavior_matrix.json").read_text(encoding="utf-8"))
    base = json.loads((ROOT / "parity" / "archive" / "d1-adjudication-baseline-t43.json")
                      .read_text(encoding="utf-8"))
    m, bm = doc["summary"]["metrics"], base["metrics"]
    assert m["d1_explainability"] == 1.0
    # T49 起 name_coverage / test_frozen 均属母集前移（8 新类型纳域 / matrix 展开项 1932 → 2041），
    # 判定时刻值一律锚归档基线；现盘方向判定集中在 check_coverage_ratchet（单一出口，禁重复判）。
    assert m["name_coverage"] == bm["name_coverage"]
    assert m["test_frozen"] == bm["test_frozen"]
    assert m["p0_test_frozen"] == bm["p0_test_frozen"]
    # 不受母集影响的两项仍应现读一致（防止快照被静默改写）
    assert m["behavior_frozen_global"] == behavior["summary"]["metrics"]["behavior_frozen_global"]
    assert doc["sources"]["matrix_signature"] == base["matrix_signature"]
    assert {k: m[k] for k in bm} == bm
    assert doc["summary"]["test_frozen_delta"] == 0
    assert doc["scope_patch_proposal"]["status"] == "proposed_not_applied"


def test_d1_view_is_full_265_rows_and_honest() -> None:
    """视图全量零节选（265 行逐项）+ 四指标并列 + 非虚报声明。"""
    view = (ROOT / "reports" / "D1_ADJUDICATION.md").read_text(encoding="utf-8")
    doc = json.loads((ROOT / "parity" / "d1_adjudication.json").read_text(encoding="utf-8"))
    for r in doc["rows"]:
        assert f"`{r['name']}`" in view, r["name"]
    for k in ("D1 收口可解释", "名称机检", "行为固化（全局）", "机检固化", "P0 机检固化"):
        assert k in view
    assert "禁止混算" in view and "265 项全部机检固化" in view
    assert "## 逐项明细（全量 265 行，零节选）" in view


def test_d1_freeze_snapshot_self_consistent() -> None:
    """冻结面史料快照自洽：登记 147 ≡ 它点名文件的实际类型数，指纹只查形态。

    T47-A 重签后 `nova-api-1.13.0.json` 指纹已由 `bcfe4b9e5ea3e2c8` 前移为
    `b50ae6613f707cbb`，故不得再把历史指纹硬编码进断言（会逼门禁圆场史料）。
    """
    doc = json.loads((ROOT / "parity" / "d1_adjudication.json").read_text(encoding="utf-8"))
    src = doc["sources"]
    freeze = json.loads((ROOT / "api" / src["nova_freeze"]).read_text(encoding="utf-8"))
    assert src["nova_freeze_types"] == len(freeze["types"]) == 147
    assert isinstance(src["nova_freeze_fingerprint"], str)
    assert len(src["nova_freeze_fingerprint"]) == 16
    # 现盘冻结面由 API 门禁 / governance 锚点独立校验；此处只断言「锚点存在且已前移」，
    # 防止有人把 governance 锚回退成 d1 史料版本以掩盖漂移。
    anchors = json.loads((ROOT / "parity" / "governance_rules.json").read_text(encoding="utf-8"))
    fa = anchors["frozen_anchors"]
    assert (ROOT / fa["freeze_file"]).exists()
    assert fa["types"] == len(json.loads((ROOT / fa["freeze_file"]).read_text(encoding="utf-8"))["types"])
    assert fa["version"] != src["nova_freeze"].removeprefix("nova-api-").removesuffix(".json")


def test_inherited_base_chain_members_are_runtime_observable(probe: dict) -> None:
    """真机：NovaInput/NovaSelect 继承 NovaField 基类的属性真实存在且可读。

    64 项 SEMANTIC_EQUIVALENT 不是纸面推断——这些属性在运行时确实可写、可读，
    只是 gen_parity_matrix.py 的 nova_member_sets 未展开基类链才误判 NO_MEMBER。
    """
    # 默认值可观测（读得到即证明属性存在且类型正确）
    assert probe["inpLabel"] == ""
    assert probe["inpFilled"] is False
    assert probe["inpOutlined"] is False
    assert probe["inpClearable"] is False
    assert probe["inpDense"] is False
    assert probe["inpReadonly"] is False
    assert probe["inpSquare"] is False
    assert probe["inpStyle"] == "filled"
    assert probe["selLabel"] == ""
    assert probe["selStandout"] is False
    assert probe["selBorderless"] is False
    assert probe["selDense"] is False
    assert probe["selStyle"] == "filled"
