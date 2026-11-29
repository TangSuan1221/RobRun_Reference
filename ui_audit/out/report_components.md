# Rob Run UI 组件库清单

来源：10 个含 UI 的 Addressables 包，共 **39509** 个 RectTransform 节点、**616** 种组件类型。

尺寸列 = 该组件所在 RectTransform 解算后的绝对尺寸（参考分辨率像素）：`w50/h50` = 中位数，`w5-w95` = 5%~95% 分位区间（去掉极端值后的真实尺寸带）。

| 组件类 | 实例数 | w 中位 | h 中位 | w 常用带 | h 常用带 | 主导锚点 | 典型名称 |
|---|---:|---:|---:|---|---|---|---|
| `CanvasRenderer` | 30444 | 42.0 | 32.0 | 0.0–552.0 | 0.0–187.9 | (0.0, 0.0)→(1.0, 1.0) | KeyboardMouseVendorTreeDialog；Vignette |
| `GraphicsPalette` | 24904 | 28.0 | 25.0 | 0.0–465.2 | 0.0–146.0 | (0.0, 0.0)→(1.0, 1.0) | GameObject；Viewport |
| `Image` | 20618 | 22.0 | 24.0 | 0.0–456.0 | 0.0–187.9 | (0.0, 0.0)→(1.0, 1.0) | Line1；Line2 |
| `TextMeshProUGUI` | 6140 | 108.8 | 30.0 | 0.0–700.0 | 1.0–90.0 | (0.0, 1.0)→(0.0, 1.0) | Text (TMP)；Text (TMP) |
| `StateGameObject` | 6020 | 32.1 | 26.0 | 7.0–482.0 | 8.0–120.0 | (0.0, 1.0)→(0.0, 1.0) | Icon；empty |
| `CanvasGroup` | 4683 | 187.9 | 79.9 | 0.0–1137.0 | 28.0–187.9 | (0.0, 0.0)→(1.0, 1.0) | BtExit；Frame |
| `LocalizeStringEvent` | 3835 | 200.0 | 36.0 | 0.0–856.0 | 12.0–100.0 | (0.0, 0.0)→(1.0, 1.0) | Text (TMP)；Text (TMP) |
| `LayoutElementWrap` | 2982 | 32.6 | 32.0 | 0.0–1137.0 | 2.0–80.0 | (0.0, 0.0)→(1.0, 1.0) | HintBg；FakeBg |
| `LayoutElement` | 2955 | 161.0 | 42.0 | 0.0–1042.4 | 0.0–222.0 | (0.0, 1.0)→(0.0, 1.0) | GameObject；GameObject (1) |
| `StateGroup` | 2884 | 103.6 | 50.0 | 0.0–1137.0 | 0.0–240.0 | (0.0, 1.0)→(0.0, 1.0) | BtExit；IconCntHint |
| `PointerButtonView` | 2620 | 98.0 | 50.0 | 0.0–552.0 | 0.0–132.0 | (0.0, 0.0)→(0.0, 0.0) | BtExit；ButtonClose |
| `StateGraphicColor` | 2147 | 34.4 | 26.0 | 0.0–410.0 | 8.0–80.0 | (0.0, 0.0)→(1.0, 1.0) | Text (TMP)；TitleMain |
| `Button` | 1676 | 159.0 | 50.0 | 0.0–1137.0 | 21.0–200.0 | (0.0, 0.0)→(1.0, 0.0) | BackgroundButton；BtExit |
| `ClickButtonView` | 1667 | 161.0 | 50.0 | 0.0–1137.0 | 20.0–212.0 | (0.0, 1.0)→(0.0, 1.0) | BackgroundButton；BtExit |
| `Animator` | 1633 | 106.6 | 50.0 | 0.0–740.0 | 32.4–100.0 | (0.0, 0.0)→(1.0, 0.0) | BtExit；ButtonConfirm |
| `LayoutGroupElement` | 1392 | 92.6 | 24.4 | 2.0–920.0 | 18.8–270.0 | (0.0, 1.0)→(0.0, 1.0) | HintsContainer；BtExit |
| `CompositeButtonView` | 1300 | 161.0 | 50.0 | 0.0–876.0 | 20.0–92.0 | (0.0, 0.0)→(1.0, 0.0) | BtExit；ButtonClose |
| `StateRectTransform` | 1289 | 48.0 | 40.0 | 8.0–208.0 | 8.0–100.0 | (0.5, 0.5)→(0.5, 0.5) | KeyboardMouseDirtyCashContainer；NotificationText |
| `ImageExtend` | 898 | 116.0 | 111.5 | 40.0–212.0 | 40.0–144.0 | (0.5, 0.5)→(0.5, 0.5) | btMap；Icon |
| `LineAndBackgroundRareView` | 749 | 0.0 | 0.0 | 0.0–182.0 | 0.0–160.0 | (0.0, 0.0)→(1.0, 1.0) | TouchInventoryItemCellRare；TouchInventoryItemCellRare |
| `RotateTweenAnimation` | 728 | 26.0 | 26.0 | 24.0–48.0 | 24.0–48.0 | (0.5, 0.5)→(0.5, 0.5) | Icon；Icon |
| `LoadingView` | 684 | 30.0 | 30.0 | 26.0–80.0 | 26.0–65.0 | (0.5, 0.5)→(0.5, 0.5) | LoadingIcon；LoadingIcon |
| `ContentSizeFitter` | 619 | 58.2 | 36.0 | 0.0–670.0 | 0.0–80.0 | (0.0, 1.0)→(0.0, 1.0) | TouchContextualMenu；TextWithTimer |
| `Animation` | 574 | 373.0 | 50.0 | 0.0–1920.0 | 0.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | ADD_EffectButtonPointer；EffectButtonPointer |
| `DropAreaView` | 546 | 0.0 | 0.0 | 0.0–274.0 | 0.0–164.0 | (0.0, 0.0)→(0.0, 0.0) | CashDropArea；BuyDropArea |
| `SlotBlockedView` | 537 | 0.0 | 0.0 | 0.0–150.0 | 0.0–146.0 | (0.0, 0.0)→(0.0, 0.0) | weapon_0；weapon_1 |
| `DraggableItemView` | 534 | 0.0 | 0.0 | 0.0–150.0 | 0.0–146.0 | (0.0, 0.0)→(0.0, 0.0) | TouchDragItemView；weapon_0 |
| `InventorySlotGlowView` | 524 | 12.0 | 12.0 | 12.0–158.0 | 12.0–146.0 | (0.0, 0.0)→(1.0, 1.0) | Glow；weapon_0 |
| `RealmCellView` | 510 | 1.0 | 1.0 | 1.0–1.0 | 1.0–1.0 | (0.5, 0.5)→(0.5, 0.5) | CellText(Clone)；CellText(Clone) |
| `InventoryItemRareView` | 483 | 0.0 | 0.0 | 0.0–54.0 | 0.0–54.0 | (0.0, 0.0)→(1.0, 1.0) | WeaponQuickSlotItem；WeaponQuickSlotItem (1) |
| `BuilderSlotView` | 420 | 0.0 | 0.0 | 0.0–0.0 | 0.0–0.0 | (0.0, 0.0)→(0.0, 0.0) | ModuleItemCell；ModuleItemCell (1) |
| `HighlightAnimationView` | 410 | 358.0 | 42.0 | 0.0–648.0 | 42.0–80.0 | (0.0, 0.0)→(1.0, 1.0) | ADD_EffectButtonPointer；EffectButtonPointer |
| `InputTextView` | 400 | 18.4 | 20.4 | 8.1–44.4 | 16.4–22.0 | (0.0, 1.0)→(0.0, 1.0) | IconCntHint；Key |
| `ContentSizeFitterWrap` | 364 | 189.4 | 74.0 | 0.0–1920.0 | 0.0–1080.0 | (0.0, 1.0)→(0.0, 1.0) | GameObject；GameObject (1) |
| `HorizontalLayoutGroup` | 352 | 88.0 | 39.6 | 0.0–1844.0 | 0.0–118.0 | (0.0, 1.0)→(0.0, 1.0) | PerformanceInfoView；HintGroup (0) |
| `StateImage` | 340 | 21.5 | 21.5 | 0.0–182.0 | 0.0–182.0 | (0.0, 0.0)→(1.0, 1.0) | IssueImage；Icon |
| `SlicedFilledImage` | 325 | 162.0 | 32.4 | -20.0–598.0 | 5.0–80.0 | (0.0, 0.0)→(1.0, 1.0) | Progress；Progress |
| `NewContentIndicatorView` | 264 | 40.0 | 40.0 | 40.0–60.0 | 40.0–60.0 | (1.0, 1.0)→(1.0, 1.0) | KeyboardMouseNotificationNew；KeyboardMouseNotificationNew |
| `StateTextMeshProColor` | 244 | 70.0 | 30.0 | 0.0–571.5 | 21.1–52.0 | (0.0, 1.0)→(0.0, 1.0) | SubStepText；SubStepText |
| `ButtonView` | 226 | 353.0 | 52.5 | 0.0–660.0 | 40.0–80.0 | (0.0, 0.0)→(0.0, 0.0) | ButtonConfirm；MakeALeaderButton |
| `RectMask2D` | 224 | 230.0 | 79.2 | 0.0–1256.0 | 0.0–773.8 | (0.0, 0.0)→(1.0, 1.0) | Viewport；Text Area |
| `HoldPointerButtonView` | 206 | 340.0 | 42.0 | 81.0–636.3 | 32.4–80.0 | (0.0, 1.0)→(0.0, 1.0) | BtExit；ButtonConfirm |
| `AlphaCanvasGroupTweenAnimation` | 205 | 262.0 | 60.8 | 0.0–862.0 | 0.0–207.3 | (0.0, 0.0)→(1.0, 1.0) | DynamicInfoCanvas；FinesProgress |
| `InventoryIconView` | 194 | 93.0 | 90.0 | 44.0–272.0 | 44.0–150.0 | (0.0, 0.0)→(1.0, 1.0) | InventoryIcon；InventoryIcon |
| `SettingsElementView` | 170 | 1137.0 | 50.0 | 0.0–1360.0 | 0.0–80.0 | (0.0, 1.0)→(0.0, 1.0) | AutoAimToggle；AimPointKickToggle |
| `ControlActionBinderButton` | 168 | 161.0 | 50.0 | 161.0–161.0 | 50.0–50.0 | (0.5, 0.5)→(0.5, 0.5) | KeyboardMouseButtonSecondary；KeyboardMouseButtonPrime |
| `VerticalLayoutGroup` | 164 | 342.6 | 0.5 | 0.0–1920.0 | 0.0–817.0 | (0.0, 0.0)→(0.0, 0.0) | TouchContextualMenu；MiniMapZone |
| `StateLayoutElement` | 147 | 150.0 | 32.8 | 0.0–284.0 | 0.0–182.0 | (0.0, 1.0)→(0.0, 1.0) | TouchCargoCell (3)；TouchCargoCell (4) |
| `ChosenCompositeButtonView` | 136 | 92.0 | 53.0 | 8.0–317.0 | 39.6–92.0 | (0.0, 1.0)→(0.0, 1.0) | BtStorage；BtLaundering |
| `ToggleStateView` | 125 | 876.0 | 50.0 | 0.0–1360.0 | 0.0–74.0 | (0.0, 0.0)→(1.0, 1.0) | SubStepView；SubStepView |
| `UIBlurReceiver` | 123 | 600.0 | 804.0 | 272.0–1920.0 | 200.0–1081.0 | (0.0, 0.0)→(1.0, 1.0) | ModalDialog；ContentContainer |
| `TweenGroup` | 119 | 406.0 | 60.0 | 0.0–1000.0 | 25.0–207.3 | (0.0, 0.0)→(0.0, 0.0) | FinesProgress；InfoBlock |
| `OnScreenButton` | 118 | 300.0 | 46.5 | 0.0–580.0 | 32.4–172.0 | (1.0, 0.0)→(1.0, 0.0) | Bg；KeyboardMouseButtonPrimary_Green |
| `AlphaTextTweenAnimation` | 116 | 5.0 | 14.0 | 5.0–40.0 | 5.0–14.0 | (0.5, 0.0)→(0.5, 0.0) | MaxMoney；text |
| `StateBehaviour` | 111 | 100.0 | 54.0 | 0.0–714.0 | 16.0–188.0 | (0.0, 0.0)→(1.0, 1.0) | Frame_select；Frame_select |
| `UiGraphSeparatorView` | 110 | 1.0 | 0.0 | 0.0–1.0 | 0.0–1.0 | (0.0, 0.0)→(0.0, 0.0) | HorizontalSegment；HorizontalSegment (1) |
| `InventoryItemCumulativeView` | 105 | 92.0 | 92.0 | 0.0–182.0 | -54.0–128.0 | (0.0, 0.0)→(1.0, 1.0) | KeyboardMouseInventoryItemCumulative；Cumulative |
| `ScrollRect` | 102 | 550.0 | 608.0 | 282.0–1531.8 | 114.7–773.8 | (0.0, 0.0)→(1.0, 1.0) | Scroll View；CargoCells |
| `DateView` | 100 | 101.9 | 42.0 | 0.0–249.6 | 28.0–64.0 | (1.0, 0.5)→(1.0, 0.5) | Timer；Timer |
| `StateLocalizeString` | 100 | 222.8 | 32.4 | 0.0–640.0 | 14.0–85.8 | (0.0, 0.0)→(1.0, 1.0) | Text (TMP)；Text (TMP)_DELET |
| `CargoInventorySlotView` | 99 | 0.0 | 0.0 | 0.0–182.0 | 0.0–182.0 | (0.0, 0.0)→(0.0, 0.0) | TouchCargoCell (3)；TouchCargoCell (4) |
| `ColorTweenAnimation` | 87 | 50.0 | 46.0 | 32.0–633.6 | 32.0–133.1 | (0.0, 0.0)→(1.0, 1.0) | BgFiveStars；Bg |
| `Mask` | 87 | 416.4 | 200.0 | 0.0–1940.0 | 0.0–830.0 | (0.0, 0.0)→(1.0, 1.0) | Progress；Bg |
| `Scrollbar` | 85 | 8.0 | 604.0 | 6.0–28.0 | 20.0–772.0 | (1.0, 0.0)→(1.0, 1.0) | Scrollbar；Scrollbar Vertical |
| `ControlActionBinderView` | 84 | 1137.0 | 50.0 | 1137.0–1138.8 | 50.0–50.0 | (0.0, 1.0)→(0.0, 1.0) | KeyboardMouseControlInteractionUse；KeyboardMouseControlOtherEmotion (5) |
| `SkinCenterContainerView` | 81 | 92.0 | 62.0 | 30.0–1920.0 | 0.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | SideTabs；SideTabs |
| `TraderCategoryHeaderView` | 80 | 454.0 | 40.5 | 0.0–552.0 | 35.0–45.0 | (0.0, 1.0)→(1.0, 1.0) | Header Base；Header |
| `MapCollectionItemView` | 80 | 60.8 | 66.0 | 44.0–77.5 | 0.0–102.0 | (0.0, 1.0)→(0.0, 1.0) | TouchMapCollectionItem；TouchMapCollectionItem (1) |
| `StateTransformLocalScale` | 79 | 79.2 | 48.0 | 0.0–317.0 | 32.3–92.0 | (0.0, 0.0)→(1.0, 1.0) | Text (TMP)；Root |
| `StateGameObjectMultiple` | 77 | 186.5 | 64.0 | 0.0–1920.0 | 8.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | MiniMapZone；UseUiView |
| `StateCanvasGroup` | 75 | 44.0 | 44.0 | 0.0–416.0 | 0.0–92.0 | (0.5, 1.0)→(0.5, 1.0) | Container；Container |
| `HorizontalLayoutGroupWrap` | 75 | 490.0 | 54.0 | 0.0–1050.0 | 0.0–102.0 | (0.0, 1.0)→(1.0, 1.0) | NameContainer；NameContainer |
| `TwoBarsView` | 72 | 58.0 | 4.0 | 0.0–278.0 | 0.0–14.0 | (0.0, 1.0)→(0.0, 1.0) | Sector；Sector (1) |
| `GridLayoutGroup` | 71 | 454.0 | 0.0 | 0.0–650.0 | 0.0–772.0 | (0.0, 1.0)→(1.0, 1.0) | Content；KeyboardMouseModuleLine |
| `PointerMoveView` | 70 | 147.5 | 132.0 | 64.0–338.0 | 64.0–300.0 | (0.5, 0.5)→(0.5, 0.5) | weapon_0；weapon_1 |
| `PositionTweenAnimation` | 69 | 361.4 | 78.2 | 0.0–642.3 | 0.0–121.5 | (0.0, 1.0)→(0.0, 1.0) | ContentGroup；ContentGroup |
| `GameObjectMultiple` | 67 | 290.0 | 80.0 | 0.0–1920.0 | 8.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | MarkersParent；MiniMapZone |
| `SlotLockedView` | 67 | 110.0 | 110.0 | 68.0–338.0 | 68.0–164.0 | (0.0, 0.0)→(1.0, 1.0) | TouchInventoryItemLocked；TouchInventoryItemLocked |
| `ClickableButtonWithLoadingView` | 58 | 364.0 | 42.0 | 240.0–660.0 | 42.0–80.0 | (0.0, 1.0)→(0.0, 1.0) | ADD_ButtonWithTimer；KeyboardMouseButtonSecondary |
| `InventoryItemView` | 54 | 130.0 | 124.0 | 64.0–338.0 | 64.0–164.0 | (1.0, 0.0)→(1.0, 0.0) | weapon_0；weapon_1 |
| `EquipSlotView` | 54 | 130.0 | 124.0 | 64.0–338.0 | 64.0–164.0 | (0.0, 0.0)→(1.0, 1.0) | InventorySlot；InventorySlot |
| `StateTypedImage` | 52 | 20.5 | 20.5 | 12.0–26.0 | 12.0–26.0 | (0.0, 0.5)→(0.0, 0.5) | IconLocked；IconLocked |
| `CompassMarkerView` | 51 | 62.0 | 50.0 | 26.0–62.0 | 18.8–50.0 | (0.0, 0.5)→(0.0, 0.5) | N；15 |
| `VerticalLayoutGroupWrap` | 50 | 410.0 | 69.5 | -44.0–1137.0 | -81.0–1680.0 | (0.0, 0.0)→(0.0, 0.0) | PlayersPanel；TopLeftNotificationsPanel |
| `RebuildLayoutOnTextChange` | 46 | 53.6 | 21.1 | -0.0–149.6 | 18.0–40.0 | (0.0, 1.0)→(0.0, 1.0) | CleanCashCount；CleanCashCount |
| `InventoryProgressView` | 44 | 74.0 | 74.0 | 74.0–90.0 | 74.0–90.0 | (0.0, 1.0)→(0.0, 1.0) | ItemProgressHighlight；Progress |
| `StepperView` | 43 | 352.0 | 50.0 | 352.0–502.0 | 50.0–52.0 | (1.0, 0.5)→(1.0, 0.5) | Stepper；Stepper |
| `MinSecTimerView` | 42 | 70.6 | 64.0 | 50.5–88.0 | 50.0–86.0 | (1.0, 0.0)→(1.0, 1.0) | KeyboardMouseInventoryCoolDown；KeyboardMouseInventoryCoolDown |
| `StateImageBase` | 42 | 44.0 | 44.0 | 44.0–44.0 | 44.0–44.0 | (0.5, 1.0)→(0.5, 1.0) | Icon；Bg |
| `InventoryItemDelayLockView` | 40 | 131.0 | 111.0 | 74.0–338.0 | 74.0–164.0 | (0.0, 0.0)→(1.0, 1.0) | InventoryItemTemporaryLock；InventoryItemTemporaryLock |
| `InventorySelectedView` | 37 | 86.0 | 86.0 | 74.0–130.0 | 74.0–130.0 | (0.0, 0.0)→(1.0, 1.0) | Back；Back |
| `RealmInfoBonusView` | 36 | 502.5 | 25.8 | 357.0–660.0 | 18.8–32.8 | (0.0, 1.0)→(0.0, 1.0) | TraderBonus；TaxCollectionBonus |
| `CarUpgradeDialogSlotView` | 36 | 0.0 | 0.0 | 0.0–0.0 | 0.0–0.0 | (0.0, 0.0)→(0.0, 0.0) | KeyboardMouseItemCell；KeyboardMouseItemCell (1) |
| `Slider` | 35 | 417.5 | 50.0 | 220.0–800.0 | 10.0–91.2 | (1.0, 0.5)→(1.0, 0.5) | TouchSlider_Small；KeyboardMouseSlider_Small |
| `ItemStatView` | 30 | 352.0 | 21.1 | 284.0–600.0 | 18.0–34.0 | (0.0, 1.0)→(0.0, 1.0) | CharacteristicContainer；CharacteristicContainer (1) |
| `ClanEmblemView` | 30 | 64.0 | 69.2 | 38.0–192.0 | 38.0–192.0 | (0.5, 0.5)→(0.5, 0.5) | SymbolClan；SymbolClan |
| `InputFieldView` | 29 | 574.0 | 50.0 | 152.0–800.0 | 40.0–140.0 | (0.0, 0.0)→(1.0, 1.0) | InputField；TouchInputFieldGreen |
| `Canvas` | 28 | 210.0 | 104.0 | 0.0–1920.0 | 0.0–1620.0 | (0.0, 0.0)→(0.0, 0.0) | BuffCanvas；DynamicInfoCanvas |
| `SectorElementView` | 28 | 280.0 | 240.0 | 216.0–410.0 | 200.0–300.0 | (0.5, 0.5)→(0.5, 0.5) | Emotion1；Emotion2 |
| `ButtonAnimatorView` | 28 | 280.0 | 240.0 | 216.0–410.0 | 200.0–300.0 | (0.5, 0.5)→(0.5, 0.5) | Emotion1；Emotion2 |
| `SliderView` | 27 | 360.6 | 50.0 | 300.0–620.0 | 10.0–52.0 | (1.0, 0.5)→(1.0, 0.5) | ZoomSlider；TouchSliderBig |
| `CharacteristicBarView` | 24 | 388.0 | 12.0 | 0.0–636.0 | 0.0–58.0 | (0.0, 0.0)→(1.0, 0.0) | Bar；Bar |
| `GridWithStickyHeaderView` | 24 | 10.0 | 0.0 | 10.0–495.0 | 0.0–48.0 | (0.0, 1.0)→(1.0, 1.0) | Grid_0；Grid_1 |
| `InputFieldWithErrorView` | 23 | 600.0 | 60.0 | 400.0–800.0 | 40.0–156.0 | (0.0, 1.0)→(0.0, 1.0) | SearchField；SearchField |
| `InventoryDialogHeaderView` | 22 | 545.5 | 70.0 | 420.0–784.0 | 54.0–86.0 | (0.0, 1.0)→(1.0, 1.0) | TouchInventoryDialogHeader；TouchInventoryDialogHeader |
| `DragShadowView` | 22 | 84.0 | 84.0 | 74.0–400.0 | 74.0–112.0 | (0.0, 1.0)→(0.0, 1.0) | DragShadow；DragShadow |
| `UseHintView` | 20 | 0.0 | 0.0 | 0.0–0.0 | 0.0–0.0 | (0.0, 0.0)→(0.0, 0.0) | HintGroup (0)；HintGroup (1) |
| `ScrolledCellsUiView` | 20 | 456.0 | 542.0 | 454.0–552.0 | 280.6–716.0 | (0.0, 1.0)→(0.0, 1.0) | InventoryScrolled；InventoryScrolled |
| `SizeFitter` | 20 | 0.0 | 18.0 | 0.0–0.0 | 18.0–40.0 | (0.0, 1.0)→(0.0, 1.0) | Bg_HintNEW；Bg_HintNEW |
| `PrisonAssetLabelView` | 20 | 431.0 | 38.0 | 0.0–862.0 | 25.0–40.0 | (0.0, 0.0)→(0.0, 0.0) | ThingMoney；VehicleMoney |
| `BarView` | 19 | 218.0 | 14.0 | 50.0–278.0 | 8.0–25.5 | (0.0, 0.0)→(1.0, 1.0) | ProgressBar；ProgressBar |
| `InputActionButtonView` | 19 | 135.7 | 32.4 | 106.1–270.3 | 32.4–42.0 | (1.0, 0.5)→(1.0, 0.5) | BtHintGroup；BtHintGroup |
| `TMP_InputField` | 18 | 362.0 | 55.0 | 0.0–620.0 | 40.0–140.0 | (0.0, 0.0)→(1.0, 1.0) | InputField；TouchInputFieldGreen |
| `InventoryItemCountView` | 18 | 82.0 | 82.0 | 54.0–1920.0 | 54.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | QuickSlotItem；QuickSlotItem 1 |
| `SegmentedHealthBarView` | 18 | 338.0 | 10.0 | 238.0–1920.0 | 4.0–1080.0 | (0.0, 0.0)→(1.0, 0.0) | ArmorBar；Parametrs |
| `AspectRatioFitter` | 18 | 0.0 | 0.0 | 0.0–212.0 | 0.0–84.0 | (0.0, 0.0)→(0.0, 0.0) | Icon；Icon |
| `HorizontalWheelScrollRect` | 18 | 610.0 | 128.0 | 282.0–1920.0 | 78.0–766.6 | (0.0, 0.0)→(1.0, 1.0) | ScrollGroupObjects；ScrollGroupObjects |
| `ConditionDescriptionView` | 18 | 715.0 | 25.8 | 562.0–856.0 | 16.0–32.8 | (0.0, 1.0)→(0.0, 1.0) | condition；condition (1) |
| `MoneyView` | 17 | 156.5 | 37.1 | 88.3–182.7 | 30.5–57.5 | (1.0, 1.0)→(1.0, 1.0) | KeyboardMouseDirtyCashContainer；TouchCleanCashContainer |
| `InventoryCellsItemView` | 16 | 93.0 | 93.0 | 68.0–140.0 | 68.0–140.0 | (0.5, 1.0)→(0.5, 1.0) | Item；Item |
| `PointerHoverButtonView` | 16 | 620.0 | 89.0 | 0.0–1920.0 | 30.0–1080.0 | (0.5, 0.5)→(0.5, 0.5) | BtExit；Background |
| `EmotionButtonView` | 16 | 251.0 | 250.0 | 216.0–286.0 | 200.0–300.0 | (0.5, 0.5)→(0.5, 0.5) | Emotion1；Emotion2 |
| `PercentBuffView` | 16 | 60.0 | 67.0 | 50.0–70.0 | 54.0–80.0 | (0.0, 0.0)→(0.0, 0.0) | KeyboardBuff；KeyboardBuff |
| `StateSpriteImage` | 15 | 26.0 | 26.0 | 0.0–134.0 | 0.0–129.6 | (0.0, 0.0)→(1.0, 1.0) | Icon；Image |
| `InventoryItemDurabilityView` | 14 | 16.0 | 16.0 | 16.0–1920.0 | 16.0–1080.0 | (0.0, 1.0)→(0.0, 1.0) | WeaponQuickSlotItem；WeaponQuickSlotItem (1) |
| `ScaleTweenAnimation` | 14 | 77.8 | 83.5 | 25.0–633.6 | 25.0–133.1 | (0.5, 0.5)→(0.5, 0.5) | Text；Text (TMP) |
| `GraphicRaycaster` | 14 | 959.2 | 978.0 | 0.0–1920.0 | 0.0–1620.0 | (0.0, 1.0)→(0.0, 1.0) | DynamicInfoCanvas；TouchStatisticsCanvas |
| `ConditionItemView` | 14 | 93.0 | 93.0 | 68.0–118.0 | 68.0–118.0 | (0.0, 1.0)→(0.0, 1.0) | Item；Item (1) |
| `InventoryItemCellShineFxView` | 14 | 280.0 | 215.0 | 100.0–482.0 | 100.0–410.0 | (0.5, 0.5)→(0.5, 0.5) | Shine；Shine |
| `WrapLayoutGroup` | 14 | 0.0 | 0.0 | 0.0–0.0 | 0.0–0.0 | (0.0, 0.0)→(0.0, 0.0) | FreeRewards；Cells |
| `RealmScheduleDayRowView` | 14 | 244.0 | 42.0 | 244.0–244.0 | 42.0–42.0 | (0.0, 1.0)→(0.0, 1.0) | KeyboardMouseServerSchedule_WeekDayPanel；KeyboardMouseServerSchedule_WeekDayPanel (1) |
| `LocalizedDateView` | 13 | 37.4 | 41.0 | 31.3–450.0 | 30.0–64.0 | (1.0, 0.5)→(1.0, 0.5) | WaitTimer；WaitTimer |
| `QuickSlotItemView` | 12 | 82.0 | 68.0 | 54.0–212.0 | 54.0–82.0 | (0.0, 1.0)→(0.0, 1.0) | WeaponQuickSlotItem；WeaponQuickSlotItem (1) |
| `TooltipPriceStatView` | 12 | 137.9 | 44.6 | 0.0–458.0 | 24.9–72.0 | (1.0, 0.5)→(1.0, 0.5) | PriceText；FreeText |
| `VehicleBenchItemView` | 12 | 166.0 | 166.0 | 150.0–182.0 | 150.0–182.0 | (0.0, 1.0)→(0.0, 1.0) | TouchKeyObject；TouchKeyObject (1) |
| `ContextMenuButtonView` | 12 | 342.0 | 240.0 | 274.0–410.0 | 200.0–280.0 | (0.5, 0.5)→(0.5, 0.5) | AddToGroup；AddFriend |
| `StickerFxView` | 12 | 294.0 | 235.5 | 100.0–482.0 | 100.0–410.0 | (0.5, 0.5)→(0.5, 0.5) | AchievementSticker_Faberge；AchievementSticker_Car |
| `UISoundEventView` | 12 | 294.0 | 235.5 | 100.0–482.0 | 100.0–410.0 | (0.5, 0.5)→(0.5, 0.5) | AchievementSticker_Faberge；AchievementSticker_Car |
| `AchievementStickerView` | 12 | 294.0 | 235.5 | 100.0–482.0 | 100.0–410.0 | (0.5, 0.5)→(0.5, 0.5) | AchievementSticker_Faberge；AchievementSticker_Car |
| `StickerGlowFxView` | 12 | 342.0 | 283.5 | 148.0–530.0 | 148.0–458.0 | (0.5, 0.5)→(0.5, 0.5) | Glow；Glow |
| `StickerSilhouetteFxView` | 12 | 294.0 | 235.5 | 100.0–482.0 | 100.0–410.0 | (0.0, 0.0)→(1.0, 1.0) | Silhouette；Silhouette |
| `StickerShineFxAnimation` | 12 | 294.0 | 235.5 | 100.0–482.0 | 100.0–410.0 | (0.5, 0.5)→(0.5, 0.5) | Shine；Shine |
| `TMPInputFieldTpso` | 12 | 600.0 | 50.0 | 400.0–704.0 | 40.0–130.0 | (0.0, 0.0)→(1.0, 1.0) | InputField；InputField |
| `SkinCenterItemView` | 12 | 145.0 | 188.0 | 122.0–168.0 | 164.0–238.0 | (0.0, 0.0)→(0.0, 0.0) | TouchSkinCenterItem；KeyboardSkinCenterItem |
| `RealmMapCanvas` | 12 | 0.0 | 0.0 | 0.0–1920.0 | 0.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | ZoomInCanvas；ZoomInCanvas |
| `RawImage` | 11 | 45.0 | 45.0 | 41.0–1940.0 | 41.0–1100.0 | (0.0, 0.0)→(1.0, 1.0) | Bg；UIScreenShootGrayscale_BG |
| `KeyboardMouseInventoryDialogFooterView` | 11 | 490.0 | 54.0 | 340.0–1920.0 | 54.0–54.0 | (0.0, 0.0)→(1.0, 0.0) | KeyboardMouseInventoryDialogFooter；KeyboardMouseInventoryFooter |
| `AlphaImageTweenAnimation` | 10 | 55.5 | 55.0 | 21.0–332.3 | 21.0–226.3 | (0.5, 0.5)→(0.5, 0.5) | FrameNewStar；Glow |
| `CooldownInventoryItemView` | 10 | 82.0 | 82.0 | 54.0–1920.0 | 54.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | KeyboardMouseInventoryCoolDown；KeyboardMouseInventoryCoolDown |
| `GridLayoutGroupWrap` | 10 | 437.0 | 46.0 | 0.0–636.0 | 0.0–1286.0 | (0.0, 1.0)→(0.0, 1.0) | CharacteristicContentHorizontal；CharacteristicContent |
| `BuilderGroupView` | 10 | 507.0 | 0.0 | 454.0–560.0 | 0.0–0.0 | (0.0, 0.0)→(0.0, 0.0) | KeyboardMouseModuleLine；KeyboardMouseModuleLine (1) |
| `SkinCenterSingleTabView` | 10 | 92.0 | 92.0 | 92.0–92.0 | 92.0–92.0 | (0.0, 1.0)→(0.0, 1.0) | ColorSwitchTab；PrimaryColorTab |
| `ContentSizeFitterWithBind` | 9 | 0.0 | 32.0 | 0.0–320.0 | 27.5–50.0 | (0.0, 1.0)→(0.0, 1.0) | TextName；TextName |
| `ContextMenuView` | 8 | 340.0 | 195.0 | 260.0–480.0 | 0.0–910.0 | (1.0, 1.0)→(1.0, 1.0) | TouchContextualMenu；ContextualMenu |
| `ItemQuickSlotPocketView` | 8 | 68.0 | 68.0 | 54.0–82.0 | 54.0–82.0 | (0.0, 1.0)→(0.0, 1.0) | QuickSlotItem；QuickSlotItem 1 |
| `MarkerView` | 8 | 0.0 | 0.0 | 0.0–67.3 | 0.0–70.8 | (0.5, 0.5)→(0.5, 0.5) | CopScreamMarkerView；KeyboardMouseSoundMarker |
| `ClanShowdownNotificationView` | 8 | 1920.0 | 0.0 | 1920.0–1920.0 | 0.0–0.0 | (0.0, 1.0)→(1.0, 1.0) | StartGvGNotificationView；SignalingtNotification |
| `TaxPointGlobalNotificationView` | 8 | 520.0 | 80.0 | 460.0–1920.0 | 64.0–80.0 | (0.5, 1.0)→(0.5, 1.0) | CollectTaxesNotification；CollectProtectionFeeNotification |
| `RectChangeListener` | 8 | 369.0 | 638.5 | 272.0–716.0 | 214.6–1839.4 | (1.0, 0.5)→(1.0, 0.5) | DescriptionContainer；DescriptionContainer |
| `VendorTreeRequirementItemView` | 8 | 89.0 | 115.0 | 68.0–110.0 | 88.0–142.0 | (0.0, 1.0)→(0.0, 1.0) | Item (1)；Item (2) |
| `ClanInfoProtectorView` | 8 | 310.0 | 64.0 | 0.0–412.0 | 0.0–86.0 | (1.0, 0.5)→(1.0, 0.5) | ClanOwnerPanel；ClanPanel |
| `HealthBarView` | 8 | 284.0 | 12.0 | 238.0–372.0 | 8.0–20.0 | (0.0, 0.0)→(1.0, 0.0) | HpBar；HpBar |
| `MapCollectionContentView` | 8 | 462.0 | 92.9 | 282.0–642.0 | 80.3–200.0 | (0.0, 1.0)→(0.0, 1.0) | MapCollectionsTouch；MapCollectionsTouch (1) |
| `InputFieldWithLimitCounterView` | 8 | 600.0 | 122.0 | 328.4–1055.8 | 60.0–192.8 | (0.0, 1.0)→(0.0, 1.0) | EditInputField；EditInputField |
| `PersonalNotificationView` | 8 | 1920.0 | 1080.0 | 0.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | KeyboardPersonalCodexNotification；PersonalNotification |
| `CameraClickInputView` | 8 | 1346.0 | 1080.0 | 1346.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | SceneClickZone；SceneClickZone |
| `CameraDragInputView` | 8 | 1346.0 | 1080.0 | 1346.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | SceneClickZone；SceneClickZone |
| `InputFieldCultureCurrencyView` | 7 | 354.0 | 60.0 | 100.0–800.0 | 26.0–91.0 | (0.5, 0.5)→(0.5, 0.5) | TouchInputFieldGreen；TouchInputFieldGreen |
| `CargoInventoryTabView` | 7 | 456.0 | 552.0 | 454.0–551.4 | 456.0–686.0 | (0.0, 1.0)→(0.0, 1.0) | CargoCells；CargoCells |
| `SliceScrollView` | 7 | 650.0 | 674.0 | 416.0–1842.0 | 283.0–773.8 | (0.0, 0.0)→(0.0, 1.0) | Scroll；SliceScroll |
| `FriendAvatarView` | 7 | 48.0 | 48.0 | 44.0–48.0 | 44.0–48.0 | (0.5, 0.5)→(0.5, 0.5) | KeyboardMouseServerFriendPortraitItem；KeyboardMouseServerFriendPortraitItem |
| `PartyArrestedTimerView` | 7 | 31.7 | 25.0 | 26.0–48.8 | 16.0–41.0 | (1.0, 0.5)→(1.0, 0.5) | TimerArrest；TimerArrest |
| `CameraHoverInputView` | 7 | 1346.0 | 1080.0 | 1346.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | SceneClickZone；SceneClickZone |
| `SkinCenterGenderToggleSwitchView` | 7 | 128.0 | 50.0 | 128.0–128.0 | 50.0–50.0 | (1.0, 1.0)→(1.0, 1.0) | GenderButton；GenderButton |
| `StateAnimation` | 7 | 67.8 | 50.0 | 67.8–67.8 | 50.0–50.0 | (0.0, 0.5)→(0.0, 0.5) | Switch；Switch |
| `MapView` | 6 | 980.0 | 533.0 | 0.0–1920.0 | 0.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | KeyboardMouseVendorTreeDialog；TouchVendorTreeDialog |
| `ScrollRectClamp` | 6 | 980.0 | 523.0 | 0.0–1920.0 | 0.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | Scroll；Scroll |
| `PartyPlayerLineView` | 6 | 208.0 | 67.0 | 0.0–416.0 | 54.0–80.0 | (0.0, 0.0)→(0.0, 0.0) | KeyPartyPlayerLine_0；KeyPartyPlayerLine_1 |
| `QuestTutorialView` | 6 | 345.5 | 115.5 | 278.0–642.3 | 34.8–131.8 | (0.0, 1.0)→(0.0, 1.0) | KeyboardMouseQuestTutorial；TouchQuestTutorial |
| `SubStepView` | 6 | 312.0 | 35.2 | 258.0–602.3 | 32.8–37.5 | (0.0, 1.0)→(0.0, 1.0) | SubStepView；SubStepView |
| `TermImprisonmentView` | 6 | 83.6 | 49.8 | 49.0–361.3 | 37.1–60.0 | (0.5, 1.0)→(0.5, 1.0) | Term_Imprisonment_Notification；Term_Imprisonment |
| `BlackScreenView` | 6 | 1920.0 | 1080.0 | 0.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | BlackScreen；BlackScreen |
| `TotalSecondDateView` | 6 | 28.0 | 41.0 | 0.0–28.0 | 41.0–41.0 | (1.0, 0.5)→(1.0, 0.5) | WaitTimer；WaitTimer |
| `TouchInventoryDialogFooterView` | 6 | 602.0 | 77.0 | 600.0–612.0 | 77.0–77.0 | (0.0, 0.0)→(1.0, 0.0) | TouchInventoryDialogFooter；TouchInventoryDialogFooter |
| `ProtectionScheduleTooltipView` | 6 | 300.0 | 100.0 | 300.0–300.0 | 100.0–124.2 | (0.5, 0.5)→(0.5, 0.5) | TouchDefenderScheduleTooltip；KeyboardMouseDefendScheduleTooltip |
| `BarterItemView` | 6 | 89.0 | 115.0 | 68.0–110.0 | 88.0–142.0 | (0.0, 1.0)→(0.0, 1.0) | Item；Item (1) |
| `PrisonAccusationLabelView` | 6 | 431.0 | 32.5 | 0.0–862.0 | 25.0–40.0 | (0.0, 0.0)→(0.0, 0.0) | EscapeAccusation；MurdersAccusation |
| `PartyMemberPanelView` | 6 | 125.0 | 60.0 | 0.0–250.0 | 46.0–74.0 | (0.0, 0.0)→(0.0, 0.0) | KeyboardPartyParametersPanel_ADD；KeyboardPartyParametersPanel_ADD (1) |
| `ModalDescriptionView` | 6 | 620.0 | 15.0 | 216.5–800.0 | 0.0–40.2 | (0.0, 0.0)→(0.0, 0.0) | KeyboardMouseDescription；TouchModalCatchyHint |
| `PriceButtonView` | 6 | 438.0 | 61.0 | 300.0–580.0 | 42.0–80.0 | (0.5, 0.0)→(0.5, 0.0) | TouchButtonPrice；TouchButtonPrice |
| `BattlePassSeasonHeaderView` | 6 | 370.0 | 81.0 | 370.0–480.0 | 81.0–256.0 | (0.0, 1.0)→(0.0, 1.0) | Header；Header |
| `MailDialogCurrencyView` | 6 | 0.0 | 0.0 | 0.0–0.0 | 0.0–0.0 | (0.0, 0.0)→(0.0, 0.0) | TouchMailCurrency；TouchMailCurrency_B-Coins |
| `CanvasScaler` | 6 | 0.0 | 0.0 | 0.0–1920.0 | 0.0–1200.0 | (0.0, 0.0)→(0.0, 0.0) | LogoScreen；Canvas |
| `DropdownView` | 6 | 340.0 | 57.5 | 275.5–402.1 | 50.0–80.0 | (0.0, 1.0)→(0.0, 1.0) | KeyboardMouseDropdown；Dropdown |
| `TMP_UpdatableDropdown` | 6 | 340.0 | 57.5 | 275.5–402.1 | 50.0–80.0 | (0.0, 0.0)→(1.0, 1.0) | Content；Content |
| `Toggle` | 6 | 340.0 | 53.0 | 275.5–402.1 | 42.0–74.0 | (0.0, 0.0)→(1.0, 1.0) | Item；Item |
| `RealmInfoDescriptionView` | 6 | 362.5 | 71.3 | 0.0–660.0 | 0.0–106.4 | (0.0, 1.0)→(0.0, 1.0) | Description；Description (1) |
| `RealmMemberMarkerView` | 6 | 45.0 | 45.0 | 40.0–50.0 | 0.0–50.0 | (0.0, 0.0)→(0.0, 0.0) | Marker；Marker (1) |
| `StateButton` | 5 | 551.9 | 68.0 | 300.0–552.0 | 42.0–68.0 | (0.5, 0.0)→(0.5, 0.0) | RectButton；RectButton |
| `ResourcePopupView` | 5 | 0.0 | 0.0 | 0.0–60.0 | 0.0–28.8 | (1.0, 1.0)→(1.0, 1.0) | KeyboardMouseMoneyLaunderingCurrencyPopup；TouchMoneyLaunderingCurrencyPopup |
| `VignetteView` | 4 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | DamageVignette；TopDamageVignette |
| `CompassArrowView` | 4 | 18.0 | 18.0 | 18.0–18.0 | 18.0–18.0 | (0.0, 0.5)→(0.0, 0.5) | LeftArrow；RightArrow |
| `InventoryItemAmmoMaxView` | 4 | 175.0 | 68.0 | 138.0–212.0 | 54.0–82.0 | (0.0, 1.0)→(0.0, 1.0) | WeaponQuickSlotItem；WeaponQuickSlotItem (1) |
| `ItemQuickSlotWeaponView` | 4 | 175.0 | 68.0 | 138.0–212.0 | 54.0–82.0 | (0.0, 1.0)→(0.0, 1.0) | WeaponQuickSlotItem；WeaponQuickSlotItem (1) |
| `KeyboardMouseCarSirenButtonView` | 4 | 42.0 | 64.0 | 42.0–42.0 | 64.0–64.0 | (0.0, 0.0)→(0.0, 0.0) | ButtonMail；ButtonEmotion |
| `ClanShowdownIconUiView` | 4 | 165.7 | 44.0 | 150.7–180.0 | 32.0–56.0 | (0.0, 0.0)→(0.0, 0.0) | ClanShowdownIcon；ClanShowdownButton |
| `IconNotificationView` | 4 | 259.3 | 53.0 | 199.4–319.2 | 38.0–68.0 | (0.0, 1.0)→(0.0, 1.0) | TaxesNotification；TouchTaxesNotification |
| `ChatHudView` | 4 | 549.9 | 334.1 | 500.0–604.0 | 283.0–399.7 | (0.0, 0.0)→(0.0, 0.0) | ChatGroup；ChatGroup |
| `MiniChatView` | 4 | 429.4 | 150.0 | 360.0–577.5 | 68.3–182.4 | (0.0, 0.0)→(0.0, 0.0) | ChatPreview；ChatPreview |
| `LocationNameView` | 4 | 800.0 | 80.0 | 800.0–800.0 | 80.0–80.0 | (0.5, 0.0)→(0.5, 0.0) | LocationNameContainer；LocationNameIntroContainer |
| `NoWheelScrollRect` | 4 | 475.0 | 545.0 | 378.0–700.0 | 476.0–729.7 | (0.0, 0.0)→(1.0, 1.0) | Scroll View；Scroll View |
| `GlobalNotificationView` | 4 | 0.0 | 0.0 | 0.0–1920.0 | 0.0–64.0 | (0.5, 1.0)→(0.5, 1.0) | GlobalNotificationView；GlobalNotificationView |
| `CountdownNotificationView` | 4 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | CountdownNotificationView；NotificationNumberConfiscation |
| `AppointmentNotificationView` | 4 | 0.0 | 0.0 | 0.0–0.0 | 0.0–64.0 | (0.5, 1.0)→(0.5, 1.0) | GlobalNotificationGvG；GlobalNotificationGvG |
| `PlotAlarmNotificationView` | 4 | 1920.0 | 0.0 | 1920.0–1920.0 | 0.0–0.0 | (0.0, 1.0)→(1.0, 1.0) | SignalingtNotification；SignalingtNotification |
| `EvictedAlarmNotificationView` | 4 | 1920.0 | 0.0 | 1920.0–1920.0 | 0.0–0.0 | (0.0, 1.0)→(1.0, 1.0) | EvictedNotification；EvictedNotification |
| `ConfiscationNotificationView` | 4 | 1920.0 | 0.0 | 1920.0–1920.0 | 0.0–0.0 | (0.0, 1.0)→(1.0, 1.0) | ConfiscationNotificationView；ConfiscationNotificationView |
| `WinnerNumberNotificationView` | 4 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | RouletteNotificationNumber；RouletteNotificationNumber |
| `WinnersNotificationView` | 4 | 1920.0 | 0.0 | 1920.0–1920.0 | 0.0–0.0 | (0.0, 1.0)→(1.0, 1.0) | NotificationRouletteWinners；NotificationRouletteWinners |
| `GlobalInputHoldView` | 4 | 100.0 | 100.0 | 100.0–100.0 | 100.0–100.0 | (0.5, 0.5)→(0.5, 0.5) | InputHoldView；InputHoldView |
| `InventoryUiView` | 4 | 1920.0 | 1080.0 | 748.0–1920.0 | 763.9–1080.0 | (0.0, 0.0)→(1.0, 1.0) | InventoryContainer；TouchInventoryDialog |
| `EquipsUiView` | 4 | 306.0 | 659.2 | 274.0–338.0 | 606.0–732.0 | (0.5, 1.0)→(0.5, 1.0) | TouchEquipmentView；TouchEquipmentView |
| `PocketsUiView` | 4 | 306.0 | 659.2 | 274.0–338.0 | 606.0–732.0 | (0.5, 1.0)→(0.5, 1.0) | TouchEquipmentView；TouchEquipmentView |
| `SlotDropInfoView` | 4 | 100.0 | 100.0 | 100.0–100.0 | 100.0–100.0 | (0.0, 1.0)→(0.0, 1.0) | SlotDropInfo；SlotDropInfo |
| `DamageDistanceGraphView` | 4 | 385.0 | 220.0 | 284.0–418.0 | 180.0–260.0 | (0.0, 1.0)→(0.0, 1.0) | DamageGraph；DamageGraph |
| `ArmorStatView` | 4 | 416.0 | 21.0 | 304.0–636.0 | 20.0–22.0 | (0.0, 1.0)→(0.0, 1.0) | ArmorContainer；ArmorContainer |
| `TooltipCumulativeProgressView` | 4 | 416.0 | 55.0 | 304.0–636.0 | 46.0–80.0 | (0.0, 1.0)→(0.0, 1.0) | CumulativeItems；CumulativeItems |
| `TooltipCarUpgradeView` | 4 | 416.0 | 47.0 | 304.0–636.0 | 38.0–56.0 | (0.0, 1.0)→(0.0, 1.0) | CharacteristicsUpgradeCar；CharacteristicsUpgradeCar |
| `TooltipVehicleView` | 4 | 416.0 | 386.0 | 304.0–636.0 | 264.0–570.0 | (0.0, 1.0)→(0.0, 1.0) | CharacteristicsTransport；CharacteristicsTransport |
| `TooltipFurnitureView` | 4 | 416.0 | 46.0 | 304.0–636.0 | 36.0–56.0 | (0.0, 1.0)→(0.0, 1.0) | CharacteristicsFurniture；CharacteristicsFurniture |
| `ItemTooltipWarningView` | 4 | 416.0 | 157.9 | 304.0–636.0 | 91.0–224.9 | (0.0, 1.0)→(0.0, 1.0) | TooltipWarning；TooltipWarning |
| `InventoryItemCostView` | 4 | 1087.7 | 30.0 | 212.0–1920.0 | 23.4–36.3 | (0.0, 1.0)→(1.0, 1.0) | TouchInventoryItemCost；TouchInventoryItemCost |
| `ClanBattleTeamView` | 4 | 484.0 | 927.0 | 416.0–552.0 | 816.0–1038.0 | (0.5, 0.5)→(0.5, 0.5) | BlueTeam；RedTeam |
| `AnchoredPositionTweenAnimation` | 4 | 520.0 | 38.0 | 262.0–1000.0 | 24.0–48.0 | (0.0, 0.0)→(1.0, 1.0) | Text；Content |
| `TweenSequence` | 4 | 776.0 | 477.9 | 620.0–1000.0 | 24.0–966.0 | (0.0, 0.0)→(1.0, 1.0) | AccusationDocument；Content |
| `SectorView` | 4 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | KeyboardMouseEmotionDialog；KeyboardMousePlayerContextMenu |
| `ClanCardInfoView` | 4 | 603.5 | 655.8 | 384.0–680.0 | 422.0–978.0 | (0.5, 1.0)→(0.5, 1.0) | InfoCardClan；InfoCardClan |
| `ModalIconInfoPanelView` | 4 | 651.0 | 68.0 | 411.6–806.6 | 50.0–74.0 | (0.0, 0.0)→(0.0, 0.0) | TouchIconInfoPanel；KeyboardMouseIconInfoPanel |
| `ChatContextView` | 4 | 367.0 | 63.7 | 300.0–434.0 | 52.4–75.0 | (1.0, 1.0)→(1.0, 1.0) | TouchChatContextualMenu；KeyboardMouseChatContextualMenu |
| `ResetWrappers` | 4 | 367.0 | 63.7 | 300.0–434.0 | 52.4–75.0 | (1.0, 1.0)→(1.0, 1.0) | TouchChatContextualMenu；KeyboardMouseChatContextualMenu |
| `BattlePassCurrencyView` | 4 | 93.2 | 37.1 | 93.2–182.7 | 37.1–57.5 | (0.0, 0.0)→(0.0, 0.0) | TouchBattlePassCurrencyContainer；KeyboardMouseBattlePassCurrencyContainer |
| `ReputationRewardView` | 4 | 234.0 | 168.0 | 158.0–310.0 | 102.0–254.0 | (0.0, 0.0)→(0.0, 0.0) | KeyboardMouseBigReward；TouchSmallReward |
| `BattlePassRewardView` | 4 | 88.0 | 88.0 | 88.0–88.0 | 88.0–88.0 | (0.0, 1.0)→(0.0, 1.0) | KeyboardMouseBattlePassReward；KeyboardMouseBattlePassReward |
| `ChatMessageView` | 4 | 539.0 | 28.1 | 360.0–1050.0 | 18.8–44.1 | (0.0, 0.0)→(0.0, 0.0) | TouchMiniChatMessage；KeyboardChatMessage |
| `TextHyperlinkView` | 4 | 62.8 | 23.4 | 20.4–125.6 | 18.8–37.5 | (0.0, 0.0)→(0.0, 0.0) | Text；MessageBody |
| `SkinCenterBreadcrumbView` | 4 | 1570.2 | 572.0 | 1220.3–1920.0 | 64.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | Breadcrumb；Breadcrumb |
| `SkinCenterInfoView` | 4 | 449.5 | 281.5 | 398.0–542.0 | 196.0–600.0 | (1.0, 0.0)→(1.0, 0.0) | Info；Info |
| `ScrollWithStickyHeadersView` | 4 | 633.0 | 761.0 | 488.0–778.0 | 674.0–773.8 | (0.0, 0.0)→(0.0, 1.0) | ScrollWithStickyHeadersView；ScrollWithStickyHeadersView |
| `SkinCenterRequirementPositionView` | 4 | 541.0 | 78.0 | 470.0–740.0 | 62.0–94.0 | (0.0, 0.0)→(1.0, 0.0) | Requirement；Requirement |
| `MailDialogItemView` | 4 | 73.0 | 73.0 | 48.0–112.0 | 48.0–112.0 | (0.0, 0.0)→(0.0, 0.0) | TouchMailListItemAttachment；KeyboardMouseMailListItemAttachment |
| `CodexPageView` | 4 | 0.0 | 0.0 | 0.0–0.0 | 0.0–0.0 | (0.5, 0.5)→(0.5, 0.5) | KeyboardMouseModalHintPanel；Tips (1) |
| `ConquestSectorDialogView` | 4 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | TouchPopUpDistrictOwner；KeybordMouseConquestSectorDialog |
| `SurrenderView` | 3 | 104.0 | 96.0 | 104.0–332.0 | 54.0–104.0 | (0.0, 0.0)→(1.0, 1.0) | btSurrender；btBlockRoad |
| `SurrenderHighlightAnimationView` | 3 | 104.0 | 96.0 | 104.0–332.0 | 54.0–104.0 | (0.0, 0.0)→(1.0, 1.0) | btSurrender；btBlockRoad |
| `DeferredAlarmView` | 3 | 467.7 | 42.0 | 346.0–665.9 | 31.4–60.0 | (0.5, 1.0)→(0.5, 1.0) | TimerSignaling；TimerExit |
| `VendorTreeEdgeView` | 3 | 80.0 | 80.0 | 0.0–80.0 | 60.0–80.0 | (1.0, 1.0)→(1.0, 1.0) | KeyboardMouseVendorTreeBusEdge；KeyboardMouseVendorTreeEdge |
| `TimerMarker3DViewComponent` | 3 | 70.0 | 29.0 | 70.0–70.0 | 29.0–29.0 | (0.0, 0.0)→(1.0, 1.0) | TimerMarker3DView；RaidedTimer |
| `MoveDpadView` | 3 | 644.5 | 1080.0 | 644.5–960.0 | 1080.0–1080.0 | (0.0, 0.0)→(0.5, 1.0) | MoveDpad；LeftDpad |
| `DebugGUI` | 3 | 410.0 | 400.0 | 100.0–410.0 | 100.0–400.0 | (0.0, 1.0)→(0.0, 1.0) | NetStats；CarStats |
| `MeshRenderer` | 3 | 1.0 | 0.4 | 0.0–1.0 | 0.0–0.4 | (0.5, 0.5)→(0.5, 0.5) | Nickname；Role |
| `ClanAppointmentsContainer` | 3 | 876.1 | 746.0 | 0.0–1095.9 | 40.0–772.0 | (0.0, 0.0)→(1.0, 1.0) | Appointments；Appointments |
| `SwitchRealmFriendsTooltipLineView` | 3 | 244.0 | 56.0 | 244.0–244.0 | 56.0–56.0 | (0.0, 1.0)→(0.0, 1.0) | KeyboardMouseFriendsViewAllTooltipItem；KeyboardMouseFriendsViewAllTooltipItem |
| `SkinCenterArrowsView` | 3 | 208.0 | 50.0 | 208.0–404.0 | 50.0–80.0 | (0.5, 0.0)→(0.5, 0.0) | KeyboardMouseWeaponArrowsView；KeyboardMouseWeaponArrowsView |
| `StartGamePersonalInformation` | 3 | 1920.0 | 1080.0 | 0.0–1920.0 | 0.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | TouchPersonnelFile；KeyboardMousePersonnelFile |
| `VendorTreeDialogView` | 2 | 980.0 | 560.0 | 40.0–1920.0 | 40.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | KeyboardMouseVendorTreeDialog；TouchVendorTreeDialog |
| `VendorTreeView` | 2 | 980.0 | 550.0 | 40.0–1920.0 | 20.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | KeyboardMouseVendorTree；TouchVendorTree |
| `CargoExchangerDialogView` | 2 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | TouchCargoExchangerDialog；KeyboardMouseCargoExchangerDialog |
| `VignetteBloodView` | 2 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | DamageVignette；DamageVignette |
| `IncomingDamageNotificationsView` | 2 | 550.0 | 550.0 | 550.0–550.0 | 550.0–550.0 | (0.5, 0.5)→(0.5, 0.5) | IncomingDamageNotification；IncomingDamageNotification (1) |
| `CompassView` | 2 | 1260.0 | 59.0 | 1260.0–1260.0 | 54.0–64.0 | (0.5, 1.0)→(0.5, 1.0) | CompassHudUI；CompassHudUI |
| `PerformanceInfoView` | 2 | 308.0 | 31.5 | 296.0–320.0 | 28.0–35.0 | (0.0, 1.0)→(0.0, 1.0) | PerformanceInfoView；TouchPerformanceInfoView |
| `NetworkIssuesView` | 2 | 44.0 | 42.0 | 44.0–44.0 | 42.0–42.0 | (0.0, 0.0)→(0.0, 0.0) | NetworkIssuesView；NetworkStatus |
| `TipPanelView` | 2 | 285.0 | 266.0 | 210.0–360.0 | 196.0–336.0 | (0.0, 1.0)→(0.0, 1.0) | MiniMapZone；MiniMapZone |
| `MinimapView` | 2 | 271.2 | 203.1 | 210.0–332.3 | 180.0–226.3 | (0.0, 0.0)→(1.0, 1.0) | Minimap；Minimap |
| `FinesView` | 2 | 271.0 | 43.0 | 210.0–332.0 | 32.0–54.0 | (0.0, 1.0)→(1.0, 1.0) | FinesProgress；FinesProgress |
| `InterpolatorView` | 2 | 271.0 | 43.0 | 210.0–332.0 | 32.0–54.0 | (0.0, 0.0)→(1.0, 1.0) | Progress；Progress |
| `ClanBattleTeamsProgressView` | 2 | 271.0 | 42.0 | 210.0–332.0 | 30.0–54.0 | (0.0, 0.5)→(0.0, 0.5) | Teams；Teams |
| `LocationBorderExitSnackbarView` | 2 | 504.0 | 49.2 | 504.0–504.0 | 28.0–70.4 | (0.5, 1.0)→(0.5, 1.0) | LocationBorderExitSnackbar；LocationBorderExitSnackbar |
| `InventoryCapacityView` | 2 | 87.0 | 104.0 | 70.0–104.0 | 104.0–104.0 | (1.0, 1.0)→(1.0, 1.0) | HintInventory；btInventory |
| `RadioNotificationView` | 2 | 150.0 | 153.7 | 150.0–150.0 | 151.5–156.0 | (1.0, 0.0)→(1.0, 0.0) | RadioImageGroup；RadioImageGroup |
| `SurrenderOrderView` | 2 | 104.0 | 96.2 | 104.0–104.0 | 88.5–104.0 | (0.0, 0.0)→(1.0, 1.0) | btSurrenderOrder；btCry |
| `BollardButtonView` | 2 | 187.0 | 59.0 | 42.0–332.0 | 54.0–64.0 | (0.0, 0.0)→(0.0, 0.0) | ButtonBlockRoad；btBlockRoad |
| `ClanBattleQuestPanelView` | 2 | 345.5 | 96.4 | 285.0–406.0 | 52.8–140.0 | (0.0, 1.0)→(0.0, 1.0) | QuestGvG；QuestGvG |
| `QuestEventView` | 2 | 345.5 | 109.8 | 285.0–406.0 | 60.8–158.8 | (0.0, 1.0)→(0.0, 1.0) | KeyboardMouseQuestEvent；TouchQuestEvent |
| `CloseRoomView` | 2 | 345.5 | 142.7 | 285.0–406.0 | 78.2–207.3 | (0.0, 1.0)→(0.0, 1.0) | KeyboardMouseQuestCloseRoom；TouchQuestCloseRoom |
| `KillLogsView` | 2 | 810.0 | 144.0 | 620.0–1000.0 | 124.0–164.0 | (0.0, 1.0)→(0.0, 1.0) | KeyboardMouseKillLogs；TouchKillLogs |
| `BecomeRobberPanelHighlightView` | 2 | 286.9 | 50.0 | 211.8–362.0 | 36.0–64.0 | (0.5, 0.5)→(0.5, 0.5) | BtMask；BtMask |
| `CargoUiView` | 2 | 260.4 | 45.0 | 188.8–332.0 | 36.0–54.0 | (0.5, 0.0)→(0.5, 0.0) | BtCargo；BtDropCargo |
| `HoldingCellTimerView` | 2 | 406.9 | 51.0 | 346.0–467.7 | 42.0–60.0 | (0.5, 1.0)→(0.5, 1.0) | HoldingCellTimer；HoldingCellTimer |
| `ForceLeavePanelView` | 2 | 314.0 | 108.0 | 314.0–314.0 | 102.0–114.0 | (0.5, 0.0)→(0.5, 0.0) | ForceLeavePanel；ForceLeavePanel |
| `HelicopterHeightView` | 2 | 10.6 | 149.9 | 8.0–13.2 | 122.0–177.8 | (0.5, 0.5)→(0.5, 0.5) | HelicopterHeightDesignation；HelicopterHeightDesignation |
| `ScreamMarkerView` | 2 | 67.3 | 70.8 | 67.3–67.3 | 70.8–70.8 | (0.0, 0.0)→(0.0, 0.0) | CopScreamMarkerView；ScreamMarkerView |
| `ClanBattleFlagHudView` | 2 | 960.0 | 540.0 | 0.0–1920.0 | 0.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | ControlPointGvG；TouchControlPointGvG |
| `StaminaBarView` | 2 | 60.0 | 60.0 | 60.0–60.0 | 60.0–60.0 | (0.5, 0.5)→(0.5, 0.5) | SwimmingGroup；SwimmingGroup |
| `AmmoBarView` | 2 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | AmmoBar；AmmoBar |
| `NetStatsView` | 2 | 334.7 | 242.0 | 300.0–369.4 | 190.5–293.6 | (0.0, 1.0)→(0.0, 1.0) | NetStats；NetStats |
| `NetGraphView` | 2 | 302.0 | 144.8 | 302.0–302.0 | 144.8–144.8 | (0.0, 1.0)→(0.0, 1.0) | NetGraph；NetGraph |
| `PacketStatsGraphView` | 2 | 300.0 | 90.0 | 300.0–300.0 | 90.0–90.0 | (0.0, 1.0)→(0.0, 1.0) | Graph；Graph |
| `InterpolationStatsGraphView` | 2 | 300.0 | 50.0 | 300.0–300.0 | 50.0–50.0 | (0.0, 1.0)→(0.0, 1.0) | Graph；Graph |
| `InputsStatsGraphView` | 2 | 300.0 | 50.0 | 300.0–300.0 | 50.0–50.0 | (0.0, 1.0)→(0.0, 1.0) | Graph；Graph |
| `ConnectionStatsGraphView` | 2 | 300.0 | 20.0 | 300.0–300.0 | 20.0–20.0 | (0.0, 1.0)→(0.0, 1.0) | ConnectionStats；ConnectionStats |
| `VoiceChatBattleDebugView` | 2 | 700.0 | 500.0 | 700.0–700.0 | 500.0–500.0 | (0.0, 0.5)→(0.0, 0.5) | VoiceChatDebugView；VoiceChatDebugView |
| `VoiceChatBattleParticipantDebugView` | 2 | 662.0 | 36.4 | 662.0–662.0 | 36.4–36.4 | (0.0, 1.0)→(0.0, 1.0) | ParticipantDebugView；ParticipantDebugView |
| `SoundMarkerView` | 2 | 0.0 | 0.0 | 0.0–0.0 | 0.0–0.0 | (0.5, 0.5)→(0.5, 0.5) | KeyboardMouseSoundMarker；TouchSoundMarker |
| `VendorTreeBusEdgeView` | 2 | 0.0 | 60.0 | 0.0–0.0 | 60.0–60.0 | (1.0, 1.0)→(1.0, 1.0) | TouchVendorTreeBusEdge；KeyboardMouseVendorTreeBusEdge |
| `ClanLogSimpleLineView` | 2 | 584.0 | 82.6 | 536.0–632.0 | 67.9–97.2 | (0.0, 1.0)→(0.0, 1.0) | TouchClanSimpleEvent；KeyboardMouseClanSimpleEvent |
| `MoneyLaunderingDialogView` | 2 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | TouchMoneyLaundering；KeyboardMouseMoneyLaundering |
| `BarterDialogView` | 2 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | TouchBarterDialog；KeyboardMouseBarterDialog |
| `VendorTreeItemView` | 2 | 0.0 | 0.0 | 0.0–0.0 | 0.0–0.0 | (0.5, 0.5)→(0.5, 0.5) | TouchVendorTreeItem；KeyboardMouseVendorTreeItem |
| `InventoryDropMessageView` | 2 | 1918.0 | 1080.0 | 1918.0–1918.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | TouchInventoryDropMessageView；KeyboardInventoryDropMessageView |
| `TopBattleUIView` | 2 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | KeyboardMouseTopBattleUI；TouchTopBattleUI |
| `TopHudActivateView` | 2 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | KeyboardMouseTopBattleUI；TouchTopBattleUI |
| `ClanBattleResultNotificationView` | 2 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | NotificationResultGvG；NotificationResultGvG |
| `LocationEventNotificationView` | 2 | 1920.0 | 0.0 | 1920.0–1920.0 | 0.0–0.0 | (0.0, 1.0)→(1.0, 1.0) | EventNotificationView；EventNotificationView |
| `ConfiscationFinalMessageView` | 2 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | NotificationTextConfiscation；NotificationTextConfiscation |
| `TattooUnlockDialogView` | 2 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | KeyboardMouseTattooUnlockDialog；TouchTattooUnlockDialog |
| `TattooUnlockAnimationSubdialogView` | 2 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | KeyboardMouseTattooAnimationDialog；TouchTattooAnimationDialog |
| `DragItemView` | 2 | 100.0 | 100.0 | 100.0–100.0 | 100.0–100.0 | (0.5, 0.5)→(0.5, 0.5) | TouchDragItemView；KeyboardMouseDragItemView |
| `ResourceNotificationView` | 2 | 0.0 | 0.0 | 0.0–0.0 | 0.0–0.0 | (0.5, 0.5)→(0.5, 0.5) | KeyboardMouseResourceNotification；TouchResourceNotification |
| `DeathScreenView` | 2 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | KeyboardMouseDeathScreen；TouchDeathScreen |
| `SceneTextureReceiver` | 2 | 1940.0 | 1100.0 | 1940.0–1940.0 | 1100.0–1100.0 | (0.0, 0.0)→(1.0, 1.0) | UIScreenShootGrayscale_BG；UIScreenShootGrayscale_BG |
| `CargoCollectionDialogView` | 2 | 1662.0 | 1080.0 | 1404.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | TouchShelvingDialog；KeyboardMouseShelvingDialog |
| `TraderShowcaseView` | 2 | 758.0 | 703.5 | 688.0–828.0 | 686.0–721.0 | (0.5, 1.0)→(0.5, 1.0) | TouchLaptopShop；KeyboardMouseLaptopShow |
| `VendorTreeTooltipView` | 2 | 960.0 | 540.0 | 0.0–1920.0 | 0.0–1080.0 | (0.5, 0.5)→(0.5, 0.5) | KeyboardMouseVendorTreeTooltipView；TouchVendorTreeTooltipView |
| `KeyboardMouseItemTooltipView` | 2 | 0.0 | 0.0 | 0.0–0.0 | 0.0–0.0 | (0.5, 0.5)→(0.5, 0.5) | KeyboardMouseItemTooltip；KeyboardMouseItemTooltip |
| `VendorTreeRequirementsView` | 2 | 505.0 | 337.9 | 374.0–636.0 | 255.8–420.0 | (0.0, 1.0)→(0.0, 1.0) | VendorTreeRequirements；VendorTreeRequirements  |
| `TaxCollectionDialogView` | 2 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | TouchTaxCollectionDialog；KeyboardMouseTaxCollectionDialog |
| `SettlementOwnerPanelView` | 2 | 498.0 | 107.0 | 396.0–600.0 | 80.0–134.0 | (0.0, 1.0)→(1.0, 1.0) | SettlementOwnerPanel；SettlementOwnerPanel |
| `ClanOwnerPanelView` | 2 | 498.0 | 107.0 | 396.0–600.0 | 80.0–134.0 | (0.0, 1.0)→(1.0, 1.0) | ClanOwnerPanel；ClanOwnerPanel |
| `CollectionDialogView` | 2 | 959.5 | 1080.0 | 0.0–1919.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | KeyboardMouseCollectionTableDialog；TouchCollectionTableDialog |
| `ClanProtectingInfoDialogView` | 2 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | TouchClanDefendInfoDialog；KeyboardMouseClanDefendInfoDialog |
| `CharacterOverlayStatView` | 2 | 0.0 | 0.0 | 0.0–0.0 | 0.0–0.0 | (0.0, 0.0)→(0.0, 0.0) | KeyboardMouseCharacterStatCityOverlay；TouchCharacterStatCityOverlay |
| `VehicleBenchDialogView` | 2 | 960.0 | 1080.0 | 0.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | TouchVehicleBenchDialog；KeyboardMouseVehicleBenchDialog |
| `TalkDialogView` | 2 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | TouchTalkDialogView；KeyboardMouseTalkDialogView |
| `BuilderDialogView` | 2 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | KeyboardMouseBuilderDialog；TouchBuilderDialog |
| `RouletteInventoryDialogView` | 2 | 960.0 | 1080.0 | 0.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | KeyboardMouseTokenDialog；TouchTokenDialog |
| `RouletteDialogView` | 2 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | TouchRouletteUi；KeyboardMouseRouletteUi |
| `RouletteSelectionView` | 2 | 75.0 | 94.0 | 48.0–102.0 | 60.0–128.0 | (0.0, 0.0)→(0.0, 0.0) | ViewButton；ViewButton |
| `DamagePopupView` | 2 | 100.0 | 100.0 | 100.0–100.0 | 100.0–100.0 | (0.5, 0.5)→(0.5, 0.5) | KeyboardMouseDamagePopup；TouchDamagePopup |
| `TraderCardView` | 2 | 247.0 | 166.0 | 224.0–270.0 | 150.0–182.0 | (0.0, 1.0)→(0.0, 1.0) | TouchLaptopTraderCard；KeyboardMouseLaptopTraderCard |
| `LocationEventMarkerView` | 2 | 0.0 | 0.0 | 0.0–0.0 | 0.0–0.0 | (0.5, 0.5)→(0.5, 0.5) | KeyboardMouseLocationEventHUDMarker；TouchLocationEventHUDMarker |
| `InventoryItemCollectionView` | 2 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | KeyboardMouseInventoryItemCollection；TouchInventoryItemCollection |
| `ProlongedActionView` | 2 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | TouchProlongedAction；KeyboardMouseProlongedAction |
| `PaginatorView` | 2 | 502.8 | 60.0 | 455.0–550.5 | 50.0–70.0 | (0.0, 0.0)→(1.0, 0.0) | Paginator；Paginator |
| `LookView` | 2 | 574.0 | 634.0 | 188.0–960.0 | 188.0–1080.0 | (0.5, 0.0)→(1.0, 1.0) | LookView；btShotRight |
| `BuyerDialogUpdaterView` | 2 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | KeyboardMouseBuyerDialog；TouchBuyerDialog |
| `AnimationEventReceiver` | 2 | 196.0 | 36.0 | 196.0–196.0 | 32.0–40.0 | (0.5, 0.5)→(0.5, 0.5) | Progress；Progress |
| `PingMarkerView` | 2 | 0.0 | 0.0 | 0.0–0.0 | 0.0–0.0 | (0.5, 0.5)→(0.5, 0.5) | PingMarkerView；MarkerCapturePoint |
| `RouletteRecipeView` | 2 | 464.0 | 152.0 | 378.0–550.0 | 120.0–184.0 | (0.0, 1.0)→(0.0, 1.0) | KeyboardMouseTokenRecipe；TouchTokenRecipe |
| `RouletteBarterItemView` | 2 | 116.0 | 92.0 | 92.0–140.0 | 68.0–116.0 | (0.0, 0.0)→(0.0, 0.0) | KeyboardMouseBarterItem；TouchCashItem |
| `InventoryItemAmmoView` | 2 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | KeyboardMouseInventoryItemtAmmo；TouchInventoryItemAmmo |
| `CopEquipmentCardView` | 2 | 329.0 | 669.0 | 288.0–370.0 | 608.0–730.0 | (0.5, 0.5)→(0.5, 0.5) | TouchCopEquipment；KeyboardCopEquipment |
| `RegenerationBarView` | 2 | 73.2 | 73.3 | 73.0–73.3 | 73.0–73.5 | (0.5, 0.5)→(0.5, 0.5) | RegenerationEffect；RegenerationEffect |
| `MapObjectivesPanelView` | 2 | 538.0 | 1080.0 | 282.0–794.0 | 1080.0–1080.0 | (0.0, 0.0)→(0.0, 1.0) | ObjectivesPanel (Collections, Events)；ObjectivesPanel (Collections, Event) |
| `MapEventPanelView` | 2 | 538.0 | 1080.0 | 282.0–794.0 | 1080.0–1080.0 | (0.0, 0.0)→(0.0, 1.0) | ObjectivesPanel (Collections, Events)；ObjectivesPanel (Collections, Event) |
| `MapCounterPopulationView` | 2 | 285.8 | 24.9 | 285.8–285.8 | 24.9–24.9 | (1.0, 0.0)→(1.0, 0.0) | Population；Population |
| `MapObjectInfoPanelView` | 2 | 563.5 | 873.0 | 412.0–715.0 | 666.0–1080.0 | (1.0, 0.0)→(1.0, 1.0) | TouchInfoPanelLocal；KeyboardInfoPanelLocal |
| `MapObjectInfoOwnerView` | 2 | 206.0 | 25.0 | 0.0–412.0 | 0.0–50.0 | (0.0, 0.0)→(0.0, 0.0) | OwnerPanel；OwnerInfo |
| `MapObjectInfoRewardItemView` | 2 | 90.0 | 90.0 | 62.0–118.0 | 62.0–118.0 | (0.0, 1.0)→(0.0, 1.0) | TouchMapRewardItem；KeyboardMouseMapRewardItem |
| `OpenBankAccountInfoDialogView` | 2 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | TouchOpenBankAccountInfoDialogView；KeyboardMouseOpenBankAccountInfoDialogView |
| `RouletteChipSelectionView` | 2 | 163.0 | 90.0 | 106.0–220.0 | 60.0–120.0 | (0.0, 0.0)→(0.0, 0.0) | KeyboardButtonToken；TouchButtonToken |
| `PlotDefenseBlockDurabilityView` | 2 | 0.0 | 0.0 | 0.0–0.0 | 0.0–0.0 | (1.0, 1.0)→(1.0, 1.0) | KeyboardMousePlotDefenseBlockDurability；TouchPlotDefenseBlockDurability |
| `BarterRecipeView` | 2 | 550.0 | 191.0 | 400.0–700.0 | 142.0–240.0 | (0.0, 1.0)→(0.0, 1.0) | TouchBarterRecipe；KeyboardMouseBarterRecipe |
| `ItemTooltipView` | 2 | 358.0 | 450.4 | 0.0–716.0 | 0.0–900.7 | (0.0, 0.0)→(0.0, 0.0) | TouchItemTooltip；TouchItemTooltip |
| `ClanLogCashLineView` | 2 | 584.0 | 131.2 | 536.0–632.0 | 67.9–194.5 | (0.0, 1.0)→(0.0, 1.0) | KeyboardMouseClanCashEvent；TouchClanCashEvent |
| `RentPlotInfoDialogView` | 2 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | KeyboardMouseRentPlotInfoDialog；TouchRentPlotInfoDialog |
| `PrisonAccusationView` | 2 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | KeyboardMousePrisonAccusationDialog；TouchPrisonAccusationDialog |
| `PrisonAccusationDocumentView` | 2 | 1940.0 | 1100.0 | 1940.0–1940.0 | 1100.0–1100.0 | (0.0, 0.0)→(1.0, 1.0) | KeyboardMousePrisonAccusation；TouchPrisonAccusation |
| `PrisonImprisonmentView` | 2 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | KeyboardMouseImprisonment；TouchImprisonment |
| `ClanLogAddedCashLineView` | 2 | 852.0 | 164.0 | 632.0–1072.0 | 67.9–260.1 | (0.0, 0.0)→(0.0, 1.0) | TouchClanAddedCashEvent；KeyboardMouseClanAddedCashEvent |
| `KillLogLineView` | 2 | 810.0 | 30.0 | 620.0–1000.0 | 24.0–36.0 | (0.0, 0.0)→(0.0, 0.0) | KeyboardMouseKillLogLine；TouchKillLogLine |
| `ResourcePopupContainerView` | 2 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | TouchResourcePopupContainer；KeyboardResourcePopupContainer |
| `LogDateView` | 2 | 1277.5 | 30.5 | 635.0–1920.0 | 30.5–30.5 | (0.0, 1.0)→(1.0, 1.0) | KeyboardMouseLogDateView；TouchLogDateView |
| `CopEquipDialogView` | 2 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | TouchCopEquipDialog；KeyboardMouseCopEquipDialog |
| `PageIndicatorView` | 2 | 8.0 | 8.0 | 0.0–16.0 | 0.0–16.0 | (0.0, 1.0)→(0.0, 1.0) | PageIndicator；PageIndicator_MainMenu |
| `ClanBattleMemberView` | 2 | 396.0 | 39.0 | 378.0–414.0 | 36.0–42.0 | (0.0, 0.0)→(0.0, 0.0) | KeyboardMouseClanBattleMember；TouchClanBattleMember |
| `CurrencyExchangeDialogView` | 2 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | TouchCurrencyExchangeDialog；KeyboardMouseCurrencyExchangeDialog |
| `ClanBattleEnterDialogView` | 2 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | TouchPopUpEnterGvg；KeyboardMousePopUpEnterGvg |
| `AchievementsDialogView` | 2 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | KeyboardMouseAchievementsDialog；TouchAchievementsDialog |
| `AchievementTooltipView` | 2 | 0.0 | 0.0 | 0.0–0.0 | 0.0–0.0 | (0.5, 0.5)→(0.5, 0.5) | AchievementTooltip；AchievementTooltip |
| `ClanLogPrimaryLineView` | 2 | 584.0 | 237.5 | 536.0–632.0 | 124.8–350.3 | (0.0, 1.0)→(0.0, 1.0) | KeyboardMouseClanPrimaryEvent；TouchClanPrimaryEvent |
| `TextMeshPro` | 2 | 1.0 | 0.4 | 1.0–1.0 | 0.4–0.4 | (0.5, 0.5)→(0.5, 0.5) | Nickname；Role |
| `UiGraphView` | 2 | 338.0 | 90.0 | 338.0–338.0 | 90.0–90.0 | (0.0, 0.5)→(1.0, 0.5) | CurrencyExchangeGraph (Daily)；CurrencyExchangeGraph (AllTime) |
| `UiGraphGridView` | 2 | 338.0 | 90.0 | 338.0–338.0 | 90.0–90.0 | (0.0, 0.5)→(1.0, 0.5) | CurrencyExchangeGraph (Daily)；CurrencyExchangeGraph (AllTime) |
| `UiGraphTooltipView` | 2 | 338.0 | 90.0 | 338.0–338.0 | 90.0–90.0 | (0.0, 0.5)→(1.0, 0.5) | CurrencyExchangeGraph (Daily)；CurrencyExchangeGraph (AllTime) |
| `UiGraphLineView` | 2 | 485.0 | 90.0 | 353.0–617.0 | 90.0–90.0 | (0.0, 0.0)→(1.0, 1.0) | GraphLine；GraphLine |
| `StateGraphicColorStyle` | 2 | 485.0 | 90.0 | 353.0–617.0 | 90.0–90.0 | (0.0, 0.0)→(1.0, 1.0) | GraphLine；GraphLine |
| `PartyMemberPanelsView` | 2 | 1141.3 | 540.0 | 362.6–1920.0 | 0.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | KeyboardPartyPanels；TouchPartyPanels |
| `ProcessingDialogView` | 2 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | KeyboardMouseModalDialog_WithoutBacking；TouchModalDialog_WithoutBacking |
| `BattlePassPageIndicatorView` | 2 | 8.0 | 129.0 | 8.0–8.0 | 129.0–129.0 | (0.5, 0.5)→(0.5, 0.5) | KeyboardMouseBattlePassPageIndicator；TouchBattlePassPageIndicator |
| `ItemLayoutDialogView` | 2 | 244.0 | 150.0 | 160.0–328.0 | 100.0–200.0 | (0.0, 1.0)→(0.0, 1.0) | TouchItemLayoutDialogView；KeyboardMouseItemLayoutDialogView |
| `ClanInfoContainerView` | 2 | 986.0 | 759.0 | 876.1–1095.9 | 746.0–772.0 | (0.0, 0.0)→(1.0, 1.0) | Info；Info |
| `ClanFinancesView` | 2 | 546.8 | 138.3 | 411.6–682.0 | 122.0–154.5 | (0.0, 0.0)→(1.0, 0.0) | FinancePanel；FinancePanel |
| `ClanAnnouncementView` | 2 | 547.4 | 316.0 | 411.8–683.0 | 262.0–370.0 | (1.0, 1.0)→(1.0, 1.0) | Announcement；Announcement |
| `ClanProtectionContainerView` | 2 | 985.3 | 759.0 | 874.6–1095.9 | 746.0–772.0 | (0.0, 0.0)→(1.0, 1.0) | Protection；Protection |
| `ClanParticipantsContainerView` | 2 | 1393.9 | 674.0 | 1256.0–1531.8 | 672.0–676.0 | (0.0, 0.0)→(1.0, 1.0) | Participants；Participants |
| `ClanRequestsContainerView` | 2 | 1393.9 | 674.0 | 1256.0–1531.8 | 672.0–676.0 | (0.0, 0.0)→(1.0, 1.0) | Requests；Requests |
| `ClanParticipantContextMenuView` | 2 | 410.0 | 394.0 | 340.0–480.0 | 390.0–398.0 | (1.0, 1.0)→(1.0, 1.0) | TouchClanContextualMenu；KeyboardClanContextualMenu |
| `BattlePassRewardsPageView` | 2 | 392.0 | 680.0 | 392.0–392.0 | 680.0–680.0 | (0.0, 1.0)→(0.0, 1.0) | TouchBattlePassRewardsPage；KeyboardMouseBattlePassRewardsPage |
| `ModalDialogView` | 2 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | KeyboardMouseModalDialog；TouchModalDialog |
| `ModalCountdownView` | 2 | 358.6 | 67.4 | 317.3–400.0 | 46.0–88.8 | (0.0, 1.0)→(0.0, 1.0) | TimerContainer；TimerContainer |
| `ModalTransferCoinView` | 2 | 710.0 | 75.5 | 620.0–800.0 | 60.0–91.0 | (0.0, 1.0)→(0.0, 1.0) | KeyboardMouseTextFieldMoney；TouchTextFieldMoney |
| `ClanBetLineView` | 2 | 613.5 | 261.0 | 547.0–680.0 | 222.0–300.0 | (0.0, 1.0)→(0.0, 1.0) | KeyboardMouseClanBetListItem；TouchClanBetListItem |
| `PerformanceInfoSettingsView` | 2 | 521.2 | 716.0 | 0.0–1042.4 | 572.0–860.0 | (0.0, 1.0)→(0.0, 1.0) | OtherAdvancedContainer；KeyboardMouseSettingsOtherTab |
| `ClanRankDialogView` | 2 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | KeybordMouseClanRanksDialog；TouchClanRanksDialog |
| `RealmScheduleTimeView` | 2 | 44.0 | 28.0 | 44.0–44.0 | 28.0–28.0 | (0.0, 0.0)→(0.0, 0.0) | KeyboardMouseServerSchedule_TimePanel；TouchServerSchedule_TimePanel |
| `ChatSettingsView` | 2 | 1248.5 | 1265.0 | 1137.0–1360.0 | 1032.0–1498.0 | (0.0, 1.0)→(0.0, 1.0) | KeyboardMouseSettingsSocialTab；TouchSettingsSocialTab |
| `TutorialFinishDialogView` | 2 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | KeybordMouseTutorialFinishDialogView；TouchTutorialFinishDialogView |
| `BattlePassPremiumDialogView` | 2 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | TouchBattlePassPremiumDialog；KeyboardMouseBattlePassPremiumDialog |
| `MailDialogErrorLabelView` | 2 | 0.0 | 0.0 | 0.0–0.0 | 0.0–0.0 | (0.0, 0.0)→(0.0, 0.0) | TouchMailErrorText；KeyboardMouseMailErrorText |
| `SettlementCardView` | 2 | 432.0 | 646.0 | 364.0–500.0 | 604.0–688.0 | (0.0, 0.0)→(0.0, 0.0) | KeyboardMouseSettlementCard；TouchSettlementCard |
| `MailDialogListItemView` | 2 | 500.0 | 100.0 | 500.0–500.0 | 100.0–100.0 | (0.0, 0.0)→(0.0, 0.0) | TouchMailListItem；KeyboardMouseMailListItem |
| `AnimatorEventView` | 2 | 360.0 | 180.0 | 360.0–360.0 | 180.0–180.0 | (0.5, 0.5)→(0.5, 0.5) | Logo_WaveAnimation；DELETELogo |
| `ClanShowdownLineView` | 2 | 613.5 | 261.0 | 547.0–680.0 | 222.0–300.0 | (0.0, 1.0)→(0.0, 1.0) | KeyboardMouseClanShowdownListItem；TouchClanShowdownListItem |
| `CurrenciesView` | 2 | 1460.0 | 570.0 | 1000.0–1920.0 | 60.0–1080.0 | (1.0, 1.0)→(1.0, 1.0) | TouchCurrencies；KeyboardMouseCurrencies |
| `PrivateChatContactView` | 2 | 975.0 | 61.0 | 566.0–1384.0 | 42.0–80.0 | (0.0, 1.0)→(0.0, 1.0) | TouchPersonalBlock；KeyboardMousePersonalBlock |
| `QualitySettingsView` | 2 | 1006.5 | 1785.0 | 876.0–1137.0 | 1620.0–1950.0 | (0.0, 1.0)→(0.0, 1.0) | GraphicOptionContainer；GraphicOptionContainer |
| `MailDialogView` | 2 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | TouchMailDialog；KeyboardMouseMailDialog |
| `SideMenuDialogView` | 2 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | TouchSideMenu；KeyboardMouseSideMenu |
| `RadioGroupView` | 2 | 361.6 | 294.0 | 281.9–441.3 | 226.0–362.0 | (0.0, 0.0)→(0.0, 0.0) | KeyboardCheckBoxList；TouchCheckBoxList |
| `SliderInputFieldView` | 2 | 710.0 | 100.6 | 620.0–800.0 | 91.2–110.0 | (0.5, 0.5)→(0.5, 0.5) | DELETE_KeyboardMouseSliderInputField；DELETE_TouchSliderInputField |
| `ClanProtectionLineView` | 2 | 1345.0 | 169.0 | 1262.0–1428.0 | 154.0–184.0 | (0.0, 1.0)→(0.0, 1.0) | TouchClanPointLine；KeyboardClanPointLine |
| `MailDialogMoreItemsView` | 2 | 61.0 | 61.0 | 48.0–74.0 | 48.0–74.0 | (0.0, 1.0)→(0.0, 1.0) | KeyboardMouseMailMoreItems；TouchMailMoreItems |
| `RegionSwitchListView` | 2 | 1920.0 | 0.0 | 1920.0–1920.0 | 0.0–0.0 | (0.0, 1.0)→(0.0, 1.0) | KeyboardMouseChangeRegionList；TouchChangeRegionList |
| `BlackListItemView` | 2 | 460.5 | 52.1 | 396.0–525.0 | 40.0–64.1 | (0.0, 0.0)→(0.0, 0.0) | TouchBlacklistMember；KeyboardMouseBlacklistMember |
| `CodexBuffPageElementView` | 2 | -371.5 | 65.0 | -1310.0–567.0 | 50.0–80.0 | (0.0, 0.5)→(1.0, 0.5) | TouchCodexBuffPageElement；KeyboardMouseCodexBuffPageElement |
| `PopupNotificationDialogView` | 2 | 537.0 | 172.0 | 452.0–622.0 | 124.0–220.0 | (1.0, 1.0)→(1.0, 1.0) | TouchPopupConfirmationPopup；KeyboardMousePopupConfirmation |
| `ShortenedProxyTextSetter` | 2 | 41.6 | 23.4 | 20.4–62.8 | 18.8–28.1 | (0.0, 0.0)→(0.0, 0.0) | Text；MessageBody |
| `BattlePassMoreRewardsView` | 2 | 52.0 | 88.0 | 52.0–52.0 | 88.0–88.0 | (0.0, 1.0)→(0.0, 1.0) | TouchBattlePassMoreRewards；KeyboardMouseBattlePassMoreRewards |
| `RegionEntryView` | 2 | 525.0 | 50.0 | 450.0–600.0 | 40.0–60.0 | (0.0, 0.0)→(0.0, 0.0) | TouchChangeRegionPanel；KeyboardMouseChangeRegionPanel |
| `SkinCenterDialogView` | 2 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | KeyboardSkinCenterDialog；TouchSkinCenterDialog |
| `SkinCenterDialogRequirementsView` | 2 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | KeyboardSkinCenterDialog；TouchSkinCenterDialog |
| `BattlePassBannerView` | 2 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | KeyboardMouseBattlePassDialogView；TouchBattlePassDialogView |
| `BattlePassRewardsView` | 2 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | KeyboardMouseBattlePassRewardsView；TouchBattlePassRewardsView |
| `ScrollWheelView` | 2 | 392.0 | 697.0 | 392.0–392.0 | 680.0–714.0 | (0.5, 0.0)→(0.5, 1.0) | PagesContainer；PagesContainer |
| `SwipeView` | 2 | 392.0 | 697.0 | 392.0–392.0 | 680.0–714.0 | (0.5, 0.0)→(0.5, 1.0) | PagesContainer；PagesContainer |
| `SkinCenterTattooInfoView` | 2 | 400.0 | 114.0 | 300.0–500.0 | 72.0–156.0 | (0.0, 1.0)→(0.0, 1.0) | TattooInfo；TattooInfo |
| `SkinCenterCoinsPackView` | 2 | 312.0 | 608.0 | 288.0–336.0 | 608.0–608.0 | (0.0, 0.0)→(0.0, 0.0) | KeyboardMouseSkinCenterCoinsPack；TouchSkinCenterCoinsPack |
| `ClanParticipantLineView` | 2 | 1859.5 | 82.0 | 1837.0–1882.0 | 72.0–92.0 | (0.0, 0.0)→(1.0, 0.0) | KeyboardMouseClanMemberLine；TouchClanMemberLine |
| `OnlineStatusView` | 2 | 257.1 | 71.0 | 218.0–296.2 | 52.0–90.0 | (1.0, 0.5)→(1.0, 0.5) | OnlineStatus；OnlineStatus |
| `BlackListDialogView` | 2 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | KeyboardMouseBlacklistUi；TouchBlacklistUi |
| `PoliceReinforcementInvitePopupView` | 2 | 554.0 | 197.5 | 370.0–738.0 | 125.0–270.0 | (1.0, 1.0)→(1.0, 1.0) | TouchPoliceReinforcementInvitePopup；KeyboardMousePoliceReinforcementInvitePopup |
| `SlotTooltipMiniView` | 2 | 0.0 | 0.0 | 0.0–0.0 | 0.0–0.0 | (0.5, 0.5)→(0.5, 0.5) | KeyboardMouseTooltipMini；TouchTooltipMini |
| `ClanInvitePopupView` | 2 | 595.5 | 296.7 | 453.0–738.0 | 212.4–380.9 | (0.5, 1.0)→(0.5, 1.0) | TouchClanInvitePopup；KeyboardMouseClanInvitePopup |
| `ClanRequestLineView` | 2 | 1749.0 | 82.0 | 1616.0–1882.0 | 72.0–92.0 | (0.0, 0.5)→(1.0, 0.5) | KeyboardClanRequestLine；TouchClanRequestLine |
| `TimeStatusView` | 2 | 261.2 | 72.0 | 192.0–330.4 | 72.0–72.0 | (0.0, 0.0)→(0.0, 1.0) | Time；Time |
| `PercentBuffNotificationView` | 2 | 1207.3 | 582.0 | 494.7–1920.0 | 84.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | TouchPercentBuffNotification；KeyboardMousePercentBuffNotification |
| `MinMaxSliderView` | 2 | 722.0 | 15.0 | 630.0–814.0 | 0.0–30.0 | (0.0, 0.0)→(0.0, 0.0) | TouchSliderPanelMinMax；KeyboardMouseSliderPanelMinMax |
| `ForceRebuildLayout` | 2 | 722.0 | 15.0 | 630.0–814.0 | 0.0–30.0 | (0.0, 0.0)→(0.0, 0.0) | TouchSliderPanelMinMax；KeyboardMouseSliderPanelMinMax |
| `ClanSearchLineView` | 2 | 1340.0 | 83.0 | 1196.0–1484.0 | 72.0–94.0 | (0.0, 1.0)→(1.0, 1.0) | KeyboardMouseSearchClanLine；TouchSearchClanLine |
| `CodexDialogView` | 2 | 40.0 | 40.0 | 40.0–40.0 | 40.0–40.0 | (0.0, 0.0)→(1.0, 1.0) | TouchCodex；KeyboardMouseCodex |
| `CodexPageElementView` | 2 | -379.0 | 65.0 | -1325.0–567.0 | 50.0–80.0 | (0.0, 1.0)→(0.0, 1.0) | KeyboardMouseCodexHintPageElement；TouchCodexHintPageElement |
| `LandOwnershipDialogView` | 2 | 980.0 | 560.0 | 40.0–1920.0 | 40.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | TouchLandOwnershipDialog；KeyboardMouseLandOwnershipDialog |
| `LandOwnershipSettlementView` | 2 | 990.0 | 1064.8 | 40.0–1940.0 | 1029.5–1100.0 | (0.0, 0.0)→(1.0, 1.0) | TouchSettlementsUI；Settlements |
| `ChatDialogView` | 2 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | TouchChatUi；KeyboardMouseChatUi |
| `ChatSegmentScroll` | 2 | 946.6 | 483.1 | 508.0–1385.2 | 231.7–734.4 | (0.0, 0.0)→(1.0, 1.0) | RequestsList；Scroll |
| `UnderlineRenderer` | 2 | 914.0 | 0.0 | 472.0–1356.0 | 0.0–0.0 | (0.0, 0.0)→(1.0, 0.0) | UnderlineRenderer；UnderlineRenderer |
| `ModalDoubleInfoPanelView` | 2 | 710.0 | 80.0 | 620.0–800.0 | 70.0–90.0 | (0.0, 0.0)→(0.0, 0.0) | TouchDoubleInfoPanel；KeyboardMouseDoubleInfoPanel |
| `ProtectionScheduleTimePanelView` | 2 | 244.0 | 68.0 | 244.0–244.0 | 68.0–68.0 | (0.0, 1.0)→(0.0, 1.0) | KeyboardMouseDefendScheduleTooltip_TimePanel；TouchDefendScheduleTooltip_TimePanel |
| `SkinCenterColorView` | 2 | 101.0 | 101.0 | 26.0–176.0 | 26.0–176.0 | (0.0, 1.0)→(0.0, 1.0) | KeyboardSkinCenterColor；TouchSkinCenterColor |
| `PitchGridLayoutGroup` | 2 | 480.4 | 530.2 | 435.2–525.6 | 453.7–606.7 | (0.0, 1.0)→(1.0, 1.0) | Content；Content |
| `PopupClanDialogView` | 2 | 980.0 | 560.0 | 40.0–1920.0 | 40.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | KeybordMousePopUpClanBanner；TouchPopUpClanBanner |
| `TimeSliderView` | 2 | 710.0 | 102.0 | 620.0–800.0 | 78.0–126.0 | (0.5, 0.5)→(0.5, 0.5) | TouchSliderTime；KeyboardMouseSliderTime |
| `LayoutItemsModalDialogView` | 2 | 550.0 | 150.0 | 384.0–716.0 | 100.0–200.0 | (0.0, 0.0)→(0.0, 0.0) | KeyboardMouseLayoutItemsModalDialog；TouchLayoutItemsModalDialog |
| `NumberItemLayoutDialogView` | 2 | 150.0 | 150.0 | 100.0–200.0 | 100.0–200.0 | (0.0, 1.0)→(0.0, 1.0) | KeyboardMouseNumberItemLayoutDialogView；TouchNumberItemLayoutDialogView |
| `RealmUiView` | 2 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | KeyboardMouseRealmUI；TouchRealmUI |
| `RealmHudActiveView` | 2 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | KeyboardMouseRealmUI；TouchRealmUI |
| `RealmInfoView` | 2 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | RealmInfo；RealmInfo |
| `RealmZoomView` | 2 | 318.0 | 239.4 | 115.2–520.8 | 76.4–402.5 | (0.0, 0.5)→(0.0, 0.5) | RealmZoomPanel；ZoomPanel |
| `RealmSectorNameUiView` | 2 | 339.1 | 104.4 | 300.7–377.4 | 67.2–141.6 | (0.5, 1.0)→(0.5, 1.0) | InfoDistrict；InfoDistrict |
| `RealmMarkerSelectionView` | 2 | 0.0 | 0.0 | 0.0–0.0 | 0.0–0.0 | (0.5, 0.5)→(0.5, 0.5) | RealmLocationMarkerView；RealmHomeMarkerView |
| `RealmMarkerAttentionView` | 2 | 0.0 | 0.0 | 0.0–0.0 | 0.0–0.0 | (0.5, 0.5)→(0.5, 0.5) | RealmLocationMarkerView；RealmHomeMarkerView |
| `TopRealmUiView` | 2 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | KeyboardMouseTopRealmUI；TouchTopRealmUI |
| `TopRealmHudActiveView` | 2 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | KeyboardMouseTopRealmUI；TouchTopRealmUI |
| `RealmSectorConquestNotificationView` | 2 | 1920.0 | 0.0 | 1920.0–1920.0 | 0.0–0.0 | (0.0, 1.0)→(1.0, 1.0) | HeadsDistrictNotificationView；HeadsDistrictNotificationView |
| `NewSettlementsUnlockedNotificationView` | 2 | 433.0 | 43.0 | 433.0–433.0 | 43.0–43.0 | (0.5, 1.0)→(0.5, 1.0) | KeyboardMouseNewSettlementNotification；TouchNewSettlementsNotification |
| `RealmInfoPanelDialogView` | 2 | 578.0 | 857.5 | 412.0–744.0 | 635.0–1080.0 | (1.0, 0.0)→(1.0, 1.0) | TouchRealmInfoPanelGlobalMap；KeyboardMouseRealmInfoPanelGlobalMap |
| `RealmInfoTitleView` | 2 | 578.0 | 141.0 | 412.0–744.0 | 92.0–190.0 | (0.0, 1.0)→(0.0, 1.0) | Header；Header |
| `RealmInfoPopulationView` | 2 | 433.7 | 25.8 | 285.8–581.5 | 21.6–30.0 | (1.0, 0.0)→(1.0, 0.0) | Population；Population |
| `RealmInfoPartyBonusView` | 2 | 180.0 | 88.1 | 0.0–360.0 | 0.0–176.3 | (0.0, 0.0)→(0.0, 0.0) | HardModePanel；HardMode |
| `RealmInfoSettlementOwnerView` | 2 | 536.0 | 86.0 | 412.0–660.0 | 50.0–122.0 | (0.0, 1.0)→(0.0, 1.0) | ContainerOwner；OwnerPanel |
| `RealmInfoProtectView` | 2 | 206.0 | 25.0 | 0.0–412.0 | 0.0–50.0 | (0.0, 0.0)→(0.0, 0.0) | ClanPanel；ClanPanel |
| `RealmInfoTwoButtonsEnterView` | 2 | 536.0 | 90.0 | 412.0–660.0 | 80.0–100.0 | (0.0, 1.0)→(0.0, 1.0) | TwoButtonsEnter；TwoButtonsEnter |
| `BuySettlementView` | 2 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | KeyboardMouseBuySettlementDialog；TouchBuySettlementDialog |
| `RealmEntryView` | 2 | 1558.0 | 83.0 | 1196.0–1920.0 | 72.0–94.0 | (0.0, 0.5)→(1.0, 0.5) | TouchServerPanel；KeyboardMouseServerPanel |
| `RealmScheduleTooltipView` | 2 | 272.0 | 0.0 | 272.0–272.0 | 0.0–0.0 | (0.0, 1.0)→(0.0, 1.0) | KeyboardMouseServerScheduleTooltip；TouchServerScheduleTooltip |
| `SwitchRealmFriendsTooltipView` | 2 | 272.0 | 0.0 | 272.0–272.0 | 0.0–0.0 | (0.0, 1.0)→(0.0, 1.0) | KeyboardMouseFriendsViewAllTooltip；KeyboardMouseFriendsViewAllTooltip |
| `CharacterCustomizationDialogView` | 2 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | KeyboardCharacterCustomizationDialog；TouchCharacterCustomizationDialog |
| `MainMenuDialogView` | 2 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | TouchMainMenu；KeyboardMouseMainMenu |
| `EditNicknameView` | 2 | 382.5 | 63.0 | 255.7–509.4 | 46.0–80.0 | (0.0, 1.0)→(0.0, 1.0) | EditNickname；EditNickname |
| `MainMenuBattlePassWidgetView` | 2 | 480.0 | 256.0 | 480.0–480.0 | 256.0–256.0 | (1.0, 1.0)→(1.0, 1.0) | KeyboardMouseMainMenuBattlePassWidget；KeyboardMouseMainMenuBattlePassWidget |
| `FutureUpdatesDialogView` | 2 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | TouchFutureUpdatesDialog；KeyboardMouseFutureUpdatesDialog |
| `FutureUpdatesPanelView` | 2 | 288.0 | 608.0 | 288.0–288.0 | 608.0–608.0 | (0.0, 0.0)→(0.0, 0.0) | TouchFutureUpdatesPanel；KeyboardMouseFutureUpdatesPanel |
| `CinematicBarsView` | 2 | 0.0 | 0.0 | 0.0–0.0 | 0.0–0.0 | (0.0, 0.0)→(0.0, 0.0) | CinematicBars；CinematicBars |
| `StateTextMeshPro` | 2 | 496.5 | 26.0 | 382.0–610.9 | 26.0–26.0 | (0.0, 0.0)→(1.0, 1.0) | Text；Text (1) |
| `TouchPartyManagerDialogView` | 1 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | TouchPartyManagerDialog |
| `KeyboardUiView` | 1 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | KeyboardMouseBattleUi |
| `KeyboardMouseHudActiveView` | 1 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | KeyboardMouseBattleUi |
| `CanvasGraphicsRaycasterView` | 1 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | BuffCanvas |
| `KeyboardUseView` | 1 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | UseUiView |
| `KeyboardMouseBecomeRobberPanelView` | 1 | 211.8 | 36.0 | 211.8–211.8 | 36.0–36.0 | (0.5, 0.5)→(0.5, 0.5) | BtMask |
| `TargetHintMarkerView` | 1 | 33.0 | 33.0 | 33.0–33.0 | 33.0–33.0 | (0.5, 0.5)→(0.5, 0.5) | TargetHint |
| `TouchLaptopDialogView` | 1 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | TouchLaptopDialog |
| `TouchCopSalaryDialogView` | 1 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | TouchCopSalaryDialog |
| `TouchInventoryDialogView` | 1 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | TouchInventoryDialog |
| `TouchClanBattleDialogView` | 1 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | TouchClanBattleDialog |
| `SpectatorMarkerView` | 1 | 40.0 | 40.0 | 40.0–40.0 | 40.0–40.0 | (0.5, 0.5)→(0.5, 0.5) | SpectatorMarkerView |
| `SpectatorIconMarkerView` | 1 | 40.0 | 40.0 | 40.0–40.0 | 40.0–40.0 | (0.5, 0.5)→(0.5, 0.5) | IconMarker |
| `SpectatorProgressMarkerView` | 1 | 40.0 | 40.0 | 40.0–40.0 | 40.0–40.0 | (0.0, 0.0)→(1.0, 1.0) | ProgressMarker |
| `GrenadeMarkerView` | 1 | 40.0 | 40.0 | 40.0–40.0 | 40.0–40.0 | (0.5, 0.5)→(0.5, 0.5) | GrenadeMarkerView |
| `KeyboardMousePartyManagerDialogView` | 1 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | KeyboardMousePartyManagerDialog |
| `TimerMarker3DView` | 1 | 70.0 | 29.0 | 70.0–70.0 | 29.0–29.0 | (0.5, 0.5)→(0.5, 0.5) | TimerMarker3DView |
| `TransformMarker3DViewComponent` | 1 | 70.0 | 29.0 | 70.0–70.0 | 29.0–29.0 | (0.5, 0.5)→(0.5, 0.5) | TimerMarker3DView |
| `AlphaMarker3DViewComponent` | 1 | 70.0 | 29.0 | 70.0–70.0 | 29.0–29.0 | (0.5, 0.5)→(0.5, 0.5) | TimerMarker3DView |
| `ImageIconMarker3DViewComponent` | 1 | 70.0 | 29.0 | 70.0–70.0 | 29.0–29.0 | (0.5, 0.5)→(0.5, 0.5) | TimerMarker3DView |
| `KeyboardMouseTrunkDialogView` | 1 | 0.0 | 1080.0 | 0.0–0.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | KeyboardMouseTrunkDialog |
| `KeyboardMousePlotLootDialogView` | 1 | 0.0 | 1080.0 | 0.0–0.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | KeyboardMousePlotLootDialog |
| `TouchUiView` | 1 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | TouchBattleUi |
| `TouchHudActiveView` | 1 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | TouchBattleUi |
| `TouchUseView` | 1 | 524.0 | 1080.0 | 524.0–524.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | TouchUseUiView |
| `HelicopterControlView` | 1 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | Helicopter |
| `TouchReloadButtonView` | 1 | 86.0 | 86.0 | 86.0–86.0 | 86.0–86.0 | (1.0, 0.0)→(1.0, 0.0) | btWeaponReload |
| `TouchVoiceChatButtonView` | 1 | 74.0 | 74.0 | 74.0–74.0 | 74.0–74.0 | (1.0, 1.0)→(1.0, 1.0) | btVoice |
| `CarControlView` | 1 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | Car |
| `TouchCarSirenButtonView` | 1 | 109.8 | 107.5 | 109.8–109.8 | 107.5–107.5 | (1.0, 0.0)→(1.0, 0.0) | btSiren |
| `TouchBecomeRobberPanelView` | 1 | 362.0 | 64.0 | 362.0–362.0 | 64.0–64.0 | (0.0, 0.0)→(1.0, 1.0) | BtMask |
| `QuestTouchGroupButton` | 1 | 244.0 | 46.0 | 244.0–244.0 | 46.0–46.0 | (0.0, 1.0)→(0.0, 1.0) | ButtonEvent |
| `ProgressMarkerView` | 1 | 0.0 | 0.0 | 0.0–0.0 | 0.0–0.0 | (0.5, 0.5)→(0.5, 0.5) | ProgressMarkerView |
| `KeyboardMouseInventoryDialogView` | 1 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | KeyboardMouseInventoryDialog |
| `TouchExternalInventoryDialogView` | 1 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | TouchExternalInventoryDialog |
| `TouchMemberPanelView` | 1 | 372.0 | 108.0 | 372.0–372.0 | 108.0–108.0 | (0.5, 0.0)→(0.5, 0.0) | TouchMemberPanelView |
| `TouchMapDialogView` | 1 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | TouchMapDialog |
| `KeyboardMouseCopSalaryDialogView` | 1 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | KeyboardMouseCopSalaryDialog |
| `KeyboardMouseLaptopDialogView` | 1 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | KeyboardMouseLaptopDialog |
| `KeyboardMouseMapDialogView` | 1 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | KeyboardMouseMapDialog |
| `KeyboardMouseVehicleHoodDialogView` | 1 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | KeyboardMouseVehicleHoodDialog |
| `BattleUiNoScaleView` | 1 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | BattleUiNoScale |
| `DebugNetStatsView` | 1 | 100.0 | 100.0 | 100.0–100.0 | 100.0–100.0 | (0.5, 0.5)→(0.5, 0.5) | NetStats |
| `CarStatsDebugView` | 1 | 410.0 | 400.0 | 410.0–410.0 | 400.0–400.0 | (0.0, 1.0)→(0.0, 1.0) | CarStats |
| `VehicleStatsDebugView` | 1 | 410.0 | 400.0 | 410.0–410.0 | 400.0–400.0 | (0.0, 1.0)→(0.0, 1.0) | VehicleStats |
| `HelicopterStatsDebugView` | 1 | 410.0 | 400.0 | 410.0–410.0 | 400.0–400.0 | (0.0, 1.0)→(0.0, 1.0) | HelicopterStats |
| `AimPointerView` | 1 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | AimCrossPointer |
| `AimImpactTween` | 1 | 156.0 | 156.0 | 156.0–156.0 | 156.0–156.0 | (0.5, 0.5)→(0.5, 0.5) | ImpactIndicator |
| `AimPointerImpactJitterView` | 1 | 156.0 | 156.0 | 156.0–156.0 | 156.0–156.0 | (0.5, 0.5)→(0.5, 0.5) | ImpactIndicator |
| `IndicatorTransformsView` | 1 | 156.0 | 156.0 | 156.0–156.0 | 156.0–156.0 | (0.5, 0.5)→(0.5, 0.5) | IndicatorLine |
| `AimSightsUiView` | 1 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | AimSightsMarker |
| `PopUpPresentationDialogView` | 1 | 40.0 | 40.0 | 40.0–40.0 | 40.0–40.0 | (0.0, 0.0)→(1.0, 1.0) | PresentationDialogView |
| `KeyboardClanBattleDialogView` | 1 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | KeyboardMouseClanBattleDialog |
| `TouchVehicleHoodDialogView` | 1 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | TouchVehicleHoodDialog |
| `KeyboardEmotionDialogView` | 1 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | KeyboardMouseEmotionDialog |
| `CapturePointMarkerView` | 1 | 0.0 | 0.0 | 0.0–0.0 | 0.0–0.0 | (0.5, 0.5)→(0.5, 0.5) | MarkerCapturePoint |
| `KeyboardPlayerContextMenuView` | 1 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | KeyboardMousePlayerContextMenu |
| `KeyboardExternalInventoryDialogView` | 1 | 1404.0 | 1080.0 | 1404.0–1404.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | KeyboardMouseExternalInventoryDialog |
| `InventoryCellsRevealView` | 1 | 62.0 | 62.0 | 62.0–62.0 | 62.0–62.0 | (0.0, 1.0)→(0.0, 1.0) | InventoryCellsReveal |
| `InventoryItemScanFxView` | 1 | 62.0 | 62.0 | 62.0–62.0 | 62.0–62.0 | (0.0, 1.0)→(0.0, 1.0) | InventoryCellsReveal |
| `InventoryItemIconRevealFxView` | 1 | 62.0 | 62.0 | 62.0–62.0 | 62.0–62.0 | (0.0, 1.0)→(0.0, 1.0) | InventoryCellsReveal |
| `ProceduralFrame` | 1 | 62.0 | 62.0 | 62.0–62.0 | 62.0–62.0 | (0.0, 0.0)→(1.0, 1.0) | ScanFrame |
| `PartyFriendLineView` | 1 | 416.0 | 54.0 | 416.0–416.0 | 54.0–54.0 | (0.0, 0.0)→(0.0, 0.0) | KeyboardMousePartyFriendLine |
| `DamageDirectionView` | 1 | 318.0 | 92.0 | 318.0–318.0 | 92.0–92.0 | (0.5, 0.5)→(0.5, 0.5) | DamageDirection |
| `TouchEmotionDialogView` | 1 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | TouchEmotionDialog |
| `TouchTrunkDialogView` | 1 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | TouchTrunkDialog |
| `KeyboardMemberPanelView` | 1 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | KeyboardMemberPanelView |
| `TouchPlayerContextMenuView` | 1 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | TouchPlayerContextMenu |
| `TouchPlotLootDialogView` | 1 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | TouchPlotLootDialog |
| `ClanDialogView` | 1 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | TouchClanDialog |
| `TouchSettingsOtherTabView` | 1 | 100.0 | 100.0 | 100.0–100.0 | 100.0–100.0 | (0.0, 1.0)→(0.0, 1.0) | TouchSettingsOtherTab |
| `KeyboardMouseClanRankDialogView` | 1 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | KeybordMouseClanRanksDialog |
| `SkinCenterSetPackView` | 1 | 48.0 | 48.0 | 48.0–48.0 | 48.0–48.0 | (0.0, 0.0)→(0.0, 0.0) | KeyboardMouseSetPacks |
| `KeyboardMouseSettingsSocialTabView` | 1 | 1137.0 | 1032.0 | 1137.0–1137.0 | 1032.0–1032.0 | (0.0, 1.0)→(0.0, 1.0) | KeyboardMouseSettingsSocialTab |
| `KeyboardMouseSettingsView` | 1 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | KeyboardMouseSettingsDialog |
| `KeyboardMouseSettingsGraphicsTabView` | 1 | 1137.0 | 1620.0 | 1137.0–1137.0 | 1620.0–1620.0 | (0.0, 1.0)→(0.0, 1.0) | GraphicOptionContainer |
| `KeyboardMouseSettingsControlsTabView` | 1 | 0.0 | 0.0 | 0.0–0.0 | 0.0–0.0 | (0.0, 0.0)→(0.0, 0.0) | KeyboardMouseSettingsControlsTab |
| `ControlBinderPanelView` | 1 | 1137.0 | 3884.0 | 1137.0–1137.0 | 3884.0–3884.0 | (0.0, 1.0)→(0.0, 1.0) | ControlBinderContainer |
| `TouchReputationDialogView` | 1 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | TouchReputationDialog |
| `KeyboardClanDialogView` | 1 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | KeyboardMouseClanDialog |
| `LogoScreenView` | 1 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | LogoScreen |
| `KeyboardSkinCenterDialogView` | 1 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | KeyboardSkinCenterDialog |
| `SkinCenterShopPacksView` | 1 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | KeyboardMouseShopPacksDialogView |
| `ClanCellEmblemView` | 1 | 128.0 | 128.0 | 128.0–128.0 | 128.0–128.0 | (0.0, 1.0)→(0.0, 1.0) | CellEmblem |
| `KeyboardMouseClanSearchDialogView` | 1 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | KeyboardMouseSearchClan |
| `TouchSettingsSoundTabView` | 1 | 1042.4 | 1064.0 | 1042.4–1042.4 | 1064.0–1064.0 | (0.0, 1.0)→(0.0, 1.0) | TouchSettingsSoundTab |
| `KeyboardSideMenuDialogView` | 1 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | KeyboardMouseSideMenu |
| `KeyboardMouseClanInvitePopupView` | 1 | 453.0 | 212.4 | 453.0–453.0 | 212.4–212.4 | (1.0, 1.0)→(1.0, 1.0) | KeyboardMouseClanInvitePopup |
| `KeyboardMouseReputationDialogView` | 1 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | KeyboardMouseReputationDialog |
| `TouchSettingsSocialTabView` | 1 | 1360.0 | 1498.0 | 1360.0–1360.0 | 1498.0–1498.0 | (0.0, 1.0)→(0.0, 1.0) | TouchSettingsSocialTab |
| `SkinCenterShopPackView` | 1 | 280.0 | 172.0 | 280.0–280.0 | 172.0–172.0 | (0.0, 0.0)→(0.0, 0.0) | KeyboardMouseShopPack |
| `KeyboardMouseClanSettingsDialogView` | 1 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | KeyboardMouseClanSettingsDialog |
| `TouchClanSettingsDialogView` | 1 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | TouchClanSettingsDialog |
| `KeyboardMouseSettingsSoundTabView` | 1 | 1137.0 | 924.0 | 1137.0–1137.0 | 924.0–924.0 | (0.0, 1.0)→(0.0, 1.0) | KeyboardMouseSettingsSoundTab |
| `TouchClanSearchDialogView` | 1 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | TouchSearchClan |
| `SkinCenterPackPreviewItemView` | 1 | 230.0 | 140.0 | 230.0–230.0 | 140.0–140.0 | (0.0, 1.0)→(0.0, 1.0) | KeyboardMousePackPreviewItemView |
| `TouchSkinCenterDialogView` | 1 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | TouchSkinCenterDialog |
| `TouchSettingsDialogView` | 1 | 1919.0 | 1080.0 | 1919.0–1919.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | TouchSettingsDialog |
| `TouchSettingsGraphicsTabView` | 1 | 876.0 | 1950.0 | 876.0–876.0 | 1950.0–1950.0 | (0.0, 1.0)→(0.0, 1.0) | GraphicOptionContainer |
| `KeyboardMouseSettingsOtherTabView` | 1 | 0.0 | 860.0 | 0.0–0.0 | 860.0–860.0 | (0.0, 0.0)→(0.0, 0.0) | KeyboardMouseSettingsOtherTab |
| `KeyboardRealmUiView` | 1 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | KeyboardMouseRealmUI |
| `TouchRealmUiView` | 1 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | TouchRealmUI |
| `RealmSectorMarkerView` | 1 | 64.0 | 75.0 | 64.0–64.0 | 75.0–75.0 | (0.5, 0.5)→(0.5, 0.5) | RealmSectorMarkerView |
| `RealmLocationMarkerView` | 1 | 0.0 | 0.0 | 0.0–0.0 | 0.0–0.0 | (0.5, 0.5)→(0.5, 0.5) | RealmLocationMarkerView |
| `ConfiscationPopupView` | 1 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | TouchConfiscationDialog |
| `RealmHomeMarkerView` | 1 | 0.0 | 0.0 | 0.0–0.0 | 0.0–0.0 | (0.5, 0.5)→(0.5, 0.5) | RealmHomeMarkerView |
| `RealmAdditionalMarkersView` | 1 | 0.0 | 0.0 | 0.0–0.0 | 0.0–0.0 | (0.5, 0.5)→(0.5, 0.5) | RealmAdditionalMarkersView |
| `KeyboardConfiscationPopupView` | 1 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | KeyboardMouseConfiscationDialog |
| `KeyboardSwitchRealmDialogView` | 1 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | KeyboardMouseSearchServer |
| `KeyboardCharacterCustomizationDialogView` | 1 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | KeyboardCharacterCustomizationDialog |
| `TouchCharacterCustomizationDialogView` | 1 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | TouchCharacterCustomizationDialog |
| `CarouselView` | 1 | 480.0 | 256.0 | 480.0–480.0 | 256.0–256.0 | (0.0, 1.0)→(0.0, 1.0) | KeyboardMouseMainMenuPacksWidget |
| `MainMenuShopPacksWidgetView` | 1 | 480.0 | 256.0 | 480.0–480.0 | 256.0–256.0 | (0.0, 1.0)→(0.0, 1.0) | KeyboardMouseMainMenuPacksWidget |
| `TouchSwitchRealmDialogView` | 1 | 1920.0 | 1080.0 | 1920.0–1920.0 | 1080.0–1080.0 | (0.0, 0.0)→(1.0, 1.0) | TouchSearchServer |
| `SwitchRealmFriendsView` | 1 | 222.0 | 48.0 | 222.0–222.0 | 48.0–48.0 | (0.0, 0.5)→(0.0, 0.5) | PortraitsContainer |
| `CanvasScalerView` | 1 | 0.0 | 0.0 | 0.0–0.0 | 0.0–0.0 | (0.0, 0.0)→(0.0, 0.0) | CustomizeBackgroundCanvas |
| `MeshFilter` | 1 | 0.0 | 0.0 | 0.0–0.0 | 0.0–0.0 | (0.0, 0.0)→(1.0, 1.0) | f_mask01_Lod3 |
| `Light` | 1 | 1350.0 | 1416.0 | 1350.0–1350.0 | 1416.0–1416.0 | (0.5, 0.0)→(0.5, 0.0) | key_light (1) |
| `UniversalAdditionalLightData` | 1 | 1350.0 | 1416.0 | 1350.0–1350.0 | 1416.0–1416.0 | (0.5, 0.0)→(0.5, 0.0) | key_light (1) |
| `AnimatedProgressTextView` | 1 | 1600.0 | 119.2 | 1600.0–1600.0 | 119.2–119.2 | (0.0, 0.0)→(1.0, 0.0) | Text (TMP) |
| `ServerShutdownNotificationView` | 1 | 410.0 | 38.0 | 410.0–410.0 | 38.0–38.0 | (0.5, 1.0)→(0.5, 1.0) | ServerShutdownNotificationView |

> `MonoBehaviour#<id>` 表示 MonoScript 不在 monoscripts 全表内（极少数运行时/插件脚本）。
