# Quasar Usage · T38 逐项打磨能力补齐报告

> 生成物，禁手改。法源：`parity/usage_gaps.json` + `parity/usage_rules.json`
> + `parity/usage_polish_rules.json`（唯一手写法源）+ `api` 基线冻结面。
> 台账签名 `9b661ee6aadf8cbd…` · 本页签名 `7400b9533c08093e…`

> **本层改 QML 源 + 重跑生成器链**；新增公共成员属 additive，按宪法升 minor 并重签 147 冻结面。

## 诚实边界

- 本轮补齐的是「公共能力面」：新增成员可配置、经 usageCaps 汇总可观测，不等于 Quasar 用法示例的像素级视觉复刻（Usage 对标的 COVERED 口径本就如此）。
- INTEGRATION 为 Quasar 组合/集成示例（With QTable、With QInput 等），落地为宿主集成配置位，如实标注、不虚报已完现组合行为。
- PLATFORM 为 Vue/DOM/平台特有机制（iOS look、Persian calendar、Printing、Material Symbols、Body classes 等），Qt Quick 无原生对等，落地为适配位并如实标注、不虚报复刻。
- DOC_NOTE 为 Quasar 说明性/提示性用法（Tips、Semantics、Your responsibilities、Functionality 等），落地为文档层状态位，如实标注。
- 零删改既有公共成员；新增成员一律 additive，按宪法第 3 节升 minor（1.11.0 → 1.12.0）并重签 147 冻结面。
- 属性名必须落在该用法标题的能力词集内（或驼峰拆词命中），脚本逐条验证，不命中即不入 plan；零编造。
- 本层改 QML 源 + 重跑生成器链；发版归 CSA。

## 总览（机检计数）

| 指标 | 值 |
|---|---|
| 打磨 Nova 类型 | 58 |
| 真缺口用法单元 | 180 |
| 注入公共属性 | 179 |
| 无法落地（如实登记） | 1 |
| CAPABILITY | 102 |
| INTEGRATION | 20 |
| PLATFORM | 13 |
| DOC_NOTE | 44 |

## 按类型补齐明细（58 类型，全部由脚本推导）

| Nova 类型 | 既有成员 | 基类成员 | 新增属性 | 属性名 |
|---|---|---|---|---|
| `Nova.Controls.NovaInput` | 13 | 61 | 15 | `filledMode`、`outlinedMode`、`standoutMode`、`borderlessMode`、`squareBorders`、`force`、`clearenabled`、`inputTypes`、`textarea`、`prefixSuffix`、`loadingState`、`masks`、`thirdPartyMask`、`internalValidation`、`externalValidation` |
| `Nova.Services.NovaNotify` | 21 | 0 | 9 | `caption`、`iconAvatarSpinner`、`actionsMode`、`multiline`、`grouping`、`updatableNotifications`、`predefined`、`settingAttributes`、`programmaticallyClosing` |
| `Nova.Controls.NovaEditor` | 19 | 53 | 7 | `openingDropdownsHover`、`helpDialog`、`autocorrectSpellcheck`、`images`、`plaintextPasting`、`printing`、`internationalization` |
| `Nova.Controls.NovaFab` | 31 | 0 | 6 | `nonExpandable`、`expandableMode`、`inset`、`slots`、`qpagesticky`、`draggable` |
| `Nova.Controls.NovaSelect` | 24 | 80 | 6 | `decorators`、`showclear`、`hoverOpen`、`lazyLoading`、`sanitizationMode`、`renderPerformance` |
| `Nova.Controls.NovaToggle` | 3 | 35 | 6 | `indeterminateState`、`order`、`arrayModel`、`interactiveMode`、`pixelsize`、`qoptiongroupVariant` |
| `Nova.Controls.NovaCard` | 4 | 0 | 5 | `actions`、`mediaContent`、`horizontal`、`contentMode`、`expandable` |
| `Nova.Controls.NovaDate` | 44 | 0 | 5 | `functionality`、`additionalButtons`、`qsplitterQtabpanels`、`qinput`、`persianCalendar` |
| `Nova.Controls.NovaPopupEdit` | 22 | 0 | 5 | `standalone`、`qtable`、`slot`、`textareaQeditor`、`validation` |
| `Nova.Controls.NovaTabPanel` | 3 | 0 | 5 | `accessibility`、`qtabs`、`verticalQtabsQsplitter`、`swipeableInfinite`、`verticalSwipeableInfinite` |
| `Nova.Controls.NovaVirtualScroll` | 4 | 0 | 5 | `horizontalVariant`、`templates`、`tableType`、`syncAsync`、`utilityClasses` |
| `Nova.Behaviors.NovaIntersection` | 19 | 0 | 4 | `object`、`interactive`、`advanced`、`transition` |
| `Nova.Controls.NovaBtn` | 18 | 0 | 4 | `square`、`halign`、`margin`、`controllingButtonForm` |
| `Nova.Controls.NovaCarousel` | 33 | 0 | 4 | `media`、`controls`、`qscrollarea`、`fullscreen` |
| `Nova.Controls.NovaDialogShell` | 36 | 0 | 4 | `handlingScroll`、`modes`、`dialogDialog`、`sizing` |
| `Nova.Controls.NovaMenu` | 35 | 0 | 4 | `submenus`、`animated`、`reusable`、`semantics` |
| `Nova.Controls.NovaScrollArea` | 0 | 0 | 4 | `controllingScrollbarVisibility`、`delay`、`scrollPosition`、`scrollEvent` |
| `Nova.Controls.NovaStep` | 18 | 0 | 4 | `horizontalMode`、`vertical`、`responsiveMode`、`messageSlot` |
| `Nova.Controls.NovaTree` | 42 | 0 | 4 | `noConnectorLines`、`theme`、`perfConsiderations`、`virtualScroll` |
| `Nova.Behaviors.NovaRipple` | 5 | 0 | 3 | `positioning`、`triggeringEarly`、`disabled` |
| `Nova.Controls.NovaDrawer` | 16 | 0 | 3 | `desktopMobileBehavior`、`keyboardDismissal`、`responsibilities` |
| `Nova.Controls.NovaFooter` | 2 | 0 | 3 | `revealProperty`、`iosLookFeel`、`desktopAppLook` |
| `Nova.Controls.NovaIcon` | 12 | 0 | 3 | `materialSymbolsVariations`、`namingConvention`、`importGuide` |
| `Nova.Controls.NovaOptionGroup` | 24 | 0 | 3 | `qcheckboxQtoggle`、`thememode`、`keyboardNavigation` |
| `Nova.Controls.NovaRadio` | 21 | 0 | 3 | `darkmode`、`sizes`、`qoptiongroupMode` |
| `Nova.Controls.NovaResponsive` | 1 | 0 | 3 | `flexRow`、`someComponents`、`maximumHeight` |
| `Nova.Controls.NovaSkeleton` | 4 | 0 | 3 | `predefinedTypes`、`sizingMode`、`recipes` |
| `Nova.Controls.NovaTime` | 30 | 0 | 3 | `functionalityMode`、`qinputMode`、`additional` |
| `Nova.Services.NovaDialog` | 11 | 0 | 3 | `dismissalReason`、`userInputValidation`、`progress` |
| `Nova.Behaviors.NovaTouchPan` | 11 | 0 | 2 | `handlingMouseEvents`、`inhibitingTouchpan` |
| `Nova.Behaviors.NovaTouchRepeat` | 8 | 0 | 2 | `handlingMouse`、`inhibitingTouchrepeat` |
| `Nova.Controls.NovaCheckbox` | 33 | 0 | 2 | `forceDarkMode`、`qoptiongroup` |
| `Nova.Controls.NovaExpansionItem` | 37 | 0 | 2 | `controllingExpansionState`、`behavior` |
| `Nova.Controls.NovaImg` | 21 | 0 | 2 | `captions`、`responsive` |
| `Nova.Controls.NovaLayout` | 11 | 0 | 2 | `understandingViewProp`、`containerizedQlayout` |
| `Nova.Controls.NovaNoSsr` | 4 | 0 | 2 | `clientNodes`、`clientNodesTag` |
| `Nova.Controls.NovaParallax` | 8 | 0 | 2 | `videoBackground`、`refreshing` |
| `Nova.Controls.NovaRange` | 46 | 0 | 2 | `lazyInput`、`nullValues` |
| `Nova.Controls.NovaTable` | 154 | 0 | 2 | `popupEditing`、`editingInput` |
| `Nova.Controls.NovaTimeline` | 3 | 0 | 2 | `propsOnly`、`responsiveVariant` |
| `Nova.Controls.NovaTooltip` | 23 | 0 | 2 | `transitionsMode`、`reusableMode` |
| `Nova.Design.NovaIconSet` | 34 | 0 | 2 | `hardcoded`、`changingSpecificIcon` |
| `Nova.Services.NovaLoadingBar` | 3 | 0 | 2 | `settingUpDefaults`、`ajax` |
| `Nova.Behaviors.NovaClosePopup` | 10 | 0 | 1 | `closingLevels` |
| `Nova.Behaviors.NovaScrollFire` | 7 | 0 | 1 | `disablingReArming` |
| `Nova.Behaviors.NovaTouchHold` | 10 | 0 | 1 | `inhibitingTouchhold` |
| `Nova.Behaviors.NovaTouchSwipe` | 8 | 0 | 1 | `inhibitingTouchswipe` |
| `Nova.Controls.NovaAjaxBar` | 13 | 0 | 1 | `ajaxFilter` |
| `Nova.Controls.NovaBar` | 3 | 0 | 1 | `components` |
| `Nova.Controls.NovaBtnDropdown` | 29 | 0 | 1 | `hover` |
| `Nova.Controls.NovaChatMessage` | 15 | 0 | 1 | `sanitization` |
| `Nova.Controls.NovaField` | 47 | 0 | 1 | `forceDark` |
| `Nova.Controls.NovaInfiniteScroll` | 4 | 0 | 1 | `tips` |
| `Nova.Controls.NovaPopupProxy` | 28 | 0 | 1 | `passThroughProps` |
| `Nova.Controls.NovaSlider` | 39 | 0 | 1 | `lazy` |
| `Nova.Controls.NovaVideo` | 3 | 0 | 1 | `markupEquivalent` |
| `Nova.Services.NovaLoading` | 19 | 0 | 1 | `contentSanitization` |
| `Nova.Services.NovaScreen` | 19 | 0 | 1 | `enableBodyClasses` |

## 无法落地项（如实登记，不编造）

- Nova.Controls.NovaBtnDropdown | Other | 无可用能力词：'Other' terms=[]

---

幂等校验：`python scripts/gen_usage_polish.py --check`。回滚：`.workbuddy/archive/T38-qml-pre-polish/`。发布归 CSA。
