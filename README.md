<div align="center">

<img src="https://raw.githubusercontent.com/eagleye-china/pyside-nova/main/src/pyside_nova/resources/icons/pyside-nova-logo-sealed.svg" alt="pyside-nova flagship seal · CARF · v1.16.0" width="200" />

# PySide-Nova

> **PySide-Nova is the Quasar of the QML world.**
> **PySide-Nova，QML 世界的 Quasar。**

**An enterprise-grade, cross-platform Qt Quick component library for PySide6.**
*Inspired by Quasar · Built on Qt Quick for PySide6.*

**One component set. Desktop, mobile and industrial large-screen.** Built on Qt's native
rendering engine, Nova turns professional UI craft into standardized components and
*Prescient Layout Shells* — safe margins, theme wiring, responsive rules and boundary
fallbacks are built in, so developers who are not UI specialists still ship polished,
stable, industrial-grade interfaces.

[![CI](https://github.com/eagleye-china/pyside-nova/actions/workflows/ci.yml/badge.svg)](https://github.com/eagleye-china/pyside-nova/actions/workflows/ci.yml)
[![PyPI](https://img.shields.io/pypi/v/pyside-nova)](https://pypi.org/project/pyside-nova/)
[![Python](https://img.shields.io/pypi/pyversions/pyside-nova)](https://pypi.org/project/pyside-nova/)
[![Qt](https://img.shields.io/badge/Qt-Qt%20Quick%206.8+-41cd52)](https://www.qt.io/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://github.com/eagleye-china/pyside-nova/blob/main/LICENSE)
[![Status](https://img.shields.io/badge/status-v1.16.0%20dev-blue)](https://github.com/eagleye-china/pyside-nova/blob/main/CHANGELOG.md)
[![GitHub Stars](https://img.shields.io/github/stars/eagleye-china/pyside-nova?style=social)](https://github.com/eagleye-china/pyside-nova)

</div>

> 🇨🇳 中文文档：**[README_zh.md](https://github.com/eagleye-china/pyside-nova/blob/main/README_zh.md)**

## Status at a glance

| Item | Value |
|---|---|
| **Version** | **1.16.0** — additive minor: `NovaSmart` (23rd composite root, an excellent smart-factory cognitive-foundation stage shell) landed; 157 types re-signed with fingerprint `d7a35b44aabff803`. **1.15.0** (`NovaKiosk`, 22nd root), **1.14.0** and earlier are history — see `CHANGELOG.md` |
| **Parity baseline (pinned)** | Quasar **2.35.5** (verified against official releases; pinned until P0 debt cleared · D4) |
| **Observed upstream** | Quasar **2.36.0** (registered from official GitHub Releases + npm registry; pinned stays 2.35.5 until P0 debt cleared · D4) |
| **Public QML types** | **157** — Controls 101 · Behaviors 13 · Services 16 · Design 4 · Composite.LayoutShell **23** |
| **API freeze** | 157 types · fingerprint `d7a35b44aabff803` (1.16.0 `NovaSmart` additive, T59 in-place sealed re-sign; T58 interim `c08fac3babdcf539` retained as history; 1.15.0 `09f26bca59643101` additive `NovaKiosk`; 1.14.0 / `35c0bf7d49e5929a` and earlier retained as history, never rewritten) |
| **Runtime** | Python ≥ 3.10 · PySide6 ≥ 6.8 (verified on **6.12.0**) · Windows / macOS / Linux |
| **Quality gates** | static 3/3 PASS · qmllint 0 error · ceiling audit 23/23 instantiation + 69/69 illegal-input + RTL 23/23 · full-library pytest sharded (15 PASS / 9 known-dependency FAIL / 2 Qt-upstream CRASH, see §"Engineering & release gates") |

- **Flagship Standard**: Robustness · Solidity · Aesthetics · Prescience
- **Methodology**: **CARF** — Conceive, Achieve, Refine, Freeze — Culminate to the peak
  ([母法卷首宣言](https://github.com/eagleye-china/pyside-nova/blob/main/docs/CONSTITUTION.md)) · all 23 composite root containers audited to the ceiling
  ([ceiling ledger](https://github.com/eagleye-china/pyside-nova/blob/main/docs/prescript/AUDIT_CEILING.md))
- **Constitution**: [docs/CONSTITUTION.md](https://github.com/eagleye-china/pyside-nova/blob/main/docs/CONSTITUTION.md) (mother law) + [docs/COMPOSITION_CONSTITUTION.md](https://github.com/eagleye-china/pyside-nova/blob/main/docs/COMPOSITION_CONSTITUTION.md) (Layout Shell sub-law)
- **White papers**: [Flagship White Paper](https://github.com/eagleye-china/pyside-nova/blob/main/docs/prescript/WHITEPAPER.md) · [Prescient Layout Shell Frozen Spec](https://github.com/eagleye-china/pyside-nova/blob/main/docs/prescript/SPEC_FREEZE.md)
- **Authoritative index**: [docs/COMPONENT_LIST.md](https://github.com/eagleye-china/pyside-nova/blob/main/docs/COMPONENT_LIST.md) — generated, never hand-edited

## Why pyside-nova

Qt Quick Controls covers the basics, but enterprise apps need the *whole* Quasar story:
opinionated theming, breakpoints, icon sets, form systems, data tables, notifications,
and — above all — a page skeleton that already looks right. Three structural problems
keep recurring in cross-platform GUI work:

- **Fragmented platforms.** Desktop, mobile and large-screen builds drift into separate
  codebases, duplicating the same business logic and diverging on design.
- **The Web-shell ceiling.** Browser-kernel stacks ship heavy, start slow, accumulate
  memory over 7×24 uptime, and are weak on serial / USB / CAN / video hardware — with
  almost no mobile or large-screen story.
- **Stability vs. beauty, pick one.** Native code is solid but slow to build; Web UI is
  flexible but drops frames. Few teams own an asset that delivers both.

**pyside-nova borrows Quasar's component-driven ideas and adapts them to Python desktop
development**, with a Quasar-familiar API so Vue/Quasar developers feel at home — and a
frozen, audit-friendly enterprise release process for everyone else. It is inspired by
Quasar, not a port or fork of it ([relationship & credit](https://github.com/eagleye-china/pyside-nova/blob/main/docs/QUASAR_ACKNOWLEDGEMENT.md)).

> **One-line position:** steadier than Electron, broader than Flutter, faster than
> per-platform native development — one component set, native-grade fluency on every screen.

## Architecture

```
┌──────────────────────────────────────────────────────────┐
│  Business Applications        业务应用层                  │  pages · tools · data
├──────────────────────────────────────────────────────────┤
│  Prescient Layout Shell       组合根容器层（23 项）        │  skeleton · slots · identity
├──────────────────────────────────────────────────────────┤
│  Controls / Behaviors         基础组件层                  │  buttons · lists · dialogs · forms
├──────────────────────────────────────────────────────────┤
│  Services / Design            主题与设计基座              │  NovaTheme · NovaMotion · NovaScreen
└──────────────────────────────────────────────────────────┘
```

**Five QML modules**, all shipped inside the wheel:

| Module | Types | Responsibility |
|---|---:|---|
| `Nova.Controls` | 101 | Single-responsibility controls, layout primitives, form & data widgets |
| `Nova.Behaviors` | 13 | Attached interaction behaviors (ripple, drag, hover, focus ring …) |
| `Nova.Services` | 16 | Singletons: `NovaTheme`, `NovaScreen`, `NovaPlatform`, `NovaI18n` … |
| `Nova.Design` | 4 | Design language: `NovaMotion` (transitions), a11y design variables |
| `Nova.Composite.LayoutShell` | 23 | The 23 business-free composite root containers (13 incubable shells + 10 layout primitives) |

> Direction of dependency is strictly downward. A Layout Shell never imports business
> code, never hard-codes a menu/route/copy, and can always be previewed standalone in
> the Gallery.

## Features

- 🎨 **Three-tier design tokens** — base → semantic → component tokens in the `NovaTheme`
  singleton; light/dark with one call; runtime brand re-skinning.
- 🧩 **Quasar-style API** — `QBtn → NovaBtn`, `QCard → NovaCard`; property names aligned,
  near-zero learning cost for Quasar developers.
- 🧱 **Slot system** — Quasar slots mapped to QML: default slot → `default property alias`,
  named slots → composed sub-components, scoped slots → `Component` delegates.
- 🏗️ **23 Prescient Layout Shells** — page skeletons with fixed slots, safe margins,
  breakpoint collapse, theme wiring and *per-component visual identity*; no two look alike.
- 🖥️ **Breakpoints** — `NovaScreen` ports Quasar's Screen plugin 1:1
  (xs/sm/md/lg/xl = 600/1024/1450/1920, `is*` / `lt*` / `gt*`).
- 🖼️ **Dual-channel icons** — `NovaIcon { icon: "mdi:home" }` resolves MDI / Material
  icons from a local pack (offline) with automatic CDN fallback.
- 🎬 **Unified motion** — every Shell animation reads `NovaMotion.duration()` and
  `NovaMotion.easingStandard`; `reducedMotion` short-circuits all transitions and
  `speedFactor` retimes the whole library at once.
- ♿ **A11y by contract** — 157/157 types registered as interactive / semantic /
  decorative; decorative containers deliberately carry no `Accessible.*` noise.
- 📦 **pip-ready** — QML modules ship inside the wheel; one line to bootstrap.
- ✅ **Verified, not promised** — static gate (a11y → API freeze → qmllint) 3/3, qmllint
  0 error, ceiling audit 23/23 instantiation + 69/69 illegal-input + RTL 23/23 on a real
  QML engine; full-library pytest is sharded (Qt upstream crash boundary, see gates below).

## The 23 Prescient Layout Shells

All 23 live in `Nova.Composite.LayoutShell`, are frozen public types, and each owns a
distinct structural identity element (pure decoration, zero business semantics).

| Category | Component | Typical scenario | Identity element |
|---|---|---|---|
| Primary nav (4) | `NovaSidebar` | Tools, back office, AI workbench | Brand gradient rail + floating sidebar card |
| Primary nav (4) | `NovaTopNavigation` | Lightweight config tools | Capsule nav bar + floating dropdown |
| Primary nav (4) | `NovaDualSide` | Editors, configurators, node tools | Center dot-grid canvas + dual floating panels |
| Primary nav (4) | `NovaTabShell` | Multi-document / multi-task | Material tab bar + underline indicator |
| Multi-column (3) | `NovaThreeColumn` | Tree → list → detail, galleries | Three-step depth tones + drag grips |
| Multi-column (3) | `NovaCompare` | Side-by-side diff | Center seam handle + A/B color bands |
| Multi-column (3) | `NovaCardGrid` | Card grids, asset/template markets | Filter toolbar + Flow grid skeleton |
| Overlay (2) | `NovaModal` | Modal config & form dialogs | Top tri-color bar + catcher + elevation |
| Overlay (2) | `NovaDrawerPanel` | Non-modal temporary side panel | Edge gradient rail + grabber |
| Standalone (2) | `NovaSetupWizard` | Install / new-project / init flows | Three-state step timeline |
| Standalone (2) | `NovaBlankPage` | Clean single page, embedded sub-page | Centered reading column |
| Root shell (3) | `NovaDesktop` | Desktop app root | Window control dots + layered bars |
| Root shell (3) | `NovaMobile` | Mobile app root | Dynamic island + home indicator |
| Root shell (3) | `NovaFlexLayout` | Large-screen / HMI | Column-driven floating panel grid |
| AI window (1) | `NovaChat` | AI assistant main window | Six-track, per-track exclusive signatures |
| AI workbench (3) | `NovaAgent` | Agent task-execution workbench | DAG task rail + gradient edge + approval band |
| AI workbench (3) | `NovaDE` | Digital-employee role workbench | Diamond role badge + stacked queue cards + SLA rail |
| AI workbench (3) | `NovaCopilot` | Collaborative copilot panel | Capsule suggestion rail + confirmation levels + undo arc |
| Intent orbit (1) | `NovaOrbit` | Intent-orbit workbench | Tri-rail hairlines + bifurcation marks + topology dot-matrix |
| Incubator (1) | `NovaIncubator` | Application incubator workbench | Four-stage wedge bar + seven-zone ring + certificate seal |
| Intelligence (1) | `NovaAIReport` | AI report workbench | Benchmark band + attribution rail |
| Intelligence (1) | `NovaKiosk` | Industrial kiosk terminal | Three-role band + manual gate overlay |
| Intelligence (1) | `NovaSmart` | Excellent smart-factory cognitive foundation | Six threads + five questions + closed loop + L1–L5; zero HMI semantics |

> Slots follow one semantic contract so a business page can migrate between shells.
> The full property/signal/slot tables and dependency lists live in the
> [module README](https://github.com/eagleye-china/pyside-nova/blob/main/src/pyside_nova/qml/Nova/Composite/LayoutShell/README.md).

## Shell emblems & incubation matrix

Every **incubable shell** (13 total: 12 `nova-forge prescript` recipes P1–P12 plus
the `NovaIncubator` host) owns its own hue-derived emblem, application icon,
signature dark theme and a Windows dark title bar. Emblems live in
`src/pyside_nova/resources/images/`, generated from the `catalog.py` hue ledger —
never hand-edited. The four-part contract (emblem / icon / signature dark /
`prescript` registration) is documented in the
[壳组件创建与孵化接入 SOP](https://github.com/eagleye-china/pyside-nova/blob/main/knowledge-base/%E5%A3%B3%E7%BB%84%E4%BB%B6%E5%88%9B%E5%BB%BA%E4%B8%8E%E5%AD%B5%E5%8C%96%E6%8E%A5%E5%85%A5SOP-v1.0.0.md).

| Recipe | Shell | Hue | Emblem |
|---|---|---:|---|
| P1 | `NovaAgent` | 233° | <img src="https://raw.githubusercontent.com/eagleye-china/pyside-nova/main/src/pyside_nova/resources/images/emblem-agent.svg" alt="NovaAgent" width="160" /> |
| P2 | `NovaCopilot` | 266° | <img src="https://raw.githubusercontent.com/eagleye-china/pyside-nova/main/src/pyside_nova/resources/images/emblem-copilot.svg" alt="NovaCopilot" width="160" /> |
| P3 | `NovaDE` | 205° | <img src="https://raw.githubusercontent.com/eagleye-china/pyside-nova/main/src/pyside_nova/resources/images/emblem-de.svg" alt="NovaDE" width="160" /> |
| P4 | `NovaOrbit` | 243° | <img src="https://raw.githubusercontent.com/eagleye-china/pyside-nova/main/src/pyside_nova/resources/images/emblem-orbit.svg" alt="NovaOrbit" width="160" /> |
| P5 | `NovaDesktop` | 223° | <img src="https://raw.githubusercontent.com/eagleye-china/pyside-nova/main/src/pyside_nova/resources/images/emblem-desktop.svg" alt="NovaDesktop" width="160" /> |
| P6 | `NovaChat` | 216° | <img src="https://raw.githubusercontent.com/eagleye-china/pyside-nova/main/src/pyside_nova/resources/images/emblem-chat.svg" alt="NovaChat" width="160" /> |
| P7 | `NovaMobile` | 193° | <img src="https://raw.githubusercontent.com/eagleye-china/pyside-nova/main/src/pyside_nova/resources/images/emblem-mobile.svg" alt="NovaMobile" width="160" /> |
| P8 | `NovaFlexLayout` | 176° | <img src="https://raw.githubusercontent.com/eagleye-china/pyside-nova/main/src/pyside_nova/resources/images/emblem-flex.svg" alt="NovaFlexLayout" width="160" /> |
| P9 | `NovaSetupWizard` | 168° | <img src="https://raw.githubusercontent.com/eagleye-china/pyside-nova/main/src/pyside_nova/resources/images/emblem-wizard.svg" alt="NovaSetupWizard" width="160" /> |
| P10 | `NovaAIReport` | 258° | <img src="https://raw.githubusercontent.com/eagleye-china/pyside-nova/main/src/pyside_nova/resources/images/emblem-aireport.svg" alt="NovaAIReport" width="160" /> |
| P11 | `NovaKiosk` | 312° | <img src="https://raw.githubusercontent.com/eagleye-china/pyside-nova/main/src/pyside_nova/resources/images/emblem-kiosk.svg" alt="NovaKiosk" width="160" /> |
| P12 | `NovaSmart` | 40° | <img src="https://raw.githubusercontent.com/eagleye-china/pyside-nova/main/src/pyside_nova/resources/images/emblem-smart.svg" alt="NovaSmart" width="160" /> |
| Host | `NovaIncubator` | 283° | <img src="https://raw.githubusercontent.com/eagleye-china/pyside-nova/main/src/pyside_nova/resources/images/emblem-incubator.svg" alt="NovaIncubator" width="160" /> |

## Installation

```bash
pip install pyside-nova          # from PyPI
pip install -e ".[dev]"          # local development
```

## Quick start

```python
# main.py
import sys
from PySide6.QtGui import QGuiApplication
from PySide6.QtQml import QQmlApplicationEngine
from pyside_nova import init_nova

app = QGuiApplication(sys.argv)
engine = QQmlApplicationEngine()
init_nova(engine)          # registers all Nova.* QML import paths
engine.load("main.qml")
sys.exit(app.exec())
```

> **High-frequency pitfall:** call `init_nova(engine)` before `engine.load(...)`. It registers all `Nova.*` QML import paths; skipping it makes Qt report `module "Nova.Controls" is not installed`.

```qml
// main.qml
import QtQuick
import QtQuick.Controls.Basic
import Nova.Services
import Nova.Controls
import Nova.Behaviors

ApplicationWindow {
    visible: true
    color: NovaTheme.page

    Column {
        anchors.centerIn: parent
        spacing: 12
        NovaBtn { text: "Primary action" }
        NovaChip { text: "QML"; removable: true }
        Rectangle {
            width: 140; height: 60; radius: 8
            color: NovaTheme.primary
            NovaRipple { }
        }
        NovaBtn {
            icon: "🔔"
            round: true
            NovaBadge { text: "99+" }
        }
    }
}
```

Start from a Layout Shell when you need a whole application frame:

```qml
import QtQuick
import Nova.Composite.LayoutShell
import Nova.Controls

NovaSidebar {
    anchors.fill: parent
    sidebarSize: 260
    sidebarSlot: NovaText { text: "Navigation injected by the app" }
    contentSlot: MyBusinessPage { }   // supplied by your application
    footerSlot: NovaText { text: "Powered by pyside-nova" }
}
```

> **API note**: the accent-color property is named `tint` (not `color`) because `color`
> clashes with the base `Rectangle` property in QML — same visual role as QBtn's `color`.

### Gallery

```bash
python examples/gallery_launch.py             # full gallery (sidebar + 20 Shell pages)
python examples/gallery/layout_shells.py      # gallery launcher
python examples/layout_shell/agent/run.py     # one standalone Shell demo
```

## Project layout (src layout)

```
pyside-nova/
├── pyproject.toml                  # hatchling packaging, QML ships in the wheel
├── src/pyside_nova/
│   ├── __init__.py                 # init_nova(engine)
│   ├── __about__.py                # single source of version truth
│   └── qml/Nova/
│       ├── Controls/               # 91 controls & layout primitives
│       ├── Behaviors/              # 13 attached behaviors
│       ├── Services/               # 16 singletons (NovaTheme / NovaScreen / …)
│       ├── Design/                 # 4 design-language types (NovaMotion / …)
│       └── Composite/LayoutShell/  # 20 composite root containers + qmldir + README
├── examples/
│   ├── demo/                       # compact demo
│   ├── gallery/                    # component gallery (sidebar + pages)
│   └── layout_shell/               # 20 standalone Shell demos
├── docs/                           # constitutions, white papers, generated indexes
├── scripts/                        # generators, gates, icon fetch, local deploy
├── tests/                          # 478 pytest cases
└── .github/workflows/              # CI (Win+Linux) and PyPI trusted release
```

Every `.py` / `.qml` file starts with a two-line header comment — line 1 is the
full subpath starting from `src/`, line 2 is a one-sentence description that
feeds the API docs. Date-stamp headers are forbidden.

## Cross-platform comparison

| Dimension | pyside-nova | Electron | Flutter | Native per-platform |
|---|---|---|---|---|
| Desktop performance | Native rendering, memory-friendly | Heavy kernel, large footprint | Desktop less mature | Best, highest cost |
| Mobile | Android packaging, component reuse | Essentially unsupported | Strong | Separate codebase per OS |
| Large-screen / embedded | Qt's home turf | Long-run frame drops | Weaker | Vendor-dependent |
| Hardware I/O | Serial / USB / CAN / video, complete | Weak | Limited | Complete |
| Language | Python + QML | JS/TS + Web | Dart | Per-platform |
| Ecosystem | Python data & scripting | npm | Dart | Isolated |
| Dev efficiency | High, low learning curve | Fast for web devs | Requires Dart | Lowest |

> Qualitative comparison, not a benchmark. Choose against your team's skills, delivery
> window and target platforms. Qt/PySide6 is most balanced when desktop + mobile +
> large-screen + hardware I/O appear in the same product.

## Use cases

- Enterprise desktop tools, IDEs and plugin workbenches
- AI assistant clients, conversation and content-management surfaces
- Configuration managers, resource browsers, icon and template libraries
- Android companion apps and lightweight mobile tools
- Industrial HMI, control-room large screens, data-visualization consoles
- Professional terminals interfacing serial, USB, CAN or video streams

## Engineering & release gates

```bash
python scripts/check_all.py --tier static     # a11y -> API freeze -> qmllint (seconds)
python scripts/check_all.py --tier dynamic    # perf / visual / soak / HiDPI (minutes)
python scripts/check_all.py --tier all        # full 8-gate freeze acceptance
pytest -q                                    # 478 cases
python -m build                              # sdist + wheel
```

- **API freeze** — public `property` / `signal` / `function` / `alias` signatures are
  snapshotted into `api/nova-api-1.0.0.json`; private `_` members are excluded.
  Destructive API changes require a MAJOR bump and a single batch re-sign.
- **Generated artifacts** — `COMPONENT_LIST.md`, `API_FREEZE.md`, `A11Y_MATRIX.md`,
  `docs/ai/api/*.json` are produced by generators; never hand-edit them.
- **Lint budget** — qmllint errors are zero-tolerance; warnings are capped by
  `tests/lint-baseline.json`.
- **Documentation hierarchy** — white paper sets the tone, the frozen spec sets the
  red lines, `COMPONENT_LIST.md` is the single source of truth on maturity.

### Release to PyPI (Trusted Publishing)

1. GitHub repo → Settings → Environments → create `pypi`
2. PyPI → Publishing → add Trusted Publisher (repo + workflow `release.yml` + env `pypi`)
3. Tag and push:

```bash
git tag v1.0.0
git push origin v1.0.0
```

## Versioning strategy

- Independent SemVer; version numbers are not locked to Quasar releases.
- **Patch** (e.g. `1.2.0 → 1.2.1`) is for private-token and delivery polish with zero public API drift; the API contract stays at `1.2.0`.
- **Additive public types** bump minor and require a single batch freeze re-sign; destructive signature changes require major.
- Published property names are never removed or renamed; semantics may only be appended, and aliases are forbidden.
- Runtime floor: Python ≥ 3.10 · PySide6 ≥ 6.8 (verified on 6.12.0).

## Documentation

- [Flagship White Paper](https://github.com/eagleye-china/pyside-nova/blob/main/docs/prescript/WHITEPAPER.md) — manifesto, architecture,全端方案
- [Prescient Layout Shell Frozen Spec](https://github.com/eagleye-china/pyside-nova/blob/main/docs/prescript/SPEC_FREEZE.md) — acceptance red lines & slot contract
- [Layout Shell module README](https://github.com/eagleye-china/pyside-nova/blob/main/src/pyside_nova/qml/Nova/Composite/LayoutShell/README.md) — all 20 contracts & dependency lists
- [Component index](https://github.com/eagleye-china/pyside-nova/blob/main/docs/COMPONENT_LIST.md) — 146 types, generated
- [Relationship with Quasar & credit](https://github.com/eagleye-china/pyside-nova/blob/main/docs/QUASAR_ACKNOWLEDGEMENT.md) — inspired by, not a fork
- [Architecture Constitution](https://github.com/eagleye-china/pyside-nova/blob/main/docs/CONSTITUTION.md) · [Composition Constitution](https://github.com/eagleye-china/pyside-nova/blob/main/docs/COMPOSITION_CONSTITUTION.md)
- [Ecosystem Parity](https://github.com/eagleye-china/pyside-nova/blob/main/docs/ECOSYSTEM_PARITY.md) · [CHANGELOG](https://github.com/eagleye-china/pyside-nova/blob/main/CHANGELOG.md)

## License

[MIT](https://github.com/eagleye-china/pyside-nova/blob/main/LICENSE)

<p align="center"><sub>If this project helps you, you can <a href="https://ifdian.net/a/eagleye168600">buy me a coffee</a> ☕ — entirely optional, no strings attached.</sub></p>

---

<div align="center">

**One component set. Every screen.**

*Native-grade performance · enterprise-grade discipline · flagship-grade finish*

</div>
