# tests/nova_anchor.py
# T61 · 测试锚点唯一派生源：版本号 / 类型数 / 指纹 / 清单文件名一律从事实源派生
"""测试锚点唯一派生源（T61「存量历史锚清理专项」）。

**为什么存在**：11-28 ~ 12-01 间多个测试把「版本号 / 类型数 / 冻结指纹 / 清单
文件名」写成字面量（``nova-api-1.11.0.json``、``147``、``9966483dda5a53c4``…）。
每次重签都得人工追着改，漏一处就长期假红。T61 实测因此变红 5 个文件；其中
``test_i18n`` 的假红背后还压着一个真缺陷（``NovaBreadcrumbs`` RTL 起点算错）。

**派生链**（权威 → 派生，单向）：
1. 包版本：``src/pyside_nova/__about__.py::__version__``（版本唯一来源）
2. 冻结清单：``api/nova-api-{包版本}.json``（缺文件 → 报错并提示跑生成器）
3. 冻结锚：``parity/governance_rules.json::frozen_anchors``（治理侧唯一锚点）
4. 模块导出数：五个 ``qmldir`` 的导出行（源码侧事实）

**判据强度不降**：派生只消除「抄写」，不放松校验——清单仍须与现盘面逐成员一致、
指纹仍须由内容重算、模块计数仍须与 qmldir 逐层相等。
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = ROOT / "scripts"
API_DIR = ROOT / "api"
GOVERNANCE = ROOT / "parity" / "governance_rules.json"

if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))


def package_version() -> str:
    """包版本（唯一来源）。"""
    about = ROOT / "src" / "pyside_nova" / "__about__.py"
    for line in about.read_text(encoding="utf-8").splitlines():
        if line.startswith("__version__"):
            return line.split("=", 1)[1].strip().strip("\"'")
    raise AssertionError(f"{about} 缺 __version__")


def manifest_path(version: str | None = None) -> Path:
    """现行冻结清单路径；文件缺失即失败（不静默回落到旧清单）。"""
    v = version or package_version()
    path = API_DIR / f"nova-api-{v}.json"
    assert path.exists(), (
        f"缺少冻结清单 {path.name}（包版本 {v}）→ 先跑 scripts/gen_api_freeze.py")
    return path


def manifest(version: str | None = None) -> dict:
    return json.loads(manifest_path(version).read_text(encoding="utf-8"))


def frozen_anchor() -> dict:
    """治理侧冻结锚（``frozen_anchors``）：{version, types, fingerprint, freeze_file}。"""
    rules = json.loads(GOVERNANCE.read_text(encoding="utf-8"))
    return rules["frozen_anchors"]


def sealed_types() -> int:
    return int(frozen_anchor()["types"])


def sealed_fingerprint() -> str:
    return str(frozen_anchor()["fingerprint"])


def qmldir_exports() -> dict[str, int]:
    """五个 qmldir 的导出行计数（源码侧事实，与清单 counts.modules 三方互校）。"""
    import gen_api_freeze as gaf

    out: dict[str, int] = {}
    for layer in gaf.LAYERS:
        module, entries = gaf.read_qmldir(gaf.QML_ROOT / layer / "qmldir")
        out[module] = len(entries)
    return out


def declared_freeze_types(matrix: dict) -> dict:
    """按矩阵自报的 ``sources.nova_freeze`` 取冻结面 types（不假定「最新」）。

    若矩阵把冻结面停在旧版本，这里如实取旧清单——**不冒充现行**；
    是否前移由生成器守卫 + CSA 明示决定（见 ``gen_parity_matrix.py --force-resign``）。
    """
    name = matrix["sources"]["nova_freeze"]
    path = API_DIR / name
    assert path.exists(), f"矩阵声明 {name} 但 api/ 下不存在（法源链悬空）"
    return json.loads(path.read_text(encoding="utf-8"))["types"]
