# Quasar Usage 用法逐项对标台账

> 生成物，禁手改。法源：`upstream/usage-manifest-2.35.5.json`（真实抓取）
> + `parity/matrix.json`（nova 映射）+ `api` 冻结面（能力词）+ `parity/usage_rules.json`（手写规则）。
> 签名 `7f54c230e1ccea3d…` · pinned 2.35.5 · nova-api-1.14.0.json

## 口径（诚实边界，零虚报）

- COVERED 仅表示「Nova 对应类型存在名称可机检命中该用法语义的能力属性」，不等于示例逐像素复刻；
- REVIEW 表示有 Nova 类型但名称未命中，需人工/源码复核，既不虚报完现、也不武断判 GAP；
- NO_COUNTERPART 表示该 Quasar 项在 matrix 无 Nova 对应类型，如实标注；
- OUT_OF_SCOPE 表示 directive/plugin/面外生态层，Qt Quick 无直接对等，按 catalog disposition 如实标注。
- 零编造：不把未验证的能力写成已完现；GAP 打磨只针对人工复核确认后 CSA 指定的项。

## 总览

| 指标 | 值 |
|---|---|
| Quasar 项 | 156 |
| 有 Nova 对应类型 | 111 |
| 无 Nova 对应类型 | 45 |
| Usage 用法单元 | 941 |
| 用法示例锚点 | 1337 |
| COVERED（可机检命中） | 459 |
| REVIEW（有类型需人工核验） | 353 |
| NO_COUNTERPART（无类型） | 129 |
| 适用域内机检覆盖率 | 56.53% |

## 逐项明细

| Quasar | 类型 | Nova 类型 | 单元 | COVERED | REVIEW | NO_COUNTERPART |
|---|---|---|---|---|---|---|
| `AddressbarColor` | plugin | `—` | 0 | 0 | 0 | 0 |
| `AppFullscreen` | plugin | `—` | 1 | 0 | 0 | 1 |
| `AppNetwork` | plugin | `—` | 1 | 0 | 0 | 1 |
| `AppVisibility` | plugin | `—` | 1 | 0 | 0 | 1 |
| `AppWakeLock` | plugin | `—` | 1 | 0 | 0 | 1 |
| `BottomSheet` | plugin | `Nova.Controls.NovaBottomSheet` | 1 | 0 | 1 | 0 |
| `Brand` | plugin | `—` | 4 | 0 | 0 | 4 |
| `ClosePopup` | directive | `Nova.Behaviors.NovaClosePopup` | 2 | 1 | 1 | 0 |
| `Cookies` | plugin | `—` | 12 | 0 | 0 | 12 |
| `Dark` | plugin | `—` | 2 | 0 | 0 | 2 |
| `Dialog` | plugin | `Nova.Services.NovaDialog` | 9 | 3 | 6 | 0 |
| `DropZone` | directive | `—` | 4 | 0 | 0 | 4 |
| `IconSet` | plugin | `Nova.Design.NovaIconSet` | 5 | 3 | 2 | 0 |
| `Intersection` | directive | `Nova.Behaviors.NovaIntersection` | 5 | 4 | 1 | 0 |
| `Lang` | plugin | `—` | 5 | 0 | 0 | 5 |
| `Loading` | plugin | `Nova.Services.NovaLoading` | 5 | 3 | 2 | 0 |
| `LoadingBar` | plugin | `Nova.Services.NovaLoadingBar` | 2 | 2 | 0 | 0 |
| `LocalStorage` | plugin | `—` | 4 | 0 | 0 | 4 |
| `Meta` | plugin | `—` | 5 | 0 | 0 | 5 |
| `Morph` | directive | `Nova.Behaviors.NovaMorph` | 1 | 0 | 1 | 0 |
| `Mutation` | directive | `—` | 4 | 0 | 0 | 4 |
| `Notify` | plugin | `Nova.Services.NovaNotify` | 14 | 12 | 2 | 0 |
| `Platform` | plugin | `Nova.Services.NovaPlatform` | 1 | 0 | 1 | 0 |
| `QAjaxBar` | component | `Nova.Controls.NovaAjaxBar` | 2 | 1 | 1 | 0 |
| `QAvatar` | component | `Nova.Controls.NovaAvatar` | 1 | 0 | 1 | 0 |
| `QBadge` | component | `Nova.Controls.NovaBadge` | 1 | 0 | 1 | 0 |
| `QBanner` | component | `Nova.Controls.NovaBanner` | 1 | 0 | 1 | 0 |
| `QBar` | component | `Nova.Controls.NovaBar` | 3 | 1 | 2 | 0 |
| `QBreadcrumbs` | component | `Nova.Controls.NovaBreadcrumbs` | 3 | 0 | 3 | 0 |
| `QBreadcrumbsEl` | component | `Nova.Controls.NovaBreadcrumbsEl` | 3 | 0 | 3 | 0 |
| `QBtn` | component | `Nova.Controls.NovaBtn` | 16 | 11 | 5 | 0 |
| `QBtnDropdown` | component | `Nova.Controls.NovaBtnDropdown` | 5 | 2 | 3 | 0 |
| `QBtnGroup` | component | `Nova.Controls.NovaBtnGroup` | 1 | 0 | 1 | 0 |
| `QBtnToggle` | component | `Nova.Controls.NovaBtnToggle` | 4 | 1 | 3 | 0 |
| `QCard` | component | `Nova.Controls.NovaCard` | 6 | 5 | 1 | 0 |
| `QCardActions` | component | `Nova.Controls.NovaCardActions` | 6 | 0 | 6 | 0 |
| `QCardSection` | component | `Nova.Controls.NovaCardSection` | 6 | 0 | 6 | 0 |
| `QCarousel` | component | `Nova.Controls.NovaCarousel` | 13 | 12 | 1 | 0 |
| `QCarouselControl` | component | `Nova.Controls.NovaCarouselControl` | 13 | 2 | 11 | 0 |
| `QCarouselSlide` | component | `Nova.Controls.NovaCarouselSlide` | 13 | 0 | 13 | 0 |
| `QChatMessage` | component | `Nova.Controls.NovaChatMessage` | 4 | 2 | 2 | 0 |
| `QCheckbox` | component | `Nova.Controls.NovaCheckbox` | 15 | 12 | 3 | 0 |
| `QChip` | component | `Nova.Controls.NovaChip` | 1 | 0 | 1 | 0 |
| `QCircularProgress` | component | `—` | 1 | 0 | 0 | 1 |
| `QColor` | component | `—` | 11 | 0 | 0 | 11 |
| `QDate` | component | `Nova.Controls.NovaDate` | 17 | 13 | 4 | 0 |
| `QDialog` | component | `Nova.Controls.NovaDialogShell` | 8 | 6 | 2 | 0 |
| `QDrawer` | component | `Nova.Controls.NovaDrawer` | 6 | 5 | 1 | 0 |
| `QEditor` | component | `Nova.Controls.NovaEditor` | 12 | 11 | 1 | 0 |
| `QExpansionItem` | component | `Nova.Controls.NovaExpansionItem` | 5 | 2 | 3 | 0 |
| `QFab` | component | `Nova.Controls.NovaFab` | 12 | 12 | 0 | 0 |
| `QFabAction` | component | `Nova.Controls.NovaFabAction` | 12 | 4 | 8 | 0 |
| `QField` | component | `Nova.Controls.NovaField` | 18 | 16 | 2 | 0 |
| `QFile` | component | `—` | 11 | 0 | 0 | 11 |
| `QFooter` | component | `Nova.Controls.NovaFooter` | 4 | 4 | 0 | 0 |
| `QForm` | component | `Nova.Controls.NovaForm` | 1 | 0 | 1 | 0 |
| `QFormChildMixin` | component | `—` | 1 | 0 | 0 | 1 |
| `QHeader` | component | `Nova.Controls.NovaHeader` | 4 | 1 | 3 | 0 |
| `QIcon` | component | `Nova.Controls.NovaIcon` | 10 | 8 | 2 | 0 |
| `QImg` | component | `Nova.Controls.NovaImg` | 8 | 7 | 1 | 0 |
| `QInfiniteScroll` | component | `Nova.Controls.NovaInfiniteScroll` | 2 | 1 | 1 | 0 |
| `QInnerLoading` | component | `Nova.Controls.NovaInnerLoading` | 2 | 1 | 1 | 0 |
| `QInput` | component | `Nova.Controls.NovaInput` | 26 | 22 | 4 | 0 |
| `QIntersection` | component | `Nova.Behaviors.NovaIntersection` | 4 | 3 | 1 | 0 |
| `QItem` | component | `Nova.Controls.NovaItem` | 6 | 1 | 5 | 0 |
| `QItemLabel` | component | `Nova.Controls.NovaItemLabel` | 6 | 0 | 6 | 0 |
| `QItemSection` | component | `Nova.Controls.NovaItemSection` | 6 | 0 | 6 | 0 |
| `QKnob` | component | `Nova.Controls.NovaKnob` | 8 | 6 | 2 | 0 |
| `QLayout` | component | `Nova.Controls.NovaLayout` | 2 | 2 | 0 | 0 |
| `QLinearProgress` | component | `Nova.Controls.NovaLinearProgress` | 6 | 3 | 3 | 0 |
| `QList` | component | `Nova.Controls.NovaList` | 6 | 0 | 6 | 0 |
| `QMarkupTable` | component | `Nova.Controls.NovaMarkupTable` | 1 | 0 | 1 | 0 |
| `QMenu` | component | `Nova.Controls.NovaMenu` | 12 | 10 | 2 | 0 |
| `QNoSsr` | component | `Nova.Controls.NovaNoSsr` | 7 | 6 | 1 | 0 |
| `QOptionGroup` | component | `Nova.Controls.NovaOptionGroup` | 12 | 10 | 2 | 0 |
| `QPage` | component | `Nova.Controls.NovaPage` | 2 | 0 | 2 | 0 |
| `QPageContainer` | component | `—` | 2 | 0 | 0 | 2 |
| `QPageScroller` | component | `Nova.Controls.NovaPageScroller` | 3 | 2 | 1 | 0 |
| `QPageSticky` | component | `Nova.Controls.NovaPageSticky` | 2 | 1 | 1 | 0 |
| `QPagination` | component | `Nova.Controls.NovaPagination` | 7 | 3 | 4 | 0 |
| `QParallax` | component | `Nova.Controls.NovaParallax` | 5 | 5 | 0 | 0 |
| `QPopupEdit` | component | `Nova.Controls.NovaPopupEdit` | 7 | 6 | 1 | 0 |
| `QPopupProxy` | component | `Nova.Controls.NovaPopupProxy` | 4 | 3 | 1 | 0 |
| `QPullToRefresh` | component | `Nova.Controls.NovaPullToRefresh` | 4 | 3 | 1 | 0 |
| `QRadio` | component | `Nova.Controls.NovaRadio` | 11 | 8 | 3 | 0 |
| `QRange` | component | `Nova.Controls.NovaRange` | 17 | 13 | 4 | 0 |
| `QRating` | component | `Nova.Controls.NovaRating` | 10 | 7 | 3 | 0 |
| `QResizeObserver` | component | `Nova.Controls.NovaResizeObserver` | 1 | 0 | 1 | 0 |
| `QResponsive` | component | `Nova.Controls.NovaResponsive` | 4 | 3 | 1 | 0 |
| `QRouteTab` | component | `Nova.Controls.NovaRouteTab` | 16 | 4 | 12 | 0 |
| `QScrollArea` | component | `Nova.Controls.NovaScrollArea` | 7 | 4 | 3 | 0 |
| `QScrollObserver` | component | `Nova.Behaviors.NovaScrollObserver` | 1 | 0 | 1 | 0 |
| `QSelect` | component | `Nova.Controls.NovaSelect` | 25 | 19 | 6 | 0 |
| `QSeparator` | component | `Nova.Controls.NovaSeparator` | 1 | 0 | 1 | 0 |
| `QSkeleton` | component | `Nova.Controls.NovaSkeleton` | 5 | 4 | 1 | 0 |
| `QSlideItem` | component | `Nova.Controls.NovaSlideItem` | 1 | 0 | 1 | 0 |
| `QSlideTransition` | component | `Nova.Controls.NovaSlideTransition` | 1 | 0 | 1 | 0 |
| `QSlider` | component | `Nova.Controls.NovaSlider` | 15 | 11 | 4 | 0 |
| `QSpace` | component | `Nova.Controls.NovaSpace` | 1 | 0 | 1 | 0 |
| `QSpinner` | component | `Nova.Controls.NovaSpinner` | 1 | 0 | 1 | 0 |
| `QSpinnerAudio` | component | `—` | 1 | 0 | 0 | 1 |
| `QSpinnerBall` | component | `—` | 1 | 0 | 0 | 1 |
| `QSpinnerBars` | component | `—` | 1 | 0 | 0 | 1 |
| `QSpinnerBox` | component | `—` | 1 | 0 | 0 | 1 |
| `QSpinnerClock` | component | `—` | 1 | 0 | 0 | 1 |
| `QSpinnerComment` | component | `—` | 1 | 0 | 0 | 1 |
| `QSpinnerCube` | component | `—` | 1 | 0 | 0 | 1 |
| `QSpinnerDots` | component | `—` | 1 | 0 | 0 | 1 |
| `QSpinnerFacebook` | component | `—` | 1 | 0 | 0 | 1 |
| `QSpinnerGears` | component | `—` | 1 | 0 | 0 | 1 |
| `QSpinnerGrid` | component | `—` | 1 | 0 | 0 | 1 |
| `QSpinnerHearts` | component | `—` | 1 | 0 | 0 | 1 |
| `QSpinnerHourglass` | component | `—` | 1 | 0 | 0 | 1 |
| `QSpinnerInfinity` | component | `—` | 1 | 0 | 0 | 1 |
| `QSpinnerIos` | component | `—` | 1 | 0 | 0 | 1 |
| `QSpinnerOrbit` | component | `—` | 1 | 0 | 0 | 1 |
| `QSpinnerOval` | component | `—` | 1 | 0 | 0 | 1 |
| `QSpinnerPie` | component | `—` | 1 | 0 | 0 | 1 |
| `QSpinnerPuff` | component | `—` | 1 | 0 | 0 | 1 |
| `QSpinnerRadio` | component | `—` | 1 | 0 | 0 | 1 |
| `QSpinnerRings` | component | `—` | 1 | 0 | 0 | 1 |
| `QSpinnerTail` | component | `—` | 1 | 0 | 0 | 1 |
| `QSplitter` | component | `Nova.Controls.NovaSplitter` | 10 | 6 | 4 | 0 |
| `QStep` | component | `Nova.Controls.NovaStep` | 8 | 7 | 1 | 0 |
| `QStepper` | component | `Nova.Controls.NovaStepper` | 8 | 5 | 3 | 0 |
| `QStepperNavigation` | component | `Nova.Controls.NovaStepperNavigation` | 8 | 1 | 7 | 0 |
| `QTab` | component | `Nova.Controls.NovaTab` | 16 | 2 | 14 | 0 |
| `QTabPanel` | component | `Nova.Controls.NovaTabPanel` | 8 | 5 | 3 | 0 |
| `QTabPanels` | component | `Nova.Controls.NovaTabPanels` | 8 | 4 | 4 | 0 |
| `QTable` | component | `Nova.Controls.NovaTable` | 26 | 24 | 2 | 0 |
| `QTabs` | component | `Nova.Controls.NovaTabs` | 16 | 9 | 7 | 0 |
| `QTd` | component | `Nova.Controls.NovaTd` | 26 | 0 | 26 | 0 |
| `QTh` | component | `Nova.Controls.NovaTh` | 26 | 2 | 24 | 0 |
| `QTime` | component | `Nova.Controls.NovaTime` | 10 | 6 | 4 | 0 |
| `QTimeline` | component | `Nova.Controls.NovaTimeline` | 6 | 4 | 2 | 0 |
| `QTimelineEntry` | component | `Nova.Controls.NovaTimelineEntry` | 6 | 2 | 4 | 0 |
| `QToggle` | component | `Nova.Controls.NovaToggle` | 14 | 10 | 4 | 0 |
| `QToolbar` | component | `Nova.Controls.NovaToolbar` | 1 | 0 | 1 | 0 |
| `QToolbarTitle` | component | `Nova.Controls.NovaToolbarTitle` | 1 | 0 | 1 | 0 |
| `QTooltip` | component | `Nova.Controls.NovaTooltip` | 4 | 3 | 1 | 0 |
| `QTr` | component | `Nova.Controls.NovaTr` | 26 | 1 | 25 | 0 |
| `QTree` | component | `Nova.Controls.NovaTree` | 15 | 12 | 3 | 0 |
| `QUploader` | component | `—` | 14 | 0 | 0 | 14 |
| `QUploaderAddTrigger` | component | `—` | 14 | 0 | 0 | 14 |
| `QVideo` | component | `Nova.Controls.NovaVideo` | 3 | 2 | 1 | 0 |
| `QVirtualScroll` | component | `Nova.Controls.NovaVirtualScroll` | 8 | 7 | 1 | 0 |
| `Resize` | directive | `—` | 4 | 0 | 0 | 4 |
| `Ripple` | directive | `Nova.Behaviors.NovaRipple` | 5 | 4 | 1 | 0 |
| `Screen` | plugin | `Nova.Services.NovaScreen` | 1 | 1 | 0 | 0 |
| `Scroll` | directive | `—` | 1 | 0 | 0 | 1 |
| `ScrollFire` | directive | `Nova.Behaviors.NovaScrollFire` | 2 | 2 | 0 | 0 |
| `SessionStorage` | plugin | `—` | 4 | 0 | 0 | 4 |
| `TouchHold` | directive | `Nova.Behaviors.NovaTouchHold` | 3 | 3 | 0 | 0 |
| `TouchPan` | directive | `Nova.Behaviors.NovaTouchPan` | 4 | 3 | 1 | 0 |
| `TouchRepeat` | directive | `Nova.Behaviors.NovaTouchRepeat` | 4 | 4 | 0 | 0 |
| `TouchSwipe` | directive | `Nova.Behaviors.NovaTouchSwipe` | 3 | 3 | 0 | 0 |

## GAP 待打磨候选（REVIEW / NO_COUNTERPART，按单元数降序）

> 仅列候选，改不改由 CSA 拍板；本页不虚报任何能力为已完现。

| Quasar | Nova 类型 | REVIEW 单元（需核验） |
|---|---|---|
| `QTd` | `Nova.Controls.NovaTd` | Basic usage、Omitting columns definition、Sticky header/column、Separators、Styling、Virtual scrolling… |
| `QTr` | `Nova.Controls.NovaTr` | Basic usage、Omitting columns definition、Sticky header/column、Separators、Styling、Virtual scrolling… |
| `QTh` | `Nova.Controls.NovaTh` | Basic usage、Omitting columns definition、Sticky header/column、Separators、Styling、Virtual scrolling… |
| `QTab` | `Nova.Controls.NovaTab` | Basic、Outside, inside and visible on mobile arrows、Vertical、Dense、Individual colors、Ripple… |
| `QUploader` | `—` | （无类型） |
| `QUploaderAddTrigger` | `—` | （无类型） |
| `QCarouselSlide` | `Nova.Controls.NovaCarouselSlide` | Basic、Transitions、Vertical、Control type、Navigation position、Custom navigation… |
| `Cookies` | `—` | （无类型） |
| `QRouteTab` | `Nova.Controls.NovaRouteTab` | Basic、Outside, inside and visible on mobile arrows、Vertical、Dense、Individual colors、Custom indicator… |
| `QCarouselControl` | `Nova.Controls.NovaCarouselControl` | Basic、Transitions、Vertical、Control type、Custom navigation、Auto padding… |
| `QColor` | `—` | （无类型） |
| `QFile` | `—` | （无类型） |
| `QFabAction` | `Nova.Controls.NovaFabAction` | Non-Expandable、Expandable、Hover v2.27+、Padding、Animating the actions v2.30+、Slots… |
| `QStepperNavigation` | `Nova.Controls.NovaStepperNavigation` | Horizontal、Vertical、Responsive、Header navigation、Header options、Style… |
| `QTabs` | `Nova.Controls.NovaTabs` | Basic、Ripple、Tab notifications、With dropdown、On QToolbar、Along with QTabsPanel… |
| `Dialog` | `Nova.Services.NovaDialog` | Usage、Native attributes、Using HTML、Triggering the custom component、Writing the custom component、Example: async submission |
| `QCardActions` | `Nova.Controls.NovaCardActions` | Basic、With actions、Media content、Horizontal、Various content、Expandable |
| `QCardSection` | `Nova.Controls.NovaCardSection` | Basic、With actions、Media content、Horizontal、Various content、Expandable |
| `QItemLabel` | `Nova.Controls.NovaItemLabel` | Basic、QItemSection、Active state、QItemLabel、More involved examples、Connecting to Vue Router |
| `QItemSection` | `Nova.Controls.NovaItemSection` | Basic、QItemSection、Active state、QItemLabel、More involved examples、Connecting to Vue Router |
| `QList` | `Nova.Controls.NovaList` | Basic、QItemSection、Active state、QItemLabel、More involved examples、Connecting to Vue Router |
| `QSelect` | `Nova.Controls.NovaSelect` | Overview、Coloring、Slots with QBtn type “submit”、Options type、Custom prop names、Native form submit |
| `Lang` | `—` | （无类型） |
| `Meta` | `—` | （无类型） |
| `QBtn` | `Nova.Controls.NovaBtn` | Standard、Custom content、Design、Connecting to Vue Router、Other options |
| `QItem` | `Nova.Controls.NovaItem` | Basic、QItemSection、QItemLabel、More involved examples、Connecting to Vue Router |
| `Brand` | `—` | （无类型） |
| `DropZone` | `—` | （无类型） |
| `LocalStorage` | `—` | （无类型） |
| `Mutation` | `—` | （无类型） |
| `QDate` | `Nova.Controls.NovaDate` | Basic、Custom ad-hoc locale、Limiting options、Native form submit |
| `QInput` | `Nova.Controls.NovaInput` | Coloring、Standard、Rounded design、Native attributes |
| `QPagination` | `Nova.Controls.NovaPagination` | Design、Custom icons、Custom ellipsis v2.30+、Localized digits v2.31+ |
| `QRange` | `Nova.Controls.NovaRange` | Standard、Other customizations、With QItem、Native form submit |
| `QSlider` | `Nova.Controls.NovaSlider` | Standard、Other customizations、With QItem、Native form submit |
| `QSplitter` | `Nova.Controls.NovaSplitter` | Basic、Embedded、Fun examples、Keyboard navigation |
| `QTabPanels` | `Nova.Controls.NovaTabPanels` | Basic、Accessibility v2.25+、With QTabs、Coloring |
| `QTime` | `Nova.Controls.NovaTime` | Basic、Custom ad-hoc locale、Limiting options、Native form submit |
| `QTimelineEntry` | `Nova.Controls.NovaTimelineEntry` | Basic、Using props only、Dark design、Responsive |
| `QToggle` | `Nova.Controls.NovaToggle` | Basic、Dark design、With QItem、Native form submit |

---

幂等校验：`python scripts/gen_usage_matrix.py --check`。发布归 CSA。
