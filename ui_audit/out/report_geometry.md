# Rob Run UI 尺寸 / 屏幕范围报告

坐标系：Unity 约定，Y 轴向上。`rect` = `[x, y, w, h]`，单位 = Canvas 参考分辨率像素；
`pct` = `[x%, y%, w%, h%]` 相对 Canvas 根矩形（即该组件在屏幕中的百分比范围）。
锚点已全部解算为绝对矩形，可直接换算到任意分辨率。

## space-battle_assets_all（`space-battle_assets_all.bundle`，12.0 MB）

- Canvas：11；UI 根树：191；RectTransform 节点：20434
  - Canvas `DynamicInfoCanvas` renderMode=2 sortingOrder=0
  - Canvas `BaseTimerMarker3DView` renderMode=2 sortingOrder=0
  - Canvas `BaseTimerMarker3DView` renderMode=2 sortingOrder=0
  - Canvas `HealthCanvas` renderMode=2 sortingOrder=0
  - Canvas `WorldCanvas` renderMode=2 sortingOrder=0
  - Canvas `TouchMemberPanelView` renderMode=2 sortingOrder=0
  - Canvas `TouchStatisticsCanvas` renderMode=2 sortingOrder=0
  - Canvas `BuffCanvas` renderMode=2 sortingOrder=3
  - Canvas `DynamicInfoCanvas` renderMode=2 sortingOrder=0
  - Canvas `TimerMarker3DView` renderMode=2 sortingOrder=0
  - Canvas `BaseTimerMarker3DView` renderMode=2 sortingOrder=0

### space-battle_assets_all / -（根 `KeyboardMouseVendorTreeDialog`）

canvasSize=[20.0, 20.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `KeyboardMouseVendorTreeDialog` | CanvasRenderer,VendorTreeDialogView,MapView | [-10.0, -10.0, 40.0, 40.0] | [0.0, 0.0, 100.0, 100.0] | [20.0, 20.0] |
| 1 | `Vignette` | CanvasRenderer | [-1200.0, 0.0, 2420.0, 20.0] | [-2975.0, 25.0, 6050.0, 50.0] | [2380.0, -20.0] |
| 2 | `Line1` | CanvasRenderer,Image | [1310.0, 0.0, -90.0, 20.0] | [3300.0, 25.0, -225.0, 50.0] | [-1300.0, 0.0] |
| 2 | `Line2` | CanvasRenderer,Image | [-1200.0, 0.0, -90.0, 20.0] | [-2975.0, 25.0, -225.0, 50.0] | [-1300.0, 0.0] |
| 2 | `Grad2` | CanvasRenderer,Image | [-1310.0, 0.0, 360.0, 20.0] | [-3250.0, 25.0, 900.0, 50.0] | [360.0, 0.0] |
| 2 | `Grad2 (1)` | CanvasRenderer,Image | [1573.55, 0.0, 360.0, 20.0] | [3958.88, 25.0, 900.0, 50.0] | [360.0, 0.0] |
| 2 | `Image (1)` | CanvasRenderer,Image | [610.0, 0.0, 360.0, 20.0] | [1550.0, 25.0, 900.0, 50.0] | [360.0, 0.0] |
| 1 | `GameObject` | ContentSizeFitterWrap,LayoutElement,CanvasRenderer,GraphicsPalette | [-10.0, -10.0, 40.0, 40.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `KeyboardMouseVendorTree` | VendorTreeView | [-10.0, 0.0, 40.0, 20.0] | [0.0, 25.0, 100.0, 50.0] | [0.0, -20.0] |
| 1 | `Fon_Hint` | CanvasRenderer,GraphicsPalette,Image | [-10.0, -27.0, 40.0, 54.0] | [0.0, -42.5, 100.0, 135.0] | [0.0, 54.0] |
| 1 | `Image (2)` | CanvasRenderer,GraphicsPalette,Image | [-1200.0, -125.2, 2420.0, 168.89] | [-2975.0, -288.01, 6050.0, 422.23] | [2380.0, 168.89] |
| 1 | `GameObject (1)` | ContentSizeFitterWrap,LayoutElement,CanvasRenderer,GraphicsPalette | [0.0, -10.0, 20.0, 40.0] | [25.0, 0.0, 50.0, 100.0] | [-20.0, 0.0] |
| 2 | `TitleMain` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,StateGraphicColor | [38.0, -88.0, 1847.81, 79.0] | [120.0, -195.0, 4619.53, 197.5] | [1847.81, 79.0] |
| 2 | `HintsContainer` | CanvasRenderer,LayoutGroupElement | [-114.58, -5.74, 305.16, 32.41] | [-261.45, 10.64, 762.9, 81.02] | [305.16, 32.41] |
| 2 | `KeyboardMouseDirtyCashContainer` | MoneyView,StateGroup,StateRectTransform,LayoutGroupElement | [-107.43, -49.1, 89.43, 37.1] | [-243.58, -97.75, 223.58, 92.75] | [89.43, 37.1] |

### space-battle_assets_all / -（根 `TouchCargoExchangerDialog`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TouchCargoExchangerDialog` | CargoExchangerDialogView | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `BgButtonClose` | CanvasRenderer,GraphicsPalette,Image,Button | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `ModalDialog` | CanvasRenderer,GraphicsPalette,Image,UIBlurReceiver | [892.0, 240.0, 540.0, 600.0] | [46.46, 22.22, 28.12, 55.56] | [540.0, 600.0] |
| 2 | `Header` | CanvasRenderer,GraphicsPalette,Image | [892.0, 550.0, 540.0, 290.0] | [46.46, 50.93, 28.12, 26.85] | [0.0, 290.0] |
| 2 | `MoneyIncomePanel` | CanvasRenderer,GraphicsPalette,Image | [924.0, 370.0, 476.0, 154.0] | [48.12, 34.26, 24.79, 14.26] | [-64.0, 154.0] |
| 2 | `ButtonConfirm` | CanvasRenderer,GraphicsPalette,Image,Button | [924.0, 272.0, 476.0, 68.0] | [48.12, 25.19, 24.79, 6.3] | [-64.0, 68.0] |

### space-battle_assets_all / -（根 `TouchPartyManagerDialog`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TouchPartyManagerDialog` | CanvasGroup,TouchPartyManagerDialogView | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `Bg` | CanvasRenderer,GraphicsPalette,Image,PointerButtonView | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `ContentContainer` | CanvasRenderer,GraphicsPalette,Image,UIBlurReceiver | [998.0, 143.0, 724.0, 794.0] | [51.98, 13.24, 37.71, 73.52] | [724.0, 794.0] |
| 2 | `HeaderPanel` | CanvasRenderer,GraphicsPalette,Image | [998.0, 645.0, 724.0, 292.0] | [51.98, 59.72, 37.71, 27.04] | [0.0, 292.0] |
| 2 | `Decor` | CanvasRenderer,GraphicsPalette,Image | [998.0, 937.0, 724.0, 6.0] | [51.98, 86.76, 37.71, 0.56] | [0.0, 6.0] |
| 2 | `MembersCount` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [1030.0, 583.0, 114.0, 30.0] | [53.65, 53.98, 5.94, 2.78] | [114.0, 30.0] |
| 2 | `PlayersPanel` | VerticalLayoutGroupWrap | [1030.0, 268.0, 660.0, 300.0] | [53.65, 24.81, 34.38, 27.78] | [-64.0, 300.0] |
| 2 | `BottomPanel` | CanvasRenderer,GraphicsPalette,Image | [998.0, 143.0, 724.0, 110.0] | [51.98, 13.24, 37.71, 10.19] | [0.0, 110.0] |
| 1 | `TouchContextualMenu` | VerticalLayoutGroup,ContentSizeFitter,ContextMenuView | [582.0, 466.0, 434.0, 0.0] | [30.31, 43.15, 22.6, 0.0] | [434.0, 0.0] |
| 2 | `Shadow` | CanvasRenderer,GraphicsPalette,Image,LayoutElement | [579.3, 463.0, 439.4, 5.7] | [30.17, 42.87, 22.89, 0.53] | [5.4, 5.7] |
| 2 | `Board` | CanvasRenderer,GraphicsPalette,Image,LayoutElement | [574.0, 458.0, 450.0, 16.0] | [29.9, 42.41, 23.44, 1.48] | [16.0, 16.0] |
| 2 | `BG` | CanvasRenderer,GraphicsPalette,Image,LayoutElement | [582.0, 466.0, 434.0, 0.0] | [30.31, 43.15, 22.6, 0.0] | [0.0, 0.0] |
| 2 | `Nickname` | - | [582.0, 438.0, 0.0, 56.0] | [30.31, 40.56, 0.0, 5.19] | [0.0, 56.0] |
| 2 | `MakeALeaderButton` | CanvasRenderer,GraphicsPalette,Image,Button | [582.0, 426.0, 0.0, 80.0] | [30.31, 39.44, 0.0, 7.41] | [0.0, 80.0] |
| 2 | `KickOutButton` | CanvasRenderer,GraphicsPalette,Image,Button | [582.0, 426.0, 0.0, 80.0] | [30.31, 39.44, 0.0, 7.41] | [0.0, 80.0] |
| 2 | `InviteToClanButton` | CanvasRenderer,GraphicsPalette,Image,Button | [596.0, 184.0, 406.0, 80.0] | [31.04, 17.04, 21.15, 7.41] | [406.0, 80.0] |
| 2 | `ADD_ButtonWithTimer` | CanvasRenderer,GraphicsPalette,Image,Button | [582.0, 426.0, 0.0, 80.0] | [30.31, 39.44, 0.0, 7.41] | [0.0, 80.0] |
| 2 | `Whisper` | CanvasRenderer,GraphicsPalette,Image,Button | [596.0, 184.0, 406.0, 80.0] | [31.04, 17.04, 21.15, 7.41] | [406.0, 80.0] |
| 2 | `AddToBlackList` | CanvasRenderer,GraphicsPalette,Image,Button | [596.0, 184.0, 406.0, 80.0] | [31.04, 17.04, 21.15, 7.41] | [406.0, 80.0] |
| 2 | `RemoveFromBlackList` | CanvasRenderer,GraphicsPalette,Image,Button | [596.0, 184.0, 406.0, 80.0] | [31.04, 17.04, 21.15, 7.41] | [406.0, 80.0] |

### space-battle_assets_all / -（根 `KeyboardMouseBattleUi`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `KeyboardMouseBattleUi` | KeyboardUiView,KeyboardMouseHudActiveView,StateGroup,StateGroup | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `mainBattleUi` | - | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `DamageVignette` | CanvasRenderer,Image,VignetteView,VignetteBloodView | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `HUD` | CanvasRenderer,GraphicsPalette,Image,ContentSizeFitterWrap | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `SkipIntroHintText` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [1620.0, 142.0, 200.0, 36.0] | [84.38, 13.15, 10.42, 3.33] | [200.0, 36.0] |
| 2 | `LocationNameContainer` | LocationNameView,Animation | [560.0, 146.0, 800.0, 80.0] | [29.17, 13.52, 41.67, 7.41] | [800.0, 80.0] |
| 2 | `LocationNameIntroContainer` | LocationNameView,Animation | [560.0, 146.0, 800.0, 80.0] | [29.17, 13.52, 41.67, 7.41] | [800.0, 80.0] |
| 1 | `CinematicFade` | CanvasRenderer,Image | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |

### space-battle_assets_all / -（根 `KeyboardMouseSoundMarker`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `KeyboardMouseSoundMarker` | CanvasRenderer,CanvasGroup,SoundMarkerView,MarkerView | [960.0, 540.0, 0.0, 0.0] | - | [0.0, 0.0] |
| 1 | `Content` | - | [960.0, 540.0, 0.0, 0.0] | - | [0.0, 0.0] |
| 2 | `Arrow` | CanvasGroup | [897.5, 525.0, 125.0, 30.0] | - | [125.0, 30.0] |
| 2 | `Background` | CanvasRenderer,Image,GraphicsPalette | [944.0, 524.0, 32.0, 32.0] | - | [32.0, 32.0] |
| 2 | `Icon` | CanvasRenderer,GraphicsPalette,Image | [944.0, 524.0, 32.0, 32.0] | - | [32.0, 32.0] |

### space-battle_assets_all / -（根 `TouchVendorTreeBusEdge`）

canvasSize=[1920.0, 60.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TouchVendorTreeBusEdge` | LayoutElement,StateGroup,VendorTreeBusEdgeView | [1920.0, 60.0, 0.0, 60.0] | - | [0.0, 60.0] |
| 1 | `Line` | CanvasRenderer,GraphicsPalette,Image,StateGraphicColor | [1917.0, 60.0, 6.0, 40.0] | - | [6.0, 40.0] |
| 1 | `Bus` | CanvasRenderer,GraphicsPalette,Image,StateGraphicColor | [1919.0, 97.0, 2.0, 6.0] | - | [2.0, 6.0] |

### space-battle_assets_all / -（根 `KeyboardMouseInventoryItemCumulative`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `KeyboardMouseInventoryItemCumulative` | CanvasRenderer,InventoryItemCumulativeView,StateGroup | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `ProgressBar` | StateGameObject | [0.0, 7.0, 1920.0, 6.0] | [0.0, 0.65, 100.0, 0.56] | [0.0, 6.0] |
| 2 | `Bg` | CanvasRenderer,GraphicsPalette,Image | [6.0, 7.0, 1908.0, 6.0] | [0.31, 0.65, 99.38, 0.56] | [-12.0, 0.0] |
| 2 | `Image` | CanvasRenderer,GraphicsPalette,Image | [7.0, 8.0, 1906.0, 4.0] | [0.36, 0.74, 99.27, 0.37] | [-14.0, -2.0] |
| 2 | `Image_2` | CanvasRenderer,GraphicsPalette,SlicedFilledImage | [7.0, 8.0, 1906.0, 4.0] | [0.36, 0.74, 99.27, 0.37] | [-14.0, -2.0] |

### space-battle_assets_all / -（根 `TouchClanSimpleEvent`）

canvasSize=[632.0, 97.23999786376953] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TouchClanSimpleEvent` | CanvasRenderer,GraphicsPalette,Image,ClanLogSimpleLineView | [-316.0, -1080.0, 632.0, 97.24] | [0.0, 0.0, 100.0, 100.0] | [632.0, 97.24] |
| 1 | `Date` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,DateView | [-344.52, -1061.06, 57.05, 50.0] | [-4.51, 19.48, 9.03, 51.42] | [57.05, 50.0] |
| 1 | `SimpleNewsContentGroup` | LayoutGroupElement | [-266.0, -1080.0, 582.0, 97.24] | [7.91, 0.0, 92.09, 100.0] | [582.0, 97.24] |
| 2 | `Bg` | CanvasRenderer,GraphicsPalette,Image,LayoutElement | [-266.0, -1080.0, 582.0, 97.24] | [7.91, 0.0, 92.09, 100.0] | [0.0, 0.0] |
| 2 | `Title` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,StateGameObject | [-251.0, -1031.18, 552.0, 38.42] | [10.28, 50.21, 87.34, 39.51] | [552.0, 38.42] |
| 2 | `Text` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,StateGameObject | [-251.0, -1070.0, 552.0, 32.82] | [10.28, 10.28, 87.34, 33.75] | [552.0, 32.82] |

### space-battle_assets_all / -（根 `TouchMoneyLaundering`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TouchMoneyLaundering` | MoneyLaunderingDialogView | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `ContentPanel` | StateGameObject,StateGroup,StateRectTransform | [206.1, 130.0, 604.0, 880.6] | [10.73, 12.04, 31.46, 81.54] | [604.0, 880.6] |
| 2 | `InventoryBlurBackground` | CanvasRenderer,GraphicsPalette,Image,UIBlurReceiver | [206.1, 130.0, 604.0, 880.6] | [10.73, 12.04, 31.46, 81.54] | [0.0, 0.0] |
| 2 | `TouchInventoryDialogHeader` | CanvasRenderer,InventoryDialogHeaderView,HorizontalLayoutGroupWrap | [206.1, 924.6, 604.0, 86.0] | [10.73, 85.61, 31.46, 7.96] | [0.0, 86.0] |
| 2 | `TouchInventoryDialogAccountFooter` | CanvasRenderer,GraphicsPalette,Image,StateGameObject | [206.1, 129.6, 604.0, 60.0] | [10.73, 12.0, 31.46, 5.56] | [604.0, 60.0] |
| 2 | `SectionsPanel` | - | [222.1, 835.6, 552.0, 90.0] | [11.57, 77.37, 28.75, 8.33] | [552.0, 90.0] |
| 2 | `DirtyMoneyPanel` | StateGroup | [228.1, 676.6, 560.0, 160.0] | [11.88, 62.65, 29.17, 14.81] | [560.0, 160.0] |
| 2 | `DescriptionTxt` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [226.1, 519.9, 288.0, 40.0] | [11.78, 48.14, 15.0, 3.7] | [288.0, 40.0] |
| 2 | `CashWithdrawPanel` | StateGameObject | [228.1, 310.6, 560.0, 200.0] | [11.88, 28.76, 29.17, 18.52] | [560.0, 200.0] |
| 2 | `CashLaundryPanel` | StateGameObject,StateGroup | [206.1, 129.6, 604.0, 546.6] | [10.73, 12.0, 31.46, 50.61] | [604.0, 546.6] |

### space-battle_assets_all / -（根 `TimerExit`）

canvasSize=[665.8900146484375, 31.416200637817383] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TimerExit` | CanvasRenderer,DeferredAlarmView,TweenGroup,TweenGroup | [0.0, -180.0, 665.89, 31.42] | [0.0, 0.0, 100.0, 100.0] | [665.89, 31.42] |
| 1 | `Notification` | CanvasGroup,LayoutGroupElement,PositionTweenAnimation,AlphaCanvasGroupTweenAnimation | [196.47, -179.7, 272.95, 31.12] | [29.5, 0.94, 40.99, 99.06] | [272.95, 31.12] |
| 2 | `Bg` | CanvasRenderer,GraphicsPalette,Image,LayoutElement | [196.47, -179.7, 272.95, 31.12] | [29.5, 0.94, 40.99, 99.06] | [0.0, 0.0] |
| 2 | `Icon` | CanvasRenderer,GraphicsPalette,Image,LayoutElement | [208.47, -173.14, 18.0, 18.0] | [31.31, 21.82, 2.7, 57.3] | [18.0, 18.0] |
| 2 | `Text (TMP) (1)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [238.47, -177.7, 166.95, 27.12] | [35.81, 7.31, 25.07, 86.32] | [166.95, 27.12] |
| 2 | `Text (TMP)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [397.42, -191.26, 40.0, 27.12] | [59.68, -35.85, 6.01, 86.32] | [40.0, 27.12] |

### space-battle_assets_all / -（根 `TouchBarterDialog`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TouchBarterDialog` | CanvasRenderer,BarterDialogView | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `Bg` | CanvasRenderer,GraphicsPalette,Image,Button | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `ExchangeItem` | CanvasRenderer,GraphicsPalette,Image,UIBlurReceiver | [1020.0, 0.0, 780.0, 1080.0] | [53.12, 0.0, 40.62, 100.0] | [780.0, 0.0] |
| 2 | `Header` | CanvasRenderer,GraphicsPalette,Image | [1020.0, 931.0, 780.0, 149.0] | [53.12, 86.2, 40.62, 13.8] | [0.0, 149.0] |
| 2 | `Scroll View` | CanvasRenderer,GraphicsPalette,Image,NoWheelScrollRect | [1060.0, 160.32, 700.0, 729.68] | [55.21, 14.84, 36.46, 67.56] | [-80.0, -350.32] |
| 2 | `BottomPanel` | CanvasRenderer,GraphicsPalette,Image | [1020.0, 0.0, 780.0, 160.32] | [53.12, 0.0, 40.62, 14.84] | [0.0, 160.32] |

### space-battle_assets_all / -（根 `TouchRestrictedShadow`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TouchRestrictedShadow` | CanvasRenderer,GraphicsPalette,Image | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |

### space-battle_assets_all / -（根 `TouchVendorTreeItem`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TouchVendorTreeItem` | VendorTreeItemView,StateGroup,StateGroup | [960.0, 540.0, 0.0, 0.0] | - | [0.0, 0.0] |
| 1 | `Container` | CanvasRenderer,Image,ClickButtonView,PointerButtonView | [910.0, 490.0, 100.0, 100.0] | - | [100.0, 100.0] |
| 2 | `Bg` | CanvasRenderer,GraphicsPalette,Image,StateGraphicColor | [910.0, 490.0, 100.0, 100.0] | - | [100.0, 100.0] |
| 2 | `TouchInventoryItemIcon` | CanvasRenderer,InventoryIconView,RectMask2D,StateBehaviour | [910.0, 490.0, 100.0, 100.0] | - | [100.0, 100.0] |
| 2 | `TermImprisonment` | StateGameObject | [910.0, 490.0, 100.0, 100.0] | - | [0.0, 0.0] |
| 2 | `AvailableGlow` | CanvasRenderer,GraphicsPalette,Image,StateGameObject | [903.0, 483.0, 114.0, 114.0] | - | [14.0, 14.0] |
| 2 | `Highligted` | CanvasRenderer,GraphicsPalette,Image | [903.0, 483.0, 114.0, 114.0] | - | [14.0, 14.0] |
| 2 | `Glow` | CanvasRenderer,GraphicsPalette,Image,InventorySlotGlowView | [903.0, 483.0, 114.0, 114.0] | - | [14.0, 14.0] |
| 2 | `Tier` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [917.0, 563.0, 86.0, 23.0] | - | [-14.0, 23.0] |
| 2 | `NotificationNew` | NewContentIndicatorView,StateGroup | [957.0, 537.0, 60.0, 60.0] | - | [60.0, 60.0] |
| 2 | `ADD_EffectButtonPointer` | HighlightAnimationView,Animation,LayoutElementWrap | [910.0, 490.0, 100.0, 100.0] | - | [0.0, 0.0] |

### space-battle_assets_all / -（根 `TouchInventoryDropMessageView`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TouchInventoryDropMessageView` | CanvasRenderer,GraphicsPalette,Image,InventoryDropMessageView | [0.0, 0.0, 1918.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [-2.0, 0.0] |
| 1 | `Text (TMP) (1)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [0.0, 0.0, 1918.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |

### space-battle_assets_all / -（根 `KeyboardMouseTopBattleUI`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `KeyboardMouseTopBattleUI` | TopBattleUIView,TopHudActivateView | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `TopDamageVignette` | CanvasRenderer,Image,VignetteView | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `GlobalNotifications` | - | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `GlobalNotificationView` | Animation,GlobalNotificationView,ClickButtonView,Button | [0.0, 806.0, 1920.0, 64.0] | [0.0, 74.63, 100.0, 5.93] | [0.0, 64.0] |
| 2 | `NotificationResultGvG` | ClanBattleResultNotificationView,StateGroup | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `CountdownNotificationView` | CountdownNotificationView,TweenGroup | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `StartGvGNotificationView` | Animation,ClanShowdownNotificationView | [0.0, 870.0, 1920.0, 0.0] | [0.0, 80.56, 100.0, 0.0] | [0.0, 0.0] |
| 2 | `GlobalNotificationGvG` | Animation,AppointmentNotificationView | [960.0, 806.0, 0.0, 64.0] | [50.0, 74.63, 0.0, 5.93] | [0.0, 64.0] |
| 2 | `EventNotificationView` | Animation,LocationEventNotificationView | [0.0, 870.0, 1920.0, 0.0] | [0.0, 80.56, 100.0, 0.0] | [0.0, 0.0] |
| 2 | `SignalingtNotification` | Animation,ClanShowdownNotificationView,PlotAlarmNotificationView,StateGroup | [0.0, 870.0, 1920.0, 0.0] | [0.0, 80.56, 100.0, 0.0] | [0.0, 0.0] |
| 2 | `EvictedNotification` | Animation,EvictedAlarmNotificationView | [0.0, 870.0, 1920.0, 0.0] | [0.0, 80.56, 100.0, 0.0] | [0.0, 0.0] |
| 2 | `CollectTaxesNotification` | CanvasRenderer,TaxPointGlobalNotificationView,TweenGroup,TweenGroup | [0.0, 866.0, 1920.0, 64.0] | [0.0, 80.19, 100.0, 5.93] | [0.0, 64.0] |
| 2 | `CollectProtectionFeeNotification` | CanvasRenderer,TaxPointGlobalNotificationView,TweenGroup,TweenGroup | [730.0, 866.0, 460.0, 64.0] | [38.02, 80.19, 23.96, 5.93] | [460.0, 64.0] |
| 2 | `ConfiscationNotificationView` | Animation,ConfiscationNotificationView | [0.0, 870.0, 1920.0, 0.0] | [0.0, 80.56, 100.0, 0.0] | [0.0, 0.0] |
| 2 | `RouletteNotificationNumber` | Animation,WinnerNumberNotificationView | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `NotificationRouletteWinners` | Animation,WinnersNotificationView | [0.0, 870.0, 1920.0, 0.0] | [0.0, 80.56, 100.0, 0.0] | [0.0, 0.0] |
| 2 | `NotificationNumberConfiscation` | CountdownNotificationView,TweenGroup | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `NotificationTextConfiscation` | Animation,ConfiscationFinalMessageView | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `InputHoldView` | CanvasRenderer,GlobalInputHoldView | [910.0, 490.0, 100.0, 100.0] | [47.4, 45.37, 5.21, 9.26] | [100.0, 100.0] |
| 2 | `UnlockProgressContainer` | CanvasRenderer,GraphicsPalette,Image | [925.0, 505.0, 70.0, 70.0] | [48.18, 46.76, 3.65, 6.48] | [-30.0, -30.0] |

### space-battle_assets_all / -（根 `KeyboardMouseTattooUnlockDialog`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `KeyboardMouseTattooUnlockDialog` | CanvasRenderer,TattooUnlockDialogView | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `KeyboardMouseTattooAnimationDialog` | CanvasRenderer,TattooUnlockAnimationSubdialogView,Animation | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `Bg (1)` | CanvasRenderer,GraphicsPalette,Image | [1291.44, -80.0, 687.12, 1210.0] | [67.26, -7.41, 35.79, 112.04] | [687.12, 130.0] |
| 2 | `Fon_Hint` | CanvasRenderer,GraphicsPalette,Image | [-20.0, -27.0, 1940.0, 54.0] | [-1.04, -2.5, 101.04, 5.0] | [20.0, 54.0] |
| 2 | `Content` | CanvasRenderer,LayoutElement,GraphicsPalette,Image | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `BlackScreen` | Animation,BlackScreenView | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `Root` | CanvasRenderer,GraphicsPalette,Image | [0.0, -0.0, 1920.0, 1080.0] | [0.0, -0.0, 100.0, 100.0] | [0.0, 0.0] |

### space-battle_assets_all / -（根 `KeyboardMouseVendorTreeBusEdge`）

canvasSize=[1920.0, 60.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `KeyboardMouseVendorTreeBusEdge` | LayoutElement,VendorTreeEdgeView,StateGroup,VendorTreeBusEdgeView | [1920.0, 60.0, 0.0, 60.0] | - | [0.0, 60.0] |
| 1 | `Line` | CanvasRenderer,GraphicsPalette,Image,StateGraphicColor | [1917.0, 60.0, 6.0, 40.0] | - | [6.0, 40.0] |
| 1 | `Bar` | CanvasRenderer,GraphicsPalette,Image,StateGraphicColor | [1920.0, 97.0, 2.0, 6.0] | - | [2.0, 6.0] |

### space-battle_assets_all / -（根 `TargetHint`）

canvasSize=[33.0, 33.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TargetHint` | TargetHintMarkerView,StateGroup | [0.0, 0.0, 33.0, 33.0] | [0.0, 0.0, 100.0, 100.0] | [33.0, 33.0] |
| 1 | `Image` | CanvasRenderer,GraphicsPalette,Image,StateGroup | [0.0, 0.0, 33.0, 33.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |

### space-battle_assets_all / -（根 `TouchDragItemView`）

canvasSize=[100.0, 100.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TouchDragItemView` | CanvasRenderer,DragItemView,DraggableItemView | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0, 100.0, 100.0] | [100.0, 100.0] |
| 1 | `Icon` | CanvasRenderer,GraphicsPalette,ImageExtend | [-12.0, -12.0, 124.0, 124.0] | [-12.0, -12.0, 124.0, 124.0] | [124.0, 124.0] |

### space-battle_assets_all / -（根 `KeyboardMouseVendorTreeEdge`）

canvasSize=[80.0, 80.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `KeyboardMouseVendorTreeEdge` | LayoutElement,VendorTreeEdgeView | [0.0, 0.0, 80.0, 80.0] | [0.0, 0.0, 100.0, 100.0] | [80.0, 80.0] |
| 1 | `Line (2)` | CanvasRenderer,GraphicsPalette,Image,StateGraphicColor | [77.0, 40.0, 6.0, 40.0] | [96.25, 50.0, 7.5, 50.0] | [6.0, -40.0] |

### space-battle_assets_all / -（根 `KeyboardMouseResourceNotification`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `KeyboardMouseResourceNotification` | ResourceNotificationView,StateGroup,StateGroup,StateGroup | [960.0, 540.0, 0.0, 0.0] | - | [0.0, 0.0] |
| 1 | ` Container` | VerticalLayoutGroup,PositionTweenAnimation,CanvasGroup,AlphaCanvasGroupTweenAnimation | [910.0, 524.0, 345.1, 32.0] | - | [345.1, 32.0] |
| 2 | `NotificationResourceLoot` | - | [803.21, 508.0, 213.57, 32.0] | - | [213.57, 32.0] |

### space-battle_assets_all / -（根 `KeyboardMouseDeathScreen`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `KeyboardMouseDeathScreen` | DeathScreenView | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `Vignette` | CanvasRenderer | [-1200.0, 0.0, 4320.0, 1080.0] | [-62.5, 0.0, 225.0, 100.0] | [2400.0, 0.0] |
| 2 | `Line1` | CanvasRenderer,Image | [2260.0, 0.0, 860.0, 1080.0] | [117.71, 0.0, 44.79, 100.0] | [-1300.0, 0.0] |
| 2 | `Line2` | CanvasRenderer,Image | [-1200.0, 0.0, 860.0, 1080.0] | [-62.5, 0.0, 44.79, 100.0] | [-1300.0, 0.0] |
| 2 | `Grad2` | CanvasRenderer,Image | [-360.0, 0.0, 360.0, 1080.0] | [-18.75, 0.0, 18.75, 100.0] | [360.0, 0.0] |
| 2 | `Image (1)` | CanvasRenderer,Image | [1560.0, 0.0, 360.0, 1080.0] | [81.25, 0.0, 18.75, 100.0] | [360.0, 0.0] |
| 1 | `UIScreenShootGrayscale_BG` | CanvasRenderer,GraphicsPalette,RawImage,SceneTextureReceiver | [-10.0, -10.0, 1940.0, 1100.0] | [-0.52, -0.93, 101.04, 101.85] | [20.0, 20.0] |
| 1 | `UIBlur_BG` | CanvasRenderer,GraphicsPalette,Image,UIBlurReceiver | [-10.0, -10.0, 1940.0, 1100.0] | [-0.52, -0.93, 101.04, 101.85] | [20.0, 20.0] |
| 1 | `Root` | Animator,LayoutElement,ContentSizeFitterWrap | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `Container` | - | [737.5, 0.0, 445.0, 1080.0] | [38.41, 0.0, 23.18, 100.0] | [445.0, 0.0] |

### space-battle_assets_all / -（根 `TouchShelvingDialog`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TouchShelvingDialog` | CargoCollectionDialogView | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `ContentPanel` | - | [208.0, 182.0, 602.0, 828.0] | [10.83, 16.85, 31.35, 76.67] | [602.0, 828.0] |
| 2 | `InventoryBlurBackground` | CanvasRenderer,GraphicsPalette,Image,UIBlurReceiver | [208.0, 182.0, 602.0, 828.0] | [10.83, 16.85, 31.35, 76.67] | [0.0, 0.0] |
| 2 | `TouchInventoryDialogHeader` | CanvasRenderer,InventoryDialogHeaderView,HorizontalLayoutGroupWrap | [208.0, 924.0, 602.0, 86.0] | [10.83, 85.56, 31.35, 7.96] | [0.0, 86.0] |
| 2 | `TouchInventoryDialogFooter` | CanvasRenderer,GraphicsPalette,Image,TouchInventoryDialogFooterView | [208.0, 182.0, 602.0, 77.0] | [10.83, 16.85, 31.35, 7.13] | [0.0, 77.0] |
| 2 | `TouchTimerPanel` | StateGameObject | [545.52, 924.0, 234.48, 86.0] | [28.41, 85.56, 12.21, 7.96] | [234.48, 86.0] |
| 2 | `CargoCells` | CanvasRenderer,GraphicsPalette,Image,ScrollRect | [233.3, 278.0, 551.39, 644.0] | [12.15, 25.74, 28.72, 59.63] | [551.39, 644.0] |

### space-battle_assets_all / -（根 `TouchInventoryItemCount`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TouchInventoryItemCount` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,InventoryItemCountView | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |

### space-battle_assets_all / -（根 `TouchLaptopDialog`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TouchLaptopDialog` | CanvasRenderer,TouchLaptopDialogView,GraphicsPalette,Image | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `BgText` | - | [62.0, 545.0, 1332.0, 469.0] | [3.23, 50.46, 69.38, 43.43] | [-588.0, -611.0] |
| 2 | `White` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [73.7, 530.8, 1748.93, 600.0] | [3.84, 49.15, 91.09, 55.56] | [1748.93, 600.0] |
| 2 | `Stroke` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [1076.53, 188.5, 1748.93, 600.0] | [56.07, 17.45, 91.09, 55.56] | [1748.93, 600.0] |
| 1 | `ShopContainer` | - | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `AssortmentTitle` | CanvasRenderer,GraphicsPalette,Image | [256.0, 753.0, 735.0, 70.0] | [13.33, 69.72, 38.28, 6.48] | [735.0, 70.0] |
| 2 | `Inventory` | StateRectTransform | [257.0, 14.0, 840.0, 721.0] | [13.39, 1.3, 43.75, 66.76] | [840.0, 721.0] |
| 1 | `Decor` | CanvasRenderer,GraphicsPalette,Image | [277.49, 0.0, 1361.02, 1080.0] | [14.45, 0.0, 70.89, 100.0] | [-558.98, 0.0] |
| 1 | `TitleMain` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,StateGraphicColor | [133.7, 940.5, 1740.44, 94.1] | [6.96, 87.08, 90.65, 8.71] | [1740.44, 94.1] |
| 1 | `TopMenu` | HorizontalLayoutGroup,ScrollRect | [133.7, 826.3, 2191.69, 114.7] | [6.96, 76.51, 114.15, 10.62] | [2191.69, 114.7] |
| 2 | `Tab1` | CanvasRenderer,GraphicsPalette,Image,Animator | [133.7, 770.3, 317.0, 56.0] | [6.96, 71.32, 16.51, 5.19] | [317.0, 56.0] |
| 2 | `Tab2` | CanvasRenderer,GraphicsPalette,Image,Animator | [133.7, 770.3, 317.0, 56.0] | [6.96, 71.32, 16.51, 5.19] | [317.0, 56.0] |
| 2 | `Tab3` | CanvasRenderer,GraphicsPalette,Image,Animator | [133.7, 770.3, 317.0, 56.0] | [6.96, 71.32, 16.51, 5.19] | [317.0, 56.0] |
| 2 | `Tab4` | CanvasRenderer,GraphicsPalette,Image,Animator | [133.7, 770.3, 317.0, 56.0] | [6.96, 71.32, 16.51, 5.19] | [317.0, 56.0] |
| 2 | `Tab5` | CanvasRenderer,GraphicsPalette,Image,Animator | [133.7, 770.3, 317.0, 56.0] | [6.96, 71.32, 16.51, 5.19] | [317.0, 56.0] |
| 2 | `Tab6` | CanvasRenderer,GraphicsPalette,Image,Animator | [133.7, 770.3, 317.0, 56.0] | [6.96, 71.32, 16.51, 5.19] | [317.0, 56.0] |
| 1 | `InventoryContainer` | InventoryUiView | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `Inventory` | - | [735.0, 15.0, 551.0, 808.0] | [38.28, 1.39, 28.7, 74.81] | [551.0, 808.0] |
| 2 | `TouchEquipment` | - | [1319.0, 15.0, 337.0, 808.0] | [68.7, 1.39, 17.55, 74.81] | [337.0, 808.0] |
| 2 | `SlotDropInfo` | SlotDropInfoView,CanvasRenderer,GraphicsPalette,Image | [0.0, 980.0, 100.0, 100.0] | [0.0, 90.74, 5.21, 9.26] | [100.0, 100.0] |
| 1 | `ButtonClose` | CanvasRenderer,GraphicsPalette,Image,ClickButtonView | [1680.0, 928.0, 130.0, 120.0] | [87.5, 85.93, 6.77, 11.11] | [130.0, 120.0] |
| 2 | `Bg` | CanvasRenderer,GraphicsPalette,Image | [1703.0, 951.0, 94.0, 94.0] | [88.7, 88.06, 4.9, 8.7] | [94.0, 94.0] |
| 1 | `SideTabs` | SkinCenterContainerView,VerticalLayoutGroup | [133.7, 54.3, 92.0, 772.0] | [6.96, 5.03, 4.79, 71.48] | [92.0, -308.0] |
| 2 | `SideTab1` | CanvasRenderer,GraphicsPalette,Image,Animator | [133.7, -37.7, 92.0, 92.0] | [6.96, -3.49, 4.79, 8.52] | [92.0, 92.0] |
| 2 | `SideTab1 (1)` | CanvasRenderer,GraphicsPalette,Image,Animator | [133.7, -37.7, 92.0, 92.0] | [6.96, -3.49, 4.79, 8.52] | [92.0, 92.0] |
| 2 | `SideTab1 (2)` | CanvasRenderer,GraphicsPalette,Image,Animator | [133.7, -37.7, 92.0, 92.0] | [6.96, -3.49, 4.79, 8.52] | [92.0, 92.0] |
| 2 | `SideTab1 (3)` | CanvasRenderer,GraphicsPalette,Image,Animator | [133.7, -37.7, 92.0, 92.0] | [6.96, -3.49, 4.79, 8.52] | [92.0, 92.0] |
| 1 | `TouchDirtyCashContaine` | MoneyView,StateGroup,StateRectTransform,LayoutGroupElement | [1497.35, 970.49, 182.65, 57.51] | [77.99, 89.86, 9.51, 5.32] | [182.65, 57.51] |
| 2 | `back` | CanvasRenderer,GraphicsPalette,Image,LayoutElementWrap | [1497.35, 970.49, 182.65, 57.51] | [77.99, 89.86, 9.51, 5.32] | [0.0, 0.0] |
| 2 | `CleanCashCount` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RebuildLayoutOnTextChange | [1515.35, 980.49, 121.46, 37.51] | [78.92, 90.79, 6.33, 3.47] | [121.46, 37.51] |
| 2 | `LoadingIcon` | LoadingView,StateGameObject,LayoutElement | [1515.35, 980.5, 100.0, 37.5] | [78.92, 90.79, 5.21, 3.47] | [100.0, 37.5] |
| 2 | `Parent` | LayoutElementWrap | [1665.0, 999.25, 0.0, 0.0] | [86.72, 92.52, 0.0, 0.0] | [0.0, 0.0] |

### space-battle_assets_all / -（根 `KeyboardMouseVendorTreeTooltipView`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `KeyboardMouseVendorTreeTooltipView` | VendorTreeTooltipView | [960.0, 540.0, 0.0, 0.0] | - | [0.0, 0.0] |
| 1 | `KeyboardMouseItemTooltip` | KeyboardMouseItemTooltipView,StateGroup | [960.0, 540.0, 0.0, 0.0] | - | [0.0, 0.0] |
| 2 | `DescriptionContainer` | CanvasRenderer,PointerButtonView,RectChangeListener,LayoutGroupElement | [749.0, -230.26, 422.0, 1540.52] | - | [422.0, 1540.52] |
| 2 | `KeyboardMouseContextualMenu` | VerticalLayoutGroup,ContentSizeFitter,ContextMenuView | [790.0, 115.0, 340.0, 850.0] | - | [340.0, 850.0] |

### space-battle_assets_all / -（根 `TouchTaxCollectionDialog`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TouchTaxCollectionDialog` | CanvasRenderer,TaxCollectionDialogView,StateGroup,StateGroup | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `Bg` | CanvasRenderer,GraphicsPalette,Image,Button | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `CollectTaxes` | CanvasRenderer,GraphicsPalette,Image,UIBlurReceiver | [1030.0, 174.0, 660.0, 732.0] | [53.65, 16.11, 34.38, 67.78] | [660.0, 732.0] |
| 2 | `Header` | CanvasRenderer | [1030.0, 786.0, 660.0, 120.0] | [53.65, 72.78, 34.38, 11.11] | [0.0, 120.0] |
| 2 | `NavigationTabs` | - | [1030.0, 682.0, 660.0, 104.0] | [53.65, 63.15, 34.38, 9.63] | [0.0, 104.0] |
| 2 | `SettlementOwnerPanel` | CanvasRenderer,GraphicsPalette,Image,SettlementOwnerPanelView | [1060.0, 520.0, 600.0, 134.0] | [55.21, 48.15, 31.25, 12.41] | [-60.0, 134.0] |
| 2 | `ClanOwnerPanel` | CanvasRenderer,GraphicsPalette,Image,ClanOwnerPanelView | [1060.0, 520.0, 600.0, 134.0] | [55.21, 48.15, 31.25, 12.41] | [-60.0, 134.0] |
| 2 | `MoneyPanel` | CanvasRenderer | [1060.0, 412.0, 600.0, 88.0] | [55.21, 38.15, 31.25, 8.15] | [-60.0, 88.0] |
| 2 | `ErrorPanel` | - | [1060.0, 304.0, 600.0, 88.0] | [55.21, 28.15, 31.25, 8.15] | [-60.0, 88.0] |
| 2 | `TipPanel` | GameObjectMultiple | [1060.0, 304.0, 600.0, 88.0] | [55.21, 28.15, 31.25, 8.15] | [-60.0, 88.0] |
| 2 | `TouchButtonWithTimer` | CanvasRenderer,GraphicsPalette,Image,Button | [1060.0, 204.0, 600.0, 80.0] | [55.21, 18.89, 31.25, 7.41] | [-60.0, 80.0] |

### space-battle_assets_all / -（根 `KeyboardMouseCollectionTableDialog`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `KeyboardMouseCollectionTableDialog` | CollectionDialogView,StateGroup,CanvasRenderer,GraphicsPalette | [960.0, 0.0, 0.0, 1080.0] | - | [-1920.0, 0.0] |
| 1 | `ContentPanel` | StateGroup | [-362.0, 292.0, 486.0, 650.0] | - | [486.0, 650.0] |
| 2 | `InventoryBlurBackground` | CanvasRenderer,GraphicsPalette,Image,UIBlurReceiver | [-362.0, 292.0, 486.0, 650.0] | - | [0.0, 0.0] |
| 2 | `KeyboardMouseInventoryDialogHeader` | CanvasRenderer,InventoryDialogHeaderView,HorizontalLayoutGroupWrap | [-362.0, 888.0, 486.0, 54.0] | - | [0.0, 54.0] |
| 2 | `KeyboardMouseInventoryDialogFooter` | CanvasRenderer,GraphicsPalette,Image,KeyboardMouseInventoryDialogFooterView | [-362.0, 292.0, 486.0, 54.0] | - | [0.0, 54.0] |
| 2 | `SectionsPanel` | - | [-346.0, 845.0, 454.0, 42.0] | - | [-32.0, 42.0] |
| 2 | `GroupZone` | - | [-346.0, 587.16, 454.0, 223.84] | - | [454.0, 223.84] |
| 2 | `Tip` | CanvasRenderer,GraphicsPalette,Image,StateGameObject | [-346.0, 408.0, 454.0, 78.0] | - | [-32.0, 78.0] |
| 2 | `Refresh` | CanvasRenderer,StateGroup,StateGameObject | [-346.0, 536.0, 454.0, 42.0] | - | [-32.0, 42.0] |
| 2 | `KeyboardMouseButtonPrimary` | CanvasRenderer,GraphicsPalette,Image,Button | [-346.0, 357.0, 454.0, 42.0] | - | [454.0, 42.0] |

### space-battle_assets_all / -（根 `TouchCopSalaryDialog`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TouchCopSalaryDialog` | TouchCopSalaryDialogView | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `ContentPanel` | - | [208.0, 182.0, 602.0, 828.0] | [10.83, 16.85, 31.35, 76.67] | [602.0, 828.0] |
| 2 | `InventoryBlurBackground` | CanvasRenderer,GraphicsPalette,Image,UIBlurReceiver | [208.0, 182.0, 602.0, 828.0] | [10.83, 16.85, 31.35, 76.67] | [0.0, 0.0] |
| 2 | `TouchInventoryDialogHeader` | CanvasRenderer,InventoryDialogHeaderView,HorizontalLayoutGroupWrap | [208.0, 924.0, 602.0, 86.0] | [10.83, 85.56, 31.35, 7.96] | [0.0, 86.0] |
| 2 | `TouchInventoryDialogFooter` | CanvasRenderer,GraphicsPalette,Image,TouchInventoryDialogFooterView | [208.0, 182.0, 602.0, 77.0] | [10.83, 16.85, 31.35, 7.13] | [0.0, 77.0] |
| 2 | `SectionsPanel` | - | [111.0, 822.0, 88.0, 188.0] | [5.78, 76.11, 4.58, 17.41] | [88.0, 188.0] |
| 2 | `InventoryScrolled` | ScrollRect,ScrolledCellsUiView,StateGameObject | [229.0, 294.9, 552.0, 628.58] | [11.93, 27.31, 28.75, 58.2] | [552.0, 628.58] |
| 2 | `RectButton` | ClickButtonView,PointerButtonView,OnScreenButton,CompositeButtonView | [229.0, 206.0, 551.93, 68.0] | [11.93, 19.07, 28.75, 6.3] | [551.93, 68.0] |

### space-battle_assets_all / -（根 `TouchClanDefendInfoDialog`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TouchClanDefendInfoDialog` | CanvasRenderer,Animation,ClanProtectingInfoDialogView | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `BgBlurButtonClose` | CanvasRenderer,GraphicsPalette,Image,Button | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `Content` | StateGroup | [-5.0, 120.0, 1930.0, 840.0] | [-0.26, 11.11, 100.52, 77.78] | [10.0, 840.0] |
| 2 | `Back` | Mask,CanvasRenderer,Image | [-5.0, 160.0, 1930.0, 800.0] | [-0.26, 14.81, 100.52, 74.07] | [0.0, 800.0] |
| 2 | `TextGroup` | CanvasGroup,LayoutGroupElement | [960.0, 316.95, 920.0, 530.1] | [50.0, 29.35, 47.92, 49.08] | [920.0, 530.1] |
| 2 | `BottomPanel` | CanvasRenderer,GraphicsPalette,Image | [-5.0, 120.0, 1930.0, 120.0] | [-0.26, 11.11, 100.52, 11.11] | [0.0, 120.0] |
| 1 | `BtExit` | CanvasRenderer,GraphicsPalette,Image,Button | [1693.0, 773.0, 89.0, 89.0] | [88.18, 71.57, 4.64, 8.24] | [89.0, 89.0] |
| 2 | `Bg` | CanvasRenderer,GraphicsPalette,Image | [1693.0, 773.0, 89.0, 89.0] | [88.18, 71.57, 4.64, 8.24] | [0.0, 0.0] |
| 2 | `Icon` | CanvasRenderer,GraphicsPalette,Image | [1716.18, 794.88, 42.64, 42.64] | [89.38, 73.6, 2.22, 3.95] | [42.64, 42.64] |

### space-battle_assets_all / -（根 `KeyboardMouseMoneyLaunderingCurrencyPopup`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `KeyboardMouseMoneyLaunderingCurrencyPopup` | ResourcePopupView | [1920.0, 1080.0, 0.0, 0.0] | - | [0.0, 0.0] |
| 1 | `Content` | CanvasGroup,PositionTweenAnimation,PositionTweenAnimation,AlphaCanvasGroupTweenAnimation | [1920.0, 1080.0, 0.0, 0.0] | - | [0.0, 0.0] |
| 2 | `Amount` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI | [1649.18, 1036.23, 270.82, 33.67] | - | [270.82, 33.67] |

### space-battle_assets_all / -（根 `TouchInventoryItemCost`）

canvasSize=[1920.0, 30.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TouchInventoryItemCost` | CanvasRenderer,InventoryItemCostView,GraphicsPalette,Image | [0.0, 0.0, 1920.0, 30.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 30.0] |
| 1 | `FreeCost` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [0.0, 0.0, 1920.0, 30.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `Cost` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [0.0, 0.0, 1920.0, 30.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |

### space-battle_assets_all / -（根 `KeyboardMouseCharacterStatCityOverlay`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `KeyboardMouseCharacterStatCityOverlay` | CharacterOverlayStatView,StateGroup | [0.0, 0.0, 0.0, 0.0] | - | [0.0, 0.0] |
| 1 | `PlayerInfo` | - | [0.0, 0.0, 0.0, 0.0] | - | [0.0, 0.0] |
| 2 | `Content` | CanvasRenderer,StateRectTransform,StateGameObject,HorizontalLayoutGroupWrap | [-30.85, 0.0, 61.69, 32.0] | - | [61.69, 32.0] |
| 2 | `Arrow` | CanvasRenderer,GraphicsPalette,Image,StateRectTransform | [-9.0, -5.5, 18.0, 11.0] | - | [18.0, 11.0] |
| 1 | `PlayerStatus` | - | [-50.0, -50.0, 100.0, 100.0] | - | [100.0, 100.0] |
| 2 | `NotificationOverhead` | GameObjectMultiple,StateGameObjectMultiple,StateGroup,StateGameObjectMultiple | [-20.5, 29.5, 41.0, 41.0] | - | [41.0, 41.0] |
| 1 | `BribeContainer` | LayoutGroupElement,TweenGroup,ScaleTweenAnimation,GameObjectMultiple | [-34.76, 80.0, 69.53, 27.12] | - | [69.53, 27.12] |
| 2 | `Bg` | CanvasRenderer,GraphicsPalette,Image,LayoutElement | [-34.76, 80.0, 69.53, 27.12] | - | [0.0, 0.0] |
| 2 | `Amount` | CanvasRenderer,TextMeshProUGUI,LocalizeStringEvent,ColorTweenAnimation | [-28.76, 80.0, 57.53, 27.12] | - | [57.53, 27.12] |

### space-battle_assets_all / -（根 `TouchInventoryCoolDown`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TouchInventoryCoolDown` | CanvasRenderer,CooldownInventoryItemView,MinSecTimerView | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `Bg` | CanvasRenderer,GraphicsPalette,Image | [1.0, 1.0, 1918.0, 1078.0] | [0.05, 0.09, 99.9, 99.81] | [-2.0, -2.0] |
| 1 | `Text (TMP)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |

### space-battle_assets_all / -（根 `TouchVehicleBenchDialog`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TouchVehicleBenchDialog` | VehicleBenchDialogView | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `ContentPanel` | - | [376.0, 131.0, 434.0, 828.0] | [19.58, 12.13, 22.6, 76.67] | [434.0, 828.0] |
| 2 | `InventoryBlurBackground` | CanvasRenderer,GraphicsPalette,Image,UIBlurReceiver | [376.0, 131.0, 434.0, 828.0] | [19.58, 12.13, 22.6, 76.67] | [0.0, 0.0] |
| 2 | `TouchInventoryDialogHeader` | CanvasRenderer,InventoryDialogHeaderView,HorizontalLayoutGroupWrap | [376.0, 873.0, 434.0, 86.0] | [19.58, 80.83, 22.6, 7.96] | [0.0, 86.0] |
| 2 | `InventoryScrolled` | - | [409.0, 228.5, 368.0, 644.0] | [21.3, 21.16, 19.17, 59.63] | [368.0, 644.0] |

### space-battle_assets_all / -（根 `TouchInventoryDialog`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TouchInventoryDialog` | TouchInventoryDialogView,InventoryUiView,StateGroup | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `border` | StateRectTransform | [825.0, 70.0, 980.0, 940.0] | [42.97, 6.48, 51.04, 87.04] | [980.0, 940.0] |
| 1 | `ContentPanel` | - | [825.0, 70.0, 980.0, 940.0] | [42.97, 6.48, 51.04, 87.04] | [980.0, 940.0] |
| 2 | `InventoryBlurBackground` | CanvasRenderer,GraphicsPalette,Image,UIBlurReceiver | [825.0, 70.0, 980.0, 940.0] | [42.97, 6.48, 51.04, 87.04] | [0.0, 0.0] |
| 2 | `TouchInventoryDialogHeader` | CanvasRenderer,InventoryDialogHeaderView,HorizontalLayoutGroupWrap | [825.0, 924.0, 980.0, 86.0] | [42.97, 85.56, 51.04, 7.96] | [0.0, 86.0] |
| 2 | `TouchEquipment` | - | [1437.0, 192.0, 338.0, 802.0] | [74.84, 17.78, 17.6, 74.26] | [338.0, 802.0] |
| 2 | `Inventory` | - | [849.0, 82.0, 552.0, 912.0] | [44.22, 7.59, 28.75, 84.44] | [552.0, 912.0] |
| 2 | `SlotDropInfo` | SlotDropInfoView,CanvasRenderer,GraphicsPalette,Image | [825.0, 910.0, 100.0, 100.0] | [42.97, 84.26, 5.21, 9.26] | [100.0, 100.0] |

### space-battle_assets_all / -（根 `KeyboardInventoryDropMessageView`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `KeyboardInventoryDropMessageView` | CanvasRenderer,GraphicsPalette,Image,InventoryDropMessageView | [0.0, 0.0, 1918.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [-2.0, 0.0] |
| 1 | `Text (TMP) (1)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [0.0, 0.0, 1918.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |

### space-battle_assets_all / -（根 `TouchTopBattleUI`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TouchTopBattleUI` | TopBattleUIView,TopHudActivateView | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `TopDamageVignette` | CanvasRenderer,Image,VignetteView | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `GlobalNotifications` | - | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `GlobalNotificationView` | Animation,GlobalNotificationView,ClickButtonView,Button | [960.0, 950.0, 0.0, 0.0] | [50.0, 87.96, 0.0, 0.0] | [0.0, 0.0] |
| 2 | `NotificationResultGvG` | ClanBattleResultNotificationView,StateGroup | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `CountdownNotificationView` | CountdownNotificationView,TweenGroup | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `StartGvGNotificationView` | Animation,ClanShowdownNotificationView | [0.0, 870.0, 1920.0, 0.0] | [0.0, 80.56, 100.0, 0.0] | [0.0, 0.0] |
| 2 | `GlobalNotificationGvG` | Animation,AppointmentNotificationView | [960.0, 870.0, 0.0, 0.0] | [50.0, 80.56, 0.0, 0.0] | [0.0, 0.0] |
| 2 | `EventNotificationView` | Animation,LocationEventNotificationView | [0.0, 870.0, 1920.0, 0.0] | [0.0, 80.56, 100.0, 0.0] | [0.0, 0.0] |
| 2 | `SignalingtNotification` | Animation,ClanShowdownNotificationView,PlotAlarmNotificationView,StateGroup | [0.0, 870.0, 1920.0, 0.0] | [0.0, 80.56, 100.0, 0.0] | [0.0, 0.0] |
| 2 | `EvictedNotification` | Animation,EvictedAlarmNotificationView | [0.0, 870.0, 1920.0, 0.0] | [0.0, 80.56, 100.0, 0.0] | [0.0, 0.0] |
| 2 | `CollectTaxesNotification` | CanvasRenderer,TaxPointGlobalNotificationView,TweenGroup,TweenGroup | [655.0, 830.0, 610.0, 80.0] | [34.11, 76.85, 31.77, 7.41] | [610.0, 80.0] |
| 2 | `CollectProtectionFeeNotification` | CanvasRenderer,TaxPointGlobalNotificationView,TweenGroup,TweenGroup | [655.0, 830.0, 610.0, 80.0] | [34.11, 76.85, 31.77, 7.41] | [610.0, 80.0] |
| 2 | `ConfiscationNotificationView` | Animation,ConfiscationNotificationView | [0.0, 870.0, 1920.0, 0.0] | [0.0, 80.56, 100.0, 0.0] | [0.0, 0.0] |
| 2 | `RouletteNotificationNumber` | Animation,WinnerNumberNotificationView | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `NotificationRouletteWinners` | Animation,WinnersNotificationView | [0.0, 870.0, 1920.0, 0.0] | [0.0, 80.56, 100.0, 0.0] | [0.0, 0.0] |
| 2 | `NotificationNumberConfiscation` | CountdownNotificationView,TweenGroup | [-737.79, -540.0, 1920.0, 1080.0] | [-38.43, -50.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `NotificationTextConfiscation` | Animation,ConfiscationFinalMessageView | [-737.79, -540.0, 1920.0, 1080.0] | [-38.43, -50.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `InputHoldView` | CanvasRenderer,GlobalInputHoldView | [910.0, 490.0, 100.0, 100.0] | [47.4, 45.37, 5.21, 9.26] | [100.0, 100.0] |
| 2 | `UnlockProgressContainer` | CanvasRenderer,GraphicsPalette,Image | [925.0, 505.0, 70.0, 70.0] | [48.18, 46.76, 3.65, 6.48] | [-30.0, -30.0] |

### space-battle_assets_all / -（根 `ScreamMarkerView`）

canvasSize=[67.27227783203125, 70.77230834960938] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `ScreamMarkerView` | ScreamMarkerView,MarkerView,CanvasGroup,Animation | [0.0, -21.23, 67.27, 70.77] | [0.0, 0.0, 100.0, 100.0] | [67.27, 70.77] |
| 1 | `Background` | CanvasRenderer,Image,GraphicsPalette | [0.0, -21.23, 67.27, 70.77] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `ImageTop` | CanvasRenderer,GraphicsPalette,Image | [-3.8, 25.02, 24.0, 8.0] | [-5.65, 65.35, 35.68, 11.3] | [24.0, 8.0] |
| 1 | `ImageCentre` | CanvasRenderer,GraphicsPalette,Image | [7.48, 8.14, 24.0, 8.0] | [11.13, 41.5, 35.68, 11.3] | [24.0, 8.0] |
| 1 | `ImageBottom` | CanvasRenderer,GraphicsPalette,Image | [8.87, -12.39, 24.0, 8.0] | [13.19, 12.49, 35.68, 11.3] | [24.0, 8.0] |
| 1 | `Distance` | - | [-16.36, -35.85, 100.0, 100.0] | [-24.32, -20.65, 148.65, 141.3] | [100.0, 100.0] |
| 2 | `Text (TMP)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [-66.36, -10.85, 200.0, 50.0] | [-98.65, 14.68, 297.3, 70.65] | [200.0, 50.0] |
| 1 | `Arrow` | - | [-16.36, -35.85, 100.0, 100.0] | [-24.32, -20.65, 148.65, 141.3] | [100.0, 100.0] |
| 1 | `FakeImage` | CanvasRenderer,GraphicsPalette,Image | [-16.36, -35.85, 100.0, 100.0] | [-24.32, -20.65, 148.65, 141.3] | [100.0, 100.0] |

### space-battle_assets_all / -（根 `TouchClanBattleDialog`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TouchClanBattleDialog` | Animation,TouchClanBattleDialogView | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `BgBlurButtonClose` | CanvasRenderer,GraphicsPalette,Image,Button | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `BtExit` | CanvasRenderer,GraphicsPalette,Image,ClickButtonView | [1680.0, 916.0, 130.0, 120.0] | [87.5, 84.81, 6.77, 11.11] | [130.0, 120.0] |
| 2 | `Bg` | CanvasRenderer,GraphicsPalette,Image | [1703.0, 939.0, 94.0, 94.0] | [88.7, 86.94, 4.9, 8.7] | [94.0, 94.0] |
| 1 | `BlueTeam` | ClanBattleTeamView,CanvasGroup,RectMask2D | [354.0, 21.0, 552.0, 1038.0] | [18.44, 1.94, 28.75, 96.11] | [552.0, 1038.0] |
| 2 | `BG` | CanvasRenderer,GraphicsPalette,Image | [354.0, 21.0, 552.0, 1038.0] | [18.44, 1.94, 28.75, 96.11] | [0.0, 0.0] |
| 2 | `TopGroup` | - | [354.0, 875.0, 552.0, 184.0] | [18.44, 81.02, 28.75, 17.04] | [552.0, 184.0] |
| 2 | `LogoClan` | CanvasRenderer,GraphicsPalette,Image,ClanEmblemView | [379.0, 893.0, 104.0, 140.0] | [19.74, 82.69, 5.42, 12.96] | [104.0, 140.0] |
| 2 | `NameClan` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [496.43, 932.44, 409.13, 61.12] | [25.86, 86.34, 21.31, 5.66] | [409.13, 61.12] |
| 2 | `SideFight` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [496.87, 992.92, 409.13, 39.7] | [25.88, 91.94, 21.31, 3.68] | [409.13, 39.7] |
| 2 | `CountPlayers` | - | [762.0, 887.0, 116.0, 40.0] | [39.69, 82.13, 6.04, 3.7] | [116.0, 40.0] |
| 2 | `VerticalGroup` | VerticalLayoutGroup | [423.0, 817.4, 414.0, 42.0] | [22.03, 75.69, 21.56, 3.89] | [414.0, 42.0] |
| 1 | `RedTeam` | ClanBattleTeamView,CanvasGroup,RectMask2D | [1014.0, 21.0, 552.0, 1038.0] | [52.81, 1.94, 28.75, 96.11] | [552.0, 1038.0] |
| 2 | `BG` | CanvasRenderer,GraphicsPalette,Image | [1014.0, 21.0, 552.0, 1038.0] | [52.81, 1.94, 28.75, 96.11] | [0.0, 0.0] |
| 2 | `TopGroup` | - | [1014.0, 875.0, 552.0, 184.0] | [52.81, 81.02, 28.75, 17.04] | [0.0, 184.0] |
| 2 | `LogoClan` | CanvasRenderer,GraphicsPalette,Image,ClanEmblemView | [1039.0, 893.0, 104.0, 140.0] | [54.11, 82.69, 5.42, 12.96] | [104.0, 140.0] |
| 2 | `NameClan` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [1161.56, 927.84, 404.44, 65.46] | [60.5, 85.91, 21.06, 6.06] | [404.44, 65.46] |
| 2 | `SideFight` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [1161.56, 993.3, 404.44, 39.7] | [60.5, 91.97, 21.06, 3.68] | [404.44, 39.7] |
| 2 | `CountPlayers` | - | [1422.0, 887.0, 116.0, 40.0] | [74.06, 82.13, 6.04, 3.7] | [116.0, 40.0] |
| 2 | `VerticalGroup` | VerticalLayoutGroup | [1083.0, 812.0, 414.0, 42.0] | [56.41, 75.19, 21.56, 3.89] | [414.0, 42.0] |
| 2 | `EmptyText` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [1039.0, 721.55, 503.0, 138.9] | [54.11, 66.81, 26.2, 12.86] | [503.0, 138.9] |
| 2 | `UndefinedText` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [1039.0, 721.55, 503.0, 138.9] | [54.11, 66.81, 26.2, 12.86] | [503.0, 138.9] |
| 1 | `TouchButtonPrimary` | CanvasRenderer,GraphicsPalette,Image,Button | [132.5, 43.5, 419.0, 80.0] | [6.9, 4.03, 21.82, 7.41] | [419.0, 80.0] |
| 2 | `Root` | - | [132.5, 43.5, 419.0, 80.0] | [6.9, 4.03, 21.82, 7.41] | [0.0, 0.0] |

### space-battle_assets_all / -（根 `TouchInventoryCellsItem`）

canvasSize=[94.0, 94.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TouchInventoryCellsItem` | CanvasRenderer,InventoryCellsItemView,SlotBlockedView,GraphicsPalette | [0.0, 0.0, 94.0, 94.0] | [0.0, 0.0, 100.0, 100.0] | [94.0, 94.0] |
| 1 | `TouchInventoryItemCellRare` | CanvasRenderer,LineAndBackgroundRareView | [0.0, 0.0, 94.0, 94.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `BgRare` | CanvasRenderer,GraphicsPalette,Image | [0.0, 0.0, 94.0, 94.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `Line` | CanvasRenderer,GraphicsPalette,Image | [0.0, 0.0, 94.0, 6.0] | [0.0, 0.0, 100.0, 6.38] | [0.0, 6.0] |
| 1 | `InventoryIcon` | CanvasRenderer,InventoryIconView,CanvasGroup | [0.0, 0.0, 94.0, 94.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `Icon` | CanvasRenderer,GraphicsPalette,ImageExtend,CanvasGroup | [-15.5, -15.0, 124.0, 123.0] | [-16.49, -15.96, 131.91, 130.85] | [124.0, 123.0] |
| 1 | `CompositeParent` | - | [0.0, 0.0, 94.0, 94.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `TouchNotificationNew` | NewContentIndicatorView,StateGroup | [-10.0, 44.0, 60.0, 60.0] | [-10.64, 46.81, 63.83, 63.83] | [60.0, 60.0] |
| 2 | `DefaultContent` | Animator | [-10.0, 44.0, 60.0, 60.0] | [-10.64, 46.81, 63.83, 63.83] | [0.0, 0.0] |
| 1 | `TouchInventoryItemLocked` | SlotLockedView,StateGroup | [0.0, 0.0, 94.0, 94.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `Bg` | CanvasRenderer,GraphicsPalette,Image | [0.0, 0.0, 94.0, 94.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `Lock` | CanvasRenderer,GraphicsPalette,Image,StateGameObject | [34.0, 34.0, 26.0, 26.0] | [36.17, 36.17, 27.66, 27.66] | [26.0, 26.0] |
| 2 | `VendorTree` | CanvasRenderer,GraphicsPalette,Image,StateGameObject | [62.0, 59.0, 26.0, 26.0] | [65.96, 62.77, 27.66, 27.66] | [26.0, 26.0] |

### space-battle_assets_all / -（根 `TouchTalkDialogView`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TouchTalkDialogView` | TalkDialogView | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `GradientUp` | CanvasRenderer,GraphicsPalette,Image | [0.0, 946.47, 1920.0, 133.52] | [0.0, 87.64, 100.0, 12.36] | [0.0, 133.52] |
| 1 | `GradientDown` | CanvasRenderer,GraphicsPalette,Image | [-10.0, 0.42, 1940.0, 557.0] | [-0.52, 0.04, 101.04, 51.57] | [20.0, 557.0] |
| 1 | `ButtonSkipTalk` | CanvasRenderer,GraphicsPalette,Image,Animator | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `Arrow` | CanvasRenderer,GraphicsPalette,Image,Animation | [937.0, 42.0, 46.0, 46.0] | [48.8, 3.89, 2.4, 4.26] | [46.0, 46.0] |
| 1 | `TouchUseUiView` | - | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `Hint` | - | [1362.05, 370.0, 320.0, 340.0] | [70.94, 34.26, 16.67, 31.48] | [320.0, 340.0] |
| 1 | `Text` | LayoutElement,HorizontalLayoutGroup | [360.0, 124.0, 1200.0, 100.0] | [18.75, 11.48, 62.5, 9.26] | [1200.0, 100.0] |
| 2 | `Name` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [360.0, 84.0, 0.0, 40.0] | [18.75, 7.78, 0.0, 3.7] | [0.0, 40.0] |
| 2 | `Phrase` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [360.0, 84.0, 0.0, 40.0] | [18.75, 7.78, 0.0, 3.7] | [0.0, 40.0] |
| 1 | `Fade` | CanvasRenderer,Image | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |

### space-battle_assets_all / -（根 `KeyboardMouseInventoryEquipItemArmor`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `KeyboardMouseInventoryEquipItemArmor` | SegmentedHealthBarView | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `ArmorBar` | - | [4.0, 12.0, 1916.0, 3.0] | [0.21, 1.11, 99.79, 0.28] | [-4.0, 3.0] |
| 2 | `Sector` | CanvasRenderer,TwoBarsView,GraphicsPalette,Image | [906.5, 12.0, 27.0, 3.0] | [47.21, 1.11, 1.41, 0.28] | [27.0, 3.0] |
| 2 | `Sector (1)` | CanvasRenderer,TwoBarsView,GraphicsPalette,Image | [934.47, 12.0, 27.0, 3.0] | [48.67, 1.11, 1.41, 0.28] | [27.0, 3.0] |
| 2 | `Sector (2)` | CanvasRenderer,TwoBarsView,GraphicsPalette,Image | [962.56, 12.0, 27.0, 3.0] | [50.13, 1.11, 1.41, 0.28] | [27.0, 3.0] |
| 2 | `Sector (3)` | CanvasRenderer,TwoBarsView,GraphicsPalette,Image | [990.5, 12.0, 27.0, 3.0] | [51.59, 1.11, 1.41, 0.28] | [27.0, 3.0] |

### space-battle_assets_all / -（根 `SpectatorMarkerView`）

canvasSize=[40.0, 40.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `SpectatorMarkerView` | SpectatorMarkerView,CanvasGroup,StateGroup | [0.0, 0.0, 40.0, 40.0] | [0.0, 0.0, 100.0, 100.0] | [40.0, 40.0] |
| 1 | `DefaultMarker` | StateGameObject | [0.0, 0.0, 40.0, 40.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `DistanceContainer` | - | [12.51, -62.97, 26.83, 74.08] | [31.27, -157.42, 67.09, 185.2] | [26.83, 74.08] |
| 2 | `Arrow` | CanvasRenderer,GraphicsPalette,Image | [11.0, 47.5, 18.0, 11.0] | [27.5, 118.75, 45.0, 27.5] | [18.0, 11.0] |
| 2 | `Background` | CanvasRenderer,Image,GraphicsPalette | [-30.0, -30.0, 100.0, 100.0] | [-75.0, -75.0, 250.0, 250.0] | [60.0, 60.0] |
| 2 | `Image` | CanvasRenderer,GraphicsPalette,Image | [-30.0, -30.0, 100.0, 100.0] | [-75.0, -75.0, 250.0, 250.0] | [100.0, 100.0] |
| 1 | `IconMarker` | SpectatorIconMarkerView,StateGroup | [0.0, 0.0, 40.0, 40.0] | [0.0, 0.0, 100.0, 100.0] | [40.0, 40.0] |
| 2 | `QuestionGroup` | StateGameObject | [2.0, 2.0, 36.0, 36.0] | [5.0, 5.0, 90.0, 90.0] | [36.0, 36.0] |
| 2 | `AttentionGroup` | Animation,CanvasGroup,StateGameObject | [-8.0, -8.0, 56.0, 56.0] | [-20.0, -20.0, 140.0, 140.0] | [56.0, 56.0] |
| 2 | `CallGroup` | StateGameObject | [-30.0, -30.0, 100.0, 100.0] | [-75.0, -75.0, 250.0, 250.0] | [100.0, 100.0] |
| 1 | `ProgressMarker` | SpectatorProgressMarkerView,StateGroup,StateGroup | [0.0, 0.0, 40.0, 40.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `Bg` | CanvasRenderer,GraphicsPalette,Image,StateGraphicColor | [6.0, 6.0, 28.0, 28.0] | [15.0, 15.0, 70.0, 70.0] | [28.0, 28.0] |
| 2 | `Icon` | CanvasRenderer,GraphicsPalette,Image,StateImage | [7.0, 7.0, 26.0, 26.0] | [17.5, 17.5, 65.0, 65.0] | [26.0, 26.0] |
| 2 | `ProgressBar` | - | [0.0, 0.0, 40.0, 40.0] | [0.0, 0.0, 100.0, 100.0] | [40.0, 40.0] |

### space-battle_assets_all / -（根 `TouchInventoryItemArmor`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TouchInventoryItemArmor` | SegmentedHealthBarView | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `ArmorBar` | - | [4.0, 12.0, 1914.0, 4.0] | [0.21, 1.11, 99.69, 0.37] | [-6.0, 4.0] |
| 2 | `Sector` | CanvasRenderer,TwoBarsView,GraphicsPalette,Image | [886.5, 12.0, 35.0, 4.0] | [46.17, 1.11, 1.82, 0.37] | [35.0, 4.0] |
| 2 | `Sector (1)` | CanvasRenderer,TwoBarsView,GraphicsPalette,Image | [924.5, 12.0, 35.0, 4.0] | [48.15, 1.11, 1.82, 0.37] | [35.0, 4.0] |
| 2 | `Sector (2)` | CanvasRenderer,TwoBarsView,GraphicsPalette,Image | [962.5, 12.0, 35.0, 4.0] | [50.13, 1.11, 1.82, 0.37] | [35.0, 4.0] |
| 2 | `Sector (3)` | CanvasRenderer,TwoBarsView,GraphicsPalette,Image | [1000.5, 12.0, 35.0, 4.0] | [52.11, 1.11, 1.82, 0.37] | [35.0, 4.0] |

### space-battle_assets_all / -（根 `GrenadeMarkerView`）

canvasSize=[40.0, 40.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `GrenadeMarkerView` | GrenadeMarkerView,CanvasGroup | [0.0, 0.0, 40.0, 40.0] | [0.0, 0.0, 100.0, 100.0] | [40.0, 40.0] |
| 1 | `Background` | CanvasRenderer,Image,GraphicsPalette | [-1.5, 0.0, 46.0, 46.0] | [-3.75, 0.0, 115.0, 115.0] | [6.0, 6.0] |
| 1 | `Icon` | CanvasRenderer,GraphicsPalette,Image | [3.5, 5.0, 36.0, 36.0] | [8.75, 12.5, 90.0, 90.0] | [36.0, 36.0] |
| 1 | `InScreenView` | - | [0.0, 0.0, 40.0, 40.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `BottomArrow` | CanvasRenderer,GraphicsPalette,Image | [11.0, -19.0, 18.0, 18.0] | [27.5, -47.5, 45.0, 45.0] | [18.0, 18.0] |
| 1 | `OutScreenView` | - | [0.0, 0.0, 40.0, 40.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `ScaleContainer` | - | [20.0, 20.0, 0.0, 0.0] | [50.0, 50.0, 0.0, 0.0] | [0.0, 0.0] |

### space-battle_assets_all / -（根 `TouchTattooUnlockDialog`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TouchTattooUnlockDialog` | CanvasRenderer,TattooUnlockDialogView | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `TouchTattooAnimationDialog` | CanvasRenderer,TattooUnlockAnimationSubdialogView,Animation | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `Content` | CanvasRenderer | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `ButtonClose` | CanvasRenderer,GraphicsPalette,Image,ClickButtonView | [1683.0, 942.0, 120.0, 100.0] | [87.66, 87.22, 6.25, 9.26] | [120.0, 100.0] |
| 1 | `BlackScreen` | Animation,BlackScreenView | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `Root` | CanvasRenderer,GraphicsPalette,Image | [0.0, -5.0, 1920.0, 1090.0] | [0.0, -0.46, 100.0, 100.93] | [0.0, 10.0] |

### space-battle_assets_all / -（根 `KeyboardMouseItemTooltip`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `KeyboardMouseItemTooltip` | KeyboardMouseItemTooltipView,StateGroup | [960.0, 540.0, 0.0, 0.0] | - | [0.0, 0.0] |
| 1 | `DescriptionContainer` | CanvasRenderer,PointerButtonView,RectChangeListener,LayoutGroupElement | [784.0, -85.09, 352.0, 1250.18] | - | [352.0, 1250.18] |
| 2 | `Board` | CanvasRenderer,GraphicsPalette,Image,LayoutElement | [776.0, -93.09, 368.0, 1266.18] | - | [16.0, 16.0] |
| 2 | `Bg` | CanvasRenderer,GraphicsPalette,Image,LayoutElement | [784.0, -85.09, 352.0, 1250.18] | - | [0.0, 0.0] |
| 2 | `Header` | LayoutGroupElement | [808.0, 1111.45, 304.0, 53.64] | - | [304.0, 53.64] |
| 2 | `Description` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LayoutElement | [808.0, 1080.69, 304.0, 18.76] | - | [304.0, 18.76] |
| 2 | `CharacteristicsContainer` | CanvasRenderer,LayoutGroupElement,LayoutElement | [808.0, 727.93, 304.0, 340.76] | - | [304.0, 340.76] |
| 2 | `ArmorContainer` | LayoutElement,ArmorStatView | [808.0, 695.93, 304.0, 20.0] | - | [304.0, 20.0] |
| 2 | `CumulativeItems` | TooltipCumulativeProgressView,CanvasRenderer,LayoutElement | [808.0, 637.93, 304.0, 46.0] | - | [304.0, 46.0] |
| 2 | `CharacteristicsUpgradeCar` | TooltipCarUpgradeView,LayoutElement | [808.0, 587.93, 304.0, 38.0] | - | [304.0, 38.0] |
| 2 | `CharacteristicsTransport` | TooltipVehicleView,VerticalLayoutGroup | [808.0, 189.93, 304.0, 386.0] | - | [304.0, 386.0] |
| 2 | `CharacteristicsFurniture` | TooltipFurnitureView,LayoutGroupElement | [808.0, 141.93, 304.0, 36.0] | - | [304.0, 36.0] |
| 2 | `TooltipWarning` | CanvasRenderer,LayoutGroupElement,ItemTooltipWarningView | [808.0, 38.91, 304.0, 91.02] | - | [304.0, 91.02] |
| 2 | `PriceHolder` | CanvasRenderer,LayoutElement | [808.0, -17.09, 304.0, 44.0] | - | [304.0, 44.0] |
| 2 | `HintPanel` | CanvasRenderer,LayoutElement,StateGameObject | [808.0, -65.09, 304.0, 36.0] | - | [304.0, 36.0] |
| 1 | `KeyboardMouseContextualMenu` | VerticalLayoutGroup,ContentSizeFitter,ContextMenuView | [790.0, 85.0, 340.0, 910.0] | - | [340.0, 910.0] |
| 2 | `Shadow` | CanvasRenderer,GraphicsPalette,Image,LayoutElement | [786.4, 81.4, 347.2, 917.2] | - | [7.2, 7.2] |
| 2 | `Board` | CanvasRenderer,GraphicsPalette,Image,LayoutElement | [782.0, 77.0, 356.0, 926.0] | - | [16.0, 16.0] |
| 2 | `BG` | CanvasRenderer,GraphicsPalette,Image,LayoutElement | [790.0, 85.0, 340.0, 910.0] | - | [0.0, 0.0] |
| 2 | `Nickname` | CanvasRenderer | [800.0, 959.0, 240.0, 26.0] | - | [240.0, 26.0] |
| 2 | `ADD_ButtonWithTimer` | CanvasRenderer,GraphicsPalette,Image,Button | [800.0, 893.0, 240.0, 42.0] | - | [240.0, 42.0] |
| 2 | `ButtonUse` | ClickButtonView,PointerButtonView,CompositeButtonView,CanvasRenderer | [800.0, 935.0, 320.0, 50.0] | - | [320.0, 50.0] |
| 2 | `ButtonEquip` | ClickButtonView,PointerButtonView,CompositeButtonView,CanvasRenderer | [800.0, 875.0, 320.0, 50.0] | - | [320.0, 50.0] |
| 2 | `ButtonUnequip` | ClickButtonView,PointerButtonView,CompositeButtonView,CanvasRenderer | [800.0, 815.0, 320.0, 50.0] | - | [320.0, 50.0] |
| 2 | `ButtonSplit` | ClickButtonView,PointerButtonView,CompositeButtonView,CanvasRenderer | [800.0, 755.0, 320.0, 50.0] | - | [320.0, 50.0] |
| 2 | `ButtonMove` | ClickButtonView,PointerButtonView,CompositeButtonView,CanvasRenderer | [800.0, 695.0, 320.0, 50.0] | - | [320.0, 50.0] |
| 2 | `ButtonInstall` | ClickButtonView,PointerButtonView,CompositeButtonView,CanvasRenderer | [800.0, 635.0, 320.0, 50.0] | - | [320.0, 50.0] |
| 2 | `ButtonCollect` | ClickButtonView,PointerButtonView,CompositeButtonView,CanvasRenderer | [800.0, 575.0, 320.0, 50.0] | - | [320.0, 50.0] |
| 2 | `ButtonSell` | ClickButtonView,PointerButtonView,CompositeButtonView,CanvasRenderer | [800.0, 515.0, 320.0, 50.0] | - | [320.0, 50.0] |
| 2 | `ButtonBuy` | ClickButtonView,PointerButtonView,CompositeButtonView,CanvasRenderer | [800.0, 455.0, 320.0, 50.0] | - | [320.0, 50.0] |
| 2 | `ButtonUnload` | ClickButtonView,PointerButtonView,CompositeButtonView,CanvasRenderer | [800.0, 395.0, 320.0, 50.0] | - | [320.0, 50.0] |
| 2 | `ButtonReload` | ClickButtonView,PointerButtonView,CompositeButtonView,CanvasRenderer | [800.0, 335.0, 320.0, 50.0] | - | [320.0, 50.0] |
| 2 | `ButtonFind` | ClickButtonView,PointerButtonView,CompositeButtonView,CanvasRenderer | [800.0, 215.0, 320.0, 50.0] | - | [320.0, 50.0] |
| 2 | `ButtonFindInVendor` | ClickButtonView,PointerButtonView,CompositeButtonView,CanvasRenderer | [800.0, 155.0, 320.0, 50.0] | - | [320.0, 50.0] |
| 2 | `ButtonUseConsumableItem` | ClickButtonView,PointerButtonView,CompositeButtonView,CanvasRenderer | [800.0, 155.0, 320.0, 50.0] | - | [320.0, 50.0] |
| 2 | `ButtonDrop` | ClickButtonView,PointerButtonView,CompositeButtonView,CanvasRenderer | [800.0, 95.0, 320.0, 50.0] | - | [320.0, 50.0] |

### space-battle_assets_all / -（根 `KeyboardMousePartyManagerDialog`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `KeyboardMousePartyManagerDialog` | CanvasGroup,KeyboardMousePartyManagerDialogView | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `Bg` | CanvasRenderer,GraphicsPalette,Image,PointerButtonView | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `ContentContainer` | CanvasRenderer,GraphicsPalette,Image,UIBlurReceiver | [1132.0, 275.5, 456.0, 529.0] | [58.96, 25.51, 23.75, 48.98] | [456.0, 529.0] |
| 2 | `HeaderPanel` | CanvasRenderer,GraphicsPalette,Image | [1132.0, 676.5, 456.0, 128.0] | [58.96, 62.64, 23.75, 11.85] | [0.0, 128.0] |
| 2 | `PartyTabContent` | - | [1132.0, 329.5, 456.0, 347.0] | [58.96, 30.51, 23.75, 32.13] | [0.0, -182.0] |
| 2 | `SteamFriendsTabContent` | - | [1132.0, 329.5, 456.0, 347.0] | [58.96, 30.51, 23.75, 32.13] | [0.0, -182.0] |
| 2 | `Decor` | CanvasRenderer,GraphicsPalette,Image | [1132.0, 804.5, 456.0, 4.0] | [58.96, 74.49, 23.75, 0.37] | [0.0, 4.0] |
| 2 | `BottomPanel` | CanvasRenderer,GraphicsPalette,Image | [1132.0, 275.5, 456.0, 54.0] | [58.96, 25.51, 23.75, 5.0] | [0.0, 54.0] |
| 2 | `KeyboardMouseContextualMenu` | VerticalLayoutGroup,ContentSizeFitter,ContextMenuView | [1581.7, 484.0, 280.0, 0.0] | [82.38, 44.81, 14.58, 0.0] | [280.0, 0.0] |

### space-battle_assets_all / -（根 `TouchMoneyLaunderingCurrencyPopup`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TouchMoneyLaunderingCurrencyPopup` | ResourcePopupView | [0.0, 0.0, 0.0, 0.0] | - | [0.0, 0.0] |
| 1 | `Content` | CanvasGroup,PositionTweenAnimation,PositionTweenAnimation,AlphaCanvasGroupTweenAnimation | [0.0, -30.0, 0.0, 0.0] | - | [0.0, 0.0] |
| 2 | `Amount` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI | [-140.0, -93.0, 140.0, 60.0] | - | [140.0, 60.0] |

### space-battle_assets_all / TimerMarker3DView（根 `TimerMarker3DView`）

canvasSize=[70.0, 29.0] renderMode=2

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TimerMarker3DView` | Canvas,CanvasGroup,TimerMarker3DView,TransformMarker3DViewComponent | [0.0, 0.15, 70.0, 29.0] | [0.0, 0.0, 100.0, 100.0] | [70.0, 29.0] |
| 1 | `Content` | - | [0.0, 0.15, 70.0, 29.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `Background` | CanvasRenderer,GraphicsPalette,Image | [0.0, 0.15, 70.0, 29.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `TimerText` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [5.0, 2.65, 60.0, 24.0] | [7.14, 8.62, 85.71, 82.76] | [60.0, 24.0] |
| 2 | `Icon` | CanvasRenderer,GraphicsPalette,Image | [5.0, 2.65, 22.0, 24.0] | [7.14, 8.62, 31.43, 82.76] | [22.0, 24.0] |

### space-battle_assets_all / -（根 `KeyboardMouseBuilderDialog`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `KeyboardMouseBuilderDialog` | BuilderDialogView,LayoutElement,CanvasRenderer,GraphicsPalette | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `ContentPanel` | StateGameObject | [594.0, 138.0, 490.0, 804.0] | [30.94, 12.78, 25.52, 74.44] | [490.0, 804.0] |
| 2 | `InventoryBlurBackground` | CanvasRenderer,GraphicsPalette,Image,UIBlurReceiver | [594.0, 138.0, 490.0, 804.0] | [30.94, 12.78, 25.52, 74.44] | [0.0, 0.0] |
| 2 | `KeyboardMouseInventoryDialogHeader` | CanvasRenderer,InventoryDialogHeaderView,HorizontalLayoutGroupWrap | [594.0, 888.0, 490.0, 54.0] | [30.94, 82.22, 25.52, 5.0] | [0.0, 54.0] |
| 2 | `KeyboardMouseInventoryFooter` | CanvasRenderer,GraphicsPalette,Image,KeyboardMouseInventoryDialogFooterView | [594.0, 138.0, 490.0, 54.0] | [30.94, 12.78, 25.52, 5.0] | [0.0, 54.0] |
| 2 | `ModulesContainer` | CanvasRenderer,GraphicsPalette,Image,ScrollRect | [612.0, 192.0, 454.0, 696.0] | [31.87, 17.78, 23.65, 64.44] | [-36.0, -108.0] |

### space-battle_assets_all / BaseTimerMarker3DView（根 `BaseTimerMarker3DView`）

canvasSize=[70.0, 29.0] renderMode=2

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `BaseTimerMarker3DView` | Canvas,CanvasGroup,StateGameObject | [0.0, 0.15, 70.0, 29.0] | [0.0, 0.0, 100.0, 100.0] | [70.0, 29.0] |
| 1 | `Content` | - | [0.0, 0.15, 70.0, 29.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `Background` | CanvasRenderer,GraphicsPalette,Image | [0.0, 0.15, 70.0, 29.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `TimerText` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [5.0, 2.65, 60.0, 24.0] | [7.14, 8.62, 85.71, 82.76] | [60.0, 24.0] |
| 2 | `Icon` | CanvasRenderer,GraphicsPalette,Image | [5.0, 2.65, 22.0, 24.0] | [7.14, 8.62, 31.43, 82.76] | [22.0, 24.0] |

### space-battle_assets_all / -（根 `KeyboardMouseTokenDialog`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `KeyboardMouseTokenDialog` | CanvasRenderer,LayoutElement,ContentSizeFitterWrap,GraphicsPalette | [960.0, 0.0, 0.0, 1080.0] | - | [-1920.0, 0.0] |
| 1 | `Bg` | CanvasRenderer,GraphicsPalette,Image,Button | [960.0, 0.0, 0.0, 1080.0] | - | [0.0, 0.0] |
| 1 | `ExchangeItem` | CanvasRenderer,GraphicsPalette,Image,UIBlurReceiver | [-302.0, 138.0, 426.0, 804.0] | - | [426.0, 804.0] |
| 2 | `Header` | CanvasRenderer | [-302.0, 836.0, 426.0, 106.0] | - | [0.0, 106.0] |
| 2 | `Scroll View` | CanvasRenderer,GraphicsPalette,Image,NoWheelScrollRect | [-278.0, 220.0, 378.0, 592.0] | - | [-48.0, -212.0] |
| 2 | `InventoryScrolled` | ScrollRect,ScrolledCellsUiView,StateGameObject | [-278.0, 220.0, 378.0, 592.0] | - | [-48.0, -212.0] |
| 2 | `ExchangeButton` | CanvasRenderer,GraphicsPalette,Image,Button | [-278.0, 162.0, 378.0, 42.0] | - | [-48.0, 42.0] |
| 2 | `TakeAllButton` | CanvasRenderer,GraphicsPalette,Image,Button | [-278.0, 162.0, 378.0, 42.0] | - | [-48.0, 42.0] |

### space-battle_assets_all / -（根 `TouchRouletteUi`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TouchRouletteUi` | RouletteDialogView,StateGroup,StateGroup | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `Container` | CanvasRenderer,GraphicsPalette,Image,LayoutElement | [62.0, 0.0, 1796.0, 1080.0] | [3.23, 0.0, 93.54, 100.0] | [-124.0, 0.0] |
| 2 | `PointerSceneView` | CanvasRenderer,Image,PointerButtonView | [102.0, 40.0, 1716.0, 1000.0] | [5.31, 3.7, 89.38, 92.59] | [-80.0, -80.0] |
| 2 | `Timer` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,StateGameObject | [860.0, 936.0, 200.0, 80.0] | [44.79, 86.67, 10.42, 7.41] | [200.0, 80.0] |
| 2 | `ButtonCodex` | Button,CanvasRenderer,GraphicsPalette,Image | [1512.0, 961.0, 74.0, 74.0] | [78.75, 88.98, 3.85, 6.85] | [74.0, 74.0] |
| 2 | `ButtonClose` | CanvasRenderer,GraphicsPalette,Image,ClickButtonView | [1618.0, 928.0, 130.0, 120.0] | [84.27, 85.93, 6.77, 11.11] | [130.0, 120.0] |
| 2 | `TotalBet` | CanvasRenderer,GraphicsPalette,Image | [194.0, 902.0, 398.0, 130.0] | [10.1, 83.52, 20.73, 12.04] | [398.0, 130.0] |
| 2 | `ButtonPanel` | HorizontalLayoutGroup,ContentSizeFitter,StateGameObjectMultiple,GameObjectMultiple | [194.0, -14.0, 0.0, 128.0] | [10.1, -1.3, 0.0, 11.85] | [0.0, 128.0] |
| 2 | `HoverBets` | StateGameObject | [194.0, 684.0, 420.0, 176.0] | [10.1, 63.33, 21.88, 16.3] | [420.0, 176.0] |
| 2 | `RevokeAllBets` | CanvasRenderer,GraphicsPalette,Image,Button | [1386.0, 50.0, 340.0, 80.0] | [72.19, 4.63, 17.71, 7.41] | [340.0, 80.0] |

### space-battle_assets_all / -（根 `KeyboardMouseDamagePopup`）

canvasSize=[100.0, 100.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `KeyboardMouseDamagePopup` | CanvasRenderer,DamagePopupView | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0, 100.0, 100.0] | [100.0, 100.0] |
| 1 | `textCnt` | - | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0, 100.0, 100.0] | [100.0, 100.0] |
| 2 | `text` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,AlphaTextTweenAnimation | [-100.0, 25.0, 300.0, 50.0] | [-100.0, 25.0, 300.0, 50.0] | [300.0, 50.0] |

### space-battle_assets_all / -（根 `TouchResourceNotification`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TouchResourceNotification` | ResourceNotificationView,StateGroup,StateGroup,StateGroup | [960.0, 330.0, 0.0, 0.0] | - | [0.0, 0.0] |
| 1 | ` Container` | CanvasGroup,PositionTweenAnimation,AlphaCanvasGroupTweenAnimation,TweenGroup | [699.0, 305.0, 462.0, 50.0] | - | [462.0, 50.0] |
| 2 | `NotificationResourceLoot` | - | [699.0, 305.0, 462.0, 50.0] | - | [0.0, 0.0] |

### space-battle_assets_all / -（根 `TouchLaptopTraderCard`）

canvasSize=[270.0, 182.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TouchLaptopTraderCard` | CanvasRenderer,GraphicsPalette,Image,PointerButtonView | [0.0, 0.0, 270.0, 182.0] | [0.0, 0.0, 100.0, 100.0] | [270.0, 182.0] |
| 1 | `Rare` | CanvasRenderer,LineAndBackgroundRareView,StateGameObject | [0.0, 0.0, 270.0, 182.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `BgRare` | CanvasRenderer,GraphicsPalette,Image | [0.0, 0.0, 270.0, 182.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `Line` | CanvasRenderer,GraphicsPalette,Image | [0.0, 0.0, 270.0, 6.0] | [0.0, 0.0, 100.0, 3.3] | [0.0, 6.0] |
| 1 | `LockedBackground` | CanvasRenderer,Image,GraphicsPalette,StateGameObject | [0.0, 0.0, 270.0, 182.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `InventoryIcon` | CanvasRenderer,InventoryIconView | [12.11, 38.74, 245.79, 116.63] | [4.48, 21.28, 91.03, 64.08] | [-24.21, -65.37] |
| 2 | `Icon` | CanvasRenderer,GraphicsPalette,ImageExtend,CanvasGroup | [73.0, 35.55, 124.0, 123.0] | [27.04, 19.53, 45.93, 67.58] | [124.0, 123.0] |
| 1 | `MiniGrid` | CanvasRenderer,Image,GraphicsPalette | [7.26, 160.21, 29.05, 14.53] | [2.69, 88.03, 10.76, 7.98] | [29.05, 14.53] |
| 1 | `Indicators` | StateGameObject | [7.26, 38.74, 255.47, 136.0] | [2.69, 21.28, 94.62, 74.73] | [-14.53, -46.0] |
| 2 | `CompositeParent` | - | [7.26, 38.74, 255.47, 136.0] | [2.69, 21.28, 94.62, 74.73] | [0.0, 0.0] |
| 1 | `DarkFade` | CanvasRenderer,GraphicsPalette,Image,StateGameObject | [0.0, 0.0, 270.0, 182.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `Footer` | CanvasRenderer,Image,GraphicsPalette,StateGraphicColor | [0.0, 0.0, 270.0, 36.32] | [0.0, 0.0, 100.0, 19.95] | [0.0, 36.32] |
| 2 | `UnlockTint` | CanvasRenderer,Image,GraphicsPalette,StateGameObject | [0.0, 0.0, 270.0, 36.32] | [0.0, 0.0, 100.0, 19.95] | [0.0, 0.0] |
| 2 | `Price` | StateGameObject | [7.26, 0.0, 255.47, 36.32] | [2.69, 0.0, 94.62, 19.95] | [-14.53, 0.0] |
| 2 | `UnlockPrice` | CanvasRenderer,TextMeshProUGUI,GraphicsPalette,LocalizeStringEvent | [7.26, 0.0, 255.47, 36.32] | [2.69, 0.0, 94.62, 19.95] | [-14.53, 0.0] |
| 2 | `OpenVendorTreeLabel` | HorizontalLayoutGroup,StateGameObject | [7.26, 0.0, 255.47, 36.32] | [2.69, 0.0, 94.62, 19.95] | [-14.53, 0.0] |
| 1 | `Lock` | CanvasRenderer,Image,GraphicsPalette,StateGameObject | [240.95, 152.95, 21.79, 21.79] | [89.24, 84.04, 8.07, 11.97] | [21.79, 21.79] |
| 1 | `Notification` | - | [0.0, 0.0, 270.0, 182.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `TouchNotificationNew` | NewContentIndicatorView,StateGroup | [224.53, 136.53, 60.0, 60.0] | [83.16, 75.01, 22.22, 32.97] | [60.0, 60.0] |

### space-battle_assets_all / -（根 `TouchBuilderDialog`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TouchBuilderDialog` | BuilderDialogView | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `ContentPanel` | StateGameObject | [208.0, 182.0, 602.0, 828.0] | [10.83, 16.85, 31.35, 76.67] | [602.0, 828.0] |
| 2 | `InventoryBlurBackground` | CanvasRenderer,GraphicsPalette,Image,UIBlurReceiver | [208.0, 182.0, 602.0, 828.0] | [10.83, 16.85, 31.35, 76.67] | [0.0, 0.0] |
| 2 | `TouchInventoryDialogHeader` | CanvasRenderer,InventoryDialogHeaderView,HorizontalLayoutGroupWrap | [208.0, 924.0, 602.0, 86.0] | [10.83, 85.56, 31.35, 7.96] | [0.0, 86.0] |
| 2 | `ModulesContainer` | CanvasRenderer,GraphicsPalette,Image,ScrollRect | [229.0, 206.57, 560.0, 717.43] | [11.93, 19.13, 29.17, 66.43] | [560.0, 717.43] |

### space-battle_assets_all / -（根 `KeyboardMouseLocationEventHUDMarker`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `KeyboardMouseLocationEventHUDMarker` | CanvasRenderer,LocationEventMarkerView,CanvasGroup,StateGroup | [960.0, 540.0, 0.0, 0.0] | - | [0.0, 0.0] |
| 1 | `ScaleContainer` | - | [960.0, 540.0, 0.0, 0.0] | - | [0.0, 0.0] |
| 2 | `EffectPointer` | Animation | [934.96, 514.54, 50.08, 50.08] | - | [50.08, 50.08] |
| 2 | `Bg` | CanvasRenderer,GraphicsPalette,Image | [937.0, 517.0, 46.0, 46.0] | - | [46.0, 46.0] |
| 2 | `Arrow` | CanvasRenderer,GraphicsPalette,Image | [951.0, 570.8, 18.0, 11.0] | - | [18.0, 11.0] |
| 2 | `DistanceContainer` | - | [946.58, 411.47, 26.83, 74.08] | - | [26.83, 74.08] |

## space-global_assets_all（`space-global_assets_all.bundle`，281.7 MB）

- Canvas：10；UI 根树：169；RectTransform 节点：15198
- CanvasScaler：`{"LogoScreen": {"uiScaleMode": 1, "referenceResolution": {"x": 1920.0, "y": 1080.0}, "screenMatchMode": 0, "matchWidthOrHeight": 1.0, "referencePixelsPerUnit": 100.0, "scaleFactor": 1.0}}`
  - Canvas `GraphicOptionContainer` renderMode=2 sortingOrder=0
  - Canvas `TouchSettingsSoundTab` renderMode=2 sortingOrder=0
  - Canvas `TouchSettingsOtherTab` renderMode=2 sortingOrder=0
  - Canvas `LogoScreen` renderMode=0 sortingOrder=4
  - Canvas `KeyboardMouseSettingsSocialTab` renderMode=2 sortingOrder=0
  - Canvas `KeyboardMouseSettingsOtherTab` renderMode=2 sortingOrder=0
  - Canvas `GraphicOptionContainer` renderMode=2 sortingOrder=0
  - Canvas `KeyboardMouseSettingsSoundTab` renderMode=2 sortingOrder=0
  - Canvas `KeyboardMouseSettingsControlsTab` renderMode=2 sortingOrder=0
  - Canvas `TouchSettingsSocialTab` renderMode=2 sortingOrder=0

### space-global_assets_all / -（根 `TouchSliderBig`）

canvasSize=[800.0, 40.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TouchSliderBig` | Slider,LayoutElement,CanvasGroup,PointerHoverButtonView | [0.0, 3.0, 800.0, 40.0] | [0.0, 0.0, 100.0, 100.0] | [800.0, 40.0] |
| 1 | `Bg` | CanvasRenderer,GraphicsPalette,Image | [0.0, 3.0, 800.0, 40.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `Fill Area` | - | [0.0, 3.0, 800.0, 40.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `Fill` | CanvasRenderer,GraphicsPalette,Image | [2.0, 5.0, -4.0, -4.0] | [0.25, 5.0, -0.5, -10.0] | [-4.0, -4.0] |
| 1 | `Handle Slide Area` | - | [0.0, 3.0, 800.0, 40.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `Handle` | CanvasRenderer,GraphicsPalette,Image | [-15.0, -1.0, 30.0, 8.0] | [-1.88, -10.0, 3.75, 20.0] | [30.0, 8.0] |

### space-global_assets_all / -（根 `KeyboardPartyPanels`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `KeyboardPartyPanels` | VerticalLayoutGroup,GameObjectMultiple,PartyMemberPanelsView | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `GameObject (1)` | LayoutElement,ContentSizeFitterWrap | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [1920.0, 0.0] |
| 2 | `GameObject` | VerticalLayoutGroup | [38.0, 121.0, 250.0, 105.0] | [1.98, 11.2, 13.02, 9.72] | [250.0, 105.0] |

### space-global_assets_all / -（根 `KeyboardMouseTextField`）

canvasSize=[620.0, 60.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `KeyboardMouseTextField` | CanvasRenderer,InputFieldWithErrorView,CanvasGroup,LayoutElement | [-310.0, 30.0, 620.0, 60.0] | [0.0, 0.0, 100.0, 100.0] | [620.0, 60.0] |
| 1 | `InputField` | CanvasRenderer,GraphicsPalette,Image,InputFieldView | [-310.0, 40.0, 620.0, 50.0] | [0.0, 16.67, 100.0, 83.33] | [0.0, -10.0] |
| 2 | `Bg` | CanvasRenderer,GraphicsPalette,Image | [-307.5, 40.0, 617.5, 50.0] | [0.4, 16.67, 99.6, 83.33] | [-2.5, 0.0] |
| 2 | `Text Area` | RectMask2D | [-294.0, 40.0, 592.0, 50.0] | [2.58, 16.67, 95.48, 83.33] | [-28.0, 0.0] |
| 2 | `Error` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,StateGameObject | [-310.0, 16.0, 620.0, 24.0] | [0.0, -23.33, 100.0, 40.0] | [0.0, 24.0] |
| 2 | `Decor` | CanvasRenderer,GraphicsPalette,Image,StateGraphicColor | [-313.0, 40.0, 6.0, 50.0] | [-0.48, 16.67, 0.97, 83.33] | [6.0, 0.0] |

### space-global_assets_all / -（根 `KeyboardMouseModalDialog_WithoutBacking`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `KeyboardMouseModalDialog_WithoutBacking` | Animation,ProcessingDialogView | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `BgBlur` | CanvasRenderer,GraphicsPalette,Image,Button | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `ModalDialog` | CanvasRenderer,VerticalLayoutGroup,ContentSizeFitter | [0.0, 540.0, 1920.0, 0.0] | [0.0, 50.0, 100.0, 0.0] | [0.0, 0.0] |
| 2 | `Title` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [0.0, 540.0, 0.0, 0.0] | [0.0, 50.0, 0.0, 0.0] | [0.0, 0.0] |
| 2 | `Content` | VerticalLayoutGroup,ContentSizeFitter,CanvasGroup | [0.0, 415.45, 1920.0, 0.0] | [0.0, 38.47, 100.0, 0.0] | [1920.0, 0.0] |
| 2 | `ButtonsContainer` | HorizontalLayoutGroup,LayoutElement,CanvasRenderer,CanvasGroup | [0.0, 540.0, 1920.0, 64.0] | [0.0, 50.0, 100.0, 5.93] | [0.0, 64.0] |

### space-global_assets_all / -（根 `KeyboardMouseBattlePassPageIndicator`）

canvasSize=[8.0, 129.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `KeyboardMouseBattlePassPageIndicator` | LayoutElement,BattlePassPageIndicatorView,ClickButtonView,PointerButtonView | [0.0, 0.0, 8.0, 129.0] | [0.0, 0.0, 100.0, 100.0] | [8.0, 129.0] |
| 1 | `Bg` | CanvasRenderer,Image,GraphicsPalette | [-6.0, 0.0, 20.0, 129.0] | [-75.0, 0.0, 250.0, 100.0] | [20.0, 0.0] |
| 1 | `Bar` | CanvasRenderer,Image,GraphicsPalette | [2.0, 0.0, 4.0, 129.0] | [25.0, 0.0, 50.0, 100.0] | [4.0, 0.0] |

### space-global_assets_all / -（根 `TouchItemLayoutDialogView`）

canvasSize=[328.0, 200.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TouchItemLayoutDialogView` | CanvasRenderer,GraphicsPalette,Image,PointerButtonView | [38.0, -215.0, 328.0, 200.0] | [0.0, 0.0, 100.0, 100.0] | [328.0, 200.0] |
| 1 | `Root` | - | [38.0, -215.0, 328.0, 200.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `Bg` | CanvasRenderer,GraphicsPalette,Image | [38.0, -215.0, 328.0, 200.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `RarityGradient` | CanvasRenderer,GraphicsPalette,Image,StateGraphicColor | [38.0, -215.0, 328.0, 200.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `Background` | CanvasRenderer,GraphicsPalette,Image | [38.0, -215.0, 328.0, 200.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `Price` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI | [48.0, -207.0, 310.0, 40.0] | [3.05, 4.0, 94.51, 20.0] | [-18.0, 40.0] |
| 2 | `LoadingIconDark` | LoadingView,StateGameObject | [189.0, -128.0, 26.0, 26.0] | [46.04, 43.5, 7.93, 13.0] | [26.0, 26.0] |

### space-global_assets_all / -（根 `TouchClanDialog`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TouchClanDialog` | CanvasRenderer,GraphicsPalette,Image,ClanDialogView | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, -0.0] |
| 1 | `BgText` | - | [62.0, 498.0, 1954.0, 534.0] | [3.23, 46.11, 101.77, 49.44] | [34.0, -546.0] |
| 2 | `White` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [73.7, 525.3, 1748.93, 600.0] | [3.84, 48.64, 91.09, 55.56] | [1748.93, 600.0] |
| 2 | `Stroke` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [1198.53, 157.0, 1748.93, 600.0] | [62.42, 14.54, 91.09, 55.56] | [1748.93, 600.0] |
| 1 | `Image` | CanvasRenderer,GraphicsPalette,Image | [-153.36, -76.84, 1614.72, 847.68] | [-7.99, -7.11, 84.1, 78.49] | [1614.72, 847.68] |
| 1 | `ClanName` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [135.0, 939.3, 117.0, 94.0] | [7.03, 86.97, 6.09, 8.7] | [117.0, 94.0] |
| 1 | `Events` | StateGameObject | [1278.28, 50.9, 509.72, 778.0] | [66.58, 4.71, 26.55, 72.04] | [-139.0, -302.0] |
| 2 | `EventsClan` | StateGroup | [1278.28, 50.9, 509.72, 778.0] | [66.58, 4.71, 26.55, 72.04] | [0.0, 0.0] |
| 1 | `Containers` | - | [135.0, 54.0, 1095.94, 772.0] | [7.03, 5.0, 57.08, 71.48] | [-132.86, -308.0] |
| 2 | `Info` | ClanInfoContainerView,StateGameObject | [135.0, 54.0, 1095.94, 772.0] | [7.03, 5.0, 57.08, 71.48] | [0.0, 0.0] |
| 2 | `Appointments` | ClanAppointmentsContainer,StateGameObject | [135.0, 54.0, 1095.94, 772.0] | [7.03, 5.0, 57.08, 71.48] | [0.0, 0.0] |
| 2 | `Protection` | ClanProtectionContainerView,StateGameObject | [135.0, 54.0, 1095.94, 772.0] | [7.03, 5.0, 57.08, 71.48] | [0.0, 0.0] |
| 1 | `Members` | StateGameObject | [135.0, 54.0, 1653.0, 772.0] | [7.03, 5.0, 86.09, 71.48] | [-267.0, -308.0] |
| 2 | `Tabs` | - | [135.0, 236.81, 112.93, 517.19] | [7.03, 21.93, 5.88, 47.89] | [112.93, 517.19] |
| 2 | `Contents` | - | [256.15, 154.0, 1531.85, 672.0] | [13.34, 14.26, 79.78, 62.22] | [-121.15, -100.0] |
| 2 | `BottomPanel` | CanvasRenderer | [135.0, 54.0, 1653.0, 100.0] | [7.03, 5.0, 86.09, 9.26] | [0.0, 100.0] |
| 2 | `TouchClanContextualMenu` | VerticalLayoutGroup,ContentSizeFitter,ContextMenuView,ClanParticipantContextMenuView | [1548.0, 631.0, 480.0, 390.0] | [80.62, 58.43, 25.0, 36.11] | [480.0, 390.0] |
| 1 | `TopMenu` | CanvasRenderer,GraphicsPalette,Image | [135.0, 828.4, 1653.0, 107.3] | [7.03, 76.7, 86.09, 9.94] | [1653.0, 107.3] |
| 2 | `Tabs` | HorizontalLayoutGroup | [135.0, 828.42, 1653.0, 107.93] | [7.03, 76.71, 86.09, 9.99] | [0.0, 107.93] |
| 1 | `ButtonClose` | CanvasRenderer,GraphicsPalette,Image,ClickButtonView | [1680.0, 928.0, 130.0, 120.0] | [87.5, 85.93, 6.77, 11.11] | [130.0, 120.0] |
| 2 | `Bg` | CanvasRenderer,GraphicsPalette,Image | [1703.0, 951.0, 94.0, 94.0] | [88.7, 88.06, 4.9, 8.7] | [94.0, 94.0] |

### space-global_assets_all / -（根 `TouchSkinCenterItem`）

canvasSize=[196.0, 212.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TouchSkinCenterItem` | SkinCenterItemView,StateGroup,Animator,Button | [0.0, -212.0, 196.0, 212.0] | [0.0, 0.0, 100.0, 100.0] | [196.0, 212.0] |
| 1 | `Root` | - | [0.0, -212.0, 196.0, 212.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `Bg` | CanvasRenderer,GraphicsPalette,Image | [0.0, -212.0, 196.0, 212.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `RarityGradient` | CanvasRenderer,GraphicsPalette,Image,StateGraphicColor | [0.0, -212.0, 196.0, 212.0] | [0.0, -0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `Content` | CanvasRenderer,RectMask2D,CanvasGroup | [0.0, -212.0, 196.0, 212.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `FrontRare` | CanvasRenderer,GraphicsPalette,Image,StateGraphicColor | [0.0, -212.0, 196.0, 8.0] | [0.0, 0.0, 100.0, 3.77] | [0.0, 8.0] |
| 2 | `Frame` | CanvasRenderer,GraphicsPalette,Image,StateGameObject | [-10.0, -222.0, 216.0, 232.0] | [-5.1, -4.72, 110.2, 109.43] | [20.0, 20.0] |
| 2 | `Confirmed` | CanvasRenderer,GraphicsPalette,Image | [6.1, -48.1, 42.0, 42.0] | [3.11, 77.31, 21.43, 19.81] | [42.0, 42.0] |
| 2 | `Locked` | CanvasRenderer,StateGameObject | [0.0, -212.0, 196.0, 212.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `Name` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [12.0, -50.0, 172.0, 44.0] | [6.12, 76.42, 87.76, 20.75] | [-24.0, 44.0] |
| 2 | `Index` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI | [8.0, -38.0, 20.0, 30.0] | [4.08, 82.08, 10.2, 14.15] | [20.0, 30.0] |
| 2 | `PartsCount` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [168.0, -206.0, 20.0, 30.0] | [85.71, 2.83, 10.2, 14.15] | [20.0, 30.0] |
| 2 | `CoinsCount` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [14.15, -200.7, 33.95, 30.0] | [7.22, 5.33, 17.32, 14.15] | [33.95, 30.0] |
| 2 | `LoadingIndicator` | CanvasRenderer,GraphicsPalette,Image,RotateTweenAnimation | [83.0, -121.0, 30.0, 30.0] | [42.35, 42.92, 15.31, 14.15] | [30.0, 30.0] |
| 2 | `TouchNotificationNew` | NewContentIndicatorView,StateGroup | [150.87, -48.1, 60.0, 60.0] | [76.98, 77.31, 30.61, 28.3] | [60.0, 60.0] |

### space-global_assets_all / -（根 `TouchChatContextualMenu`）

canvasSize=[434.0, 75.0177001953125] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TouchChatContextualMenu` | VerticalLayoutGroupWrap,ContentSizeFitterWrap,ChatContextView,ResetWrappers | [0.0, 0.0, 434.0, 75.02] | [0.0, 0.0, 100.0, 100.0] | [434.0, 75.02] |
| 1 | `Shadow` | CanvasRenderer,GraphicsPalette,Image,LayoutElementWrap | [-2.7, -3.0, 439.4, 80.72] | [-0.62, -4.0, 101.24, 107.6] | [5.4, 5.7] |
| 1 | `BG` | CanvasRenderer,GraphicsPalette,Image,LayoutElementWrap | [0.0, 0.0, 434.0, 75.02] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `Nickname` | - | [0.0, -23.51, 0.0, 47.02] | [0.0, -31.34, 0.0, 62.68] | [0.0, 47.02] |
| 2 | `Text (TMP)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [-187.61, -23.51, 378.28, 47.02] | [-43.23, -31.34, 87.16, 62.68] | [378.28, 47.02] |

### space-global_assets_all / -（根 `TouchBattlePassRewardsPage`）

canvasSize=[392.0, 680.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TouchBattlePassRewardsPage` | VerticalLayoutGroup,StateGroup,BattlePassRewardsPageView,LayoutElement | [-196.0, 0.0, 392.0, 680.0] | [0.0, 0.0, 100.0, 100.0] | [392.0, 680.0] |
| 1 | `Header` | LayoutElement,StateGroup,CanvasGroup,StateCanvasGroup | [-196.0, 0.0, 0.0, 0.0] | [0.0, 0.0, 0.0, 0.0] | [0.0, 0.0] |
| 2 | `Lock` | CanvasRenderer,Image,LayoutElement,GraphicsPalette | [-192.0, -12.0, 24.0, 24.0] | [1.02, -1.76, 6.12, 3.53] | [24.0, 24.0] |
| 2 | `Title` | CanvasRenderer,TextMeshProUGUI,GraphicsPalette,LocalizeStringEvent | [-187.0, -16.0, 250.0, 32.0] | [2.3, -2.35, 63.78, 4.71] | [250.0, 32.0] |
| 2 | `Progress` | CanvasRenderer,TextMeshProUGUI,GraphicsPalette,LocalizeStringEvent | [-325.0, -16.0, 120.0, 32.0] | [-32.91, -2.35, 30.61, 4.71] | [120.0, 32.0] |
| 2 | `Spent` | CanvasRenderer,Image,GraphicsPalette,HorizontalLayoutGroup | [-334.1, -16.0, 129.1, 32.0] | [-35.23, -2.35, 32.93, 4.71] | [129.1, 32.0] |
| 1 | `FreeRewards` | WrapLayoutGroup,CanvasGroup,StateCanvasGroup | [-196.0, 0.0, 0.0, 0.0] | [0.0, 0.0, 0.0, 0.0] | [0.0, 0.0] |
| 1 | `RepeatableReward` | LayoutElement,VerticalLayoutGroup,CanvasGroup,StateCanvasGroup | [-196.0, 0.0, 0.0, 0.0] | [0.0, 0.0, 0.0, 0.0] | [0.0, 0.0] |
| 2 | `Bg` | CanvasRenderer,Image,GraphicsPalette,LayoutElement | [-196.0, 0.0, 0.0, 0.0] | [0.0, 0.0, 0.0, 0.0] | [0.0, 0.0] |
| 2 | `Header` | LayoutElement | [-196.0, 0.0, 0.0, 0.0] | [0.0, 0.0, 0.0, 0.0] | [0.0, 0.0] |
| 2 | `Cells` | LayoutElement,WrapLayoutGroup | [-196.0, 0.0, 0.0, 0.0] | [0.0, 0.0, 0.0, 0.0] | [0.0, 0.0] |
| 2 | `TooltipButton` | PointerButtonView,LayoutElement | [-224.0, -26.0, 20.0, 20.0] | [-7.14, -3.82, 5.1, 2.94] | [20.0, 20.0] |
| 1 | `PremiumRewards` | LayoutElement,VerticalLayoutGroup | [-196.0, 0.0, 0.0, 0.0] | [0.0, 0.0, 0.0, 0.0] | [0.0, 0.0] |
| 2 | `Bg` | CanvasRenderer,Image,GraphicsPalette,LayoutElement | [-196.0, 0.0, 0.0, 0.0] | [0.0, 0.0, 0.0, 0.0] | [0.0, 0.0] |
| 2 | `Gradient` | CanvasRenderer,Image,GraphicsPalette,LayoutElement | [-392.0, -80.0, 392.0, 40.0] | [-50.0, -11.76, 100.0, 5.88] | [392.0, 40.0] |
| 2 | `Header` | LayoutElement | [-196.0, 0.0, 0.0, 0.0] | [0.0, 0.0, 0.0, 0.0] | [0.0, 0.0] |
| 2 | `Cells` | LayoutElement,WrapLayoutGroup | [-196.0, 0.0, 0.0, 0.0] | [0.0, 0.0, 0.0, 0.0] | [0.0, 0.0] |
| 1 | `MainReward` | LayoutElement,VerticalLayoutGroup,StateGroup | [-196.0, 0.0, 0.0, 0.0] | [0.0, 0.0, 0.0, 0.0] | [0.0, 0.0] |
| 2 | `Bg` | CanvasRenderer,Image,GraphicsPalette,LayoutElement | [-196.0, 0.0, 0.0, 0.0] | [0.0, 0.0, 0.0, 0.0] | [0.0, 0.0] |
| 2 | `Gradient` | CanvasRenderer,Image,GraphicsPalette,LayoutElement | [-392.0, -140.0, 392.0, 70.0] | [-50.0, -20.59, 100.0, 10.29] | [392.0, 70.0] |
| 2 | `Header` | LayoutElement | [-196.0, 0.0, 0.0, 0.0] | [0.0, 0.0, 0.0, 0.0] | [0.0, 0.0] |
| 2 | `MainRewardContainer` | LayoutElement,HorizontalLayoutGroup | [-196.0, 0.0, 0.0, 0.0] | [0.0, 0.0, 0.0, 0.0] | [0.0, 0.0] |
| 2 | `Spent` | LayoutElement,StateGameObject | [-196.0, 0.0, 0.0, 0.0] | [0.0, 0.0, 0.0, 0.0] | [0.0, 0.0] |
| 2 | `Progress` | LayoutElement,CanvasGroup,StateGameObject | [-196.0, 0.0, 0.0, 0.0] | [0.0, 0.0, 0.0, 0.0] | [0.0, 0.0] |
| 2 | `TooltipButton` | PointerButtonView,LayoutElement | [-224.0, -26.0, 20.0, 20.0] | [-7.14, -3.82, 5.1, 2.94] | [20.0, 20.0] |
| 2 | `MainRewardIndicator` | NewContentIndicatorView,StateGroup,LayoutElement | [-244.0, -46.0, 60.0, 60.0] | [-12.24, -6.76, 15.31, 8.82] | [60.0, 60.0] |

### space-global_assets_all / -（根 `KeyboardMouseModalDialog`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `KeyboardMouseModalDialog` | ModalDialogView,Animation | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `BgBlur` | CanvasRenderer,GraphicsPalette,Image,Button | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `ModalDialog` | CanvasRenderer,VerticalLayoutGroup,ContentSizeFitter | [0.0, 540.0, 1920.0, 0.0] | [0.0, 50.0, 100.0, 0.0] | [0.0, 0.0] |
| 2 | `Bg` | CanvasRenderer,GraphicsPalette,Image,LayoutElement | [0.0, 540.0, 1920.0, 0.0] | [0.0, 50.0, 100.0, 0.0] | [0.0, 0.0] |
| 2 | `Title` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [0.0, 540.0, 0.0, 0.0] | [0.0, 50.0, 0.0, 0.0] | [0.0, 0.0] |
| 2 | `Content` | VerticalLayoutGroup,ContentSizeFitter | [0.0, 426.0, 3840.0, 0.0] | [0.0, 39.44, 200.0, 0.0] | [3840.0, 0.0] |
| 2 | `ButtonsContainer` | HorizontalLayoutGroup,LayoutElement,CanvasRenderer,GraphicsPalette | [0.0, 540.0, 1920.0, 64.0] | [0.0, 50.0, 100.0, 5.93] | [0.0, 64.0] |
| 2 | `GameObject` | LayoutElement,CanvasGroup | [0.0, 540.0, 1920.0, 64.0] | [0.0, 50.0, 100.0, 5.93] | [1920.0, 64.0] |
| 1 | `Container` | ContentSizeFitterWrap,CanvasRenderer,GraphicsPalette,Image | [960.0, 0.0, 0.0, 1080.0] | [50.0, 0.0, 0.0, 100.0] | [-1920.0, 0.0] |
| 2 | `BtExit` | HoldPointerButtonView,ClickButtonView,PointerButtonView,CompositeButtonView | [944.69, -5.2, 106.61, 32.41] | [49.2, -0.48, 5.55, 3.0] | [106.61, 32.41] |

### space-global_assets_all / -（根 `KeyboardMouseTextFieldMoney`）

canvasSize=[620.0, 60.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `KeyboardMouseTextFieldMoney` | CanvasRenderer,ModalTransferCoinView,InputFieldWithErrorView,InputFieldCultureCurrencyView | [-310.0, 30.0, 620.0, 60.0] | [0.0, 0.0, 100.0, 100.0] | [620.0, 60.0] |
| 1 | `InputField` | CanvasRenderer,GraphicsPalette,Image,InputFieldView | [-310.0, 40.0, 620.0, 50.0] | [0.0, 16.67, 100.0, 83.33] | [0.0, -10.0] |
| 2 | `Bg` | CanvasRenderer,GraphicsPalette,Image | [-307.5, 40.0, 617.5, 50.0] | [0.4, 16.67, 99.6, 83.33] | [-2.5, 0.0] |
| 2 | `IconMoney` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LayoutElement | [-295.7, 40.0, 44.0, 50.0] | [2.31, 16.67, 7.1, 83.33] | [44.0, 50.0] |
| 2 | `Text Area` | RectMask2D | [-264.0, 40.0, 564.0, 50.0] | [7.42, 16.67, 90.97, 83.33] | [-56.0, 0.0] |
| 2 | `Error` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,StateGameObject | [-310.0, 16.0, 620.0, 24.0] | [0.0, -23.33, 100.0, 40.0] | [0.0, 24.0] |
| 2 | `Decor` | CanvasRenderer,GraphicsPalette,Image,StateGraphicColor | [-313.0, 40.0, 6.0, 50.0] | [-0.48, 16.67, 0.97, 83.33] | [6.0, 0.0] |

### space-global_assets_all / -（根 `KeyboardMouseClanBetListItem`）

canvasSize=[547.0, 222.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `KeyboardMouseClanBetListItem` | ClanBetLineView,StateGroup,StateGroup,LayoutElement | [393.0, -193.5, 547.0, 222.0] | [0.0, 0.0, 100.0, 100.0] | [547.0, 222.0] |
| 1 | `Bg` | CanvasRenderer,GraphicsPalette,Image | [393.0, -193.5, 547.0, 222.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `Info` | CanvasRenderer,GraphicsPalette,Image | [393.0, -53.5, 547.0, 82.0] | [0.0, 63.06, 100.0, 36.94] | [0.0, 82.0] |
| 2 | `InfoGroup` | HorizontalLayoutGroup | [411.0, -0.5, 307.78, 20.0] | [3.29, 86.94, 56.27, 9.01] | [307.78, 20.0] |
| 2 | `BusinessName` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [452.2, -40.5, 359.11, 40.0] | [10.82, 68.92, 65.65, 18.02] | [359.11, 40.0] |
| 2 | `DateTime` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizedDateView | [854.0, -18.5, 72.0, 38.0] | [84.28, 78.83, 13.16, 17.12] | [72.0, 38.0] |
| 1 | `DecorLine` | CanvasRenderer,GraphicsPalette,Image,StateGraphicColor | [393.0, -193.5, 6.0, 222.0] | [0.0, 0.0, 1.1, 100.0] | [6.0, 0.0] |
| 1 | `Points` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [686.0, -113.5, 240.0, 38.0] | [53.56, 36.04, 43.88, 17.12] | [240.0, 38.0] |
| 1 | `ButtonBattle` | CanvasRenderer,GraphicsPalette,Image,Button | [411.0, -179.5, 515.0, 42.0] | [3.29, 6.31, 94.15, 18.92] | [-32.0, 42.0] |
| 2 | `Root` | - | [411.0, -179.5, 515.0, 42.0] | [3.29, 6.31, 94.15, 18.92] | [0.0, 0.0] |
| 1 | `Label` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [485.0, -84.5, 348.0, 20.0] | [16.82, 49.1, 63.62, 9.01] | [348.0, 20.0] |
| 1 | `IconGroup` | - | [411.0, -122.4, 62.0, 62.0] | [3.29, 32.03, 11.33, 27.93] | [62.0, 62.0] |
| 2 | `Icon` | CanvasRenderer,GraphicsPalette,Image,StateImage | [415.5, -117.9, 53.0, 53.0] | [4.11, 34.05, 9.69, 23.87] | [53.0, 53.0] |
| 2 | `Decor` | CanvasRenderer,GraphicsPalette,Image,StateGraphicColor | [411.0, -122.4, 62.0, 23.0] | [3.29, 32.03, 11.33, 10.36] | [62.0, 23.0] |
| 2 | `TeamCapacity` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI | [411.0, -122.4, 62.0, 23.0] | [3.29, 32.03, 11.33, 10.36] | [62.0, 23.0] |
| 1 | `Name` | - | [409.0, -148.5, 0.0, 0.0] | [2.93, 20.27, 0.0, 0.0] | [0.0, 0.0] |
| 2 | `SyndicateName` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [485.1, -119.8, 348.0, 32.0] | [16.84, 33.2, 63.62, 14.41] | [348.0, 32.0] |
| 2 | `EmptyName` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [485.1, -119.8, 348.0, 32.0] | [16.84, 33.2, 63.62, 14.41] | [348.0, 32.0] |

### space-global_assets_all / TouchSettingsOtherTab（根 `TouchSettingsOtherTab`）

canvasSize=[100.0, 100.0] renderMode=2

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TouchSettingsOtherTab` | VerticalLayoutGroupWrap,ContentSizeFitterWrap,LayoutElement,Canvas | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0, 100.0, 100.0] | [100.0, 100.0] |
| 1 | `OtherContainer` | VerticalLayoutGroupWrap,ContentSizeFitterWrap,LayoutElement | [0.0, -1680.0, 1042.41, 1680.0] | [0.0, -1680.0, 1042.41, 1680.0] | [1042.41, 1680.0] |
| 2 | `AutoAimToggle` | LayoutElement,SettingsElementView,ContentSizeFitterWrap | [0.0, -1680.0, 0.0, 0.0] | [0.0, -1680.0, 0.0, 0.0] | [0.0, 0.0] |
| 2 | `AimPointKickToggle` | LayoutElement,SettingsElementView,ContentSizeFitterWrap | [0.0, -1680.0, 0.0, 0.0] | [0.0, -1680.0, 0.0, 0.0] | [0.0, 0.0] |
| 2 | `AutoFireToggle` | LayoutElement,SettingsElementView,ContentSizeFitterWrap | [0.0, -1680.0, 0.0, 0.0] | [0.0, -1680.0, 0.0, 0.0] | [0.0, 0.0] |
| 2 | `AimAssistLawlessToggle` | LayoutElement,SettingsElementView,ContentSizeFitterWrap | [0.0, -1680.0, 0.0, 0.0] | [0.0, -1680.0, 0.0, 0.0] | [0.0, 0.0] |
| 2 | `AimAssistToggle` | LayoutElement,SettingsElementView,ContentSizeFitterWrap | [0.0, -1680.0, 0.0, 0.0] | [0.0, -1680.0, 0.0, 0.0] | [0.0, 0.0] |
| 2 | `Separator` | CanvasRenderer,GraphicsPalette,Image,LayoutElement | [0.0, -120.73, 1368.8, 56.36] | [0.0, -120.73, 1368.8, 56.36] | [1368.8, 56.36] |
| 2 | `BtSupport` | LayoutElement,ContentSizeFitterWrap | [0.0, -1680.0, 0.0, 0.0] | [0.0, -1680.0, 0.0, 0.0] | [0.0, 0.0] |
| 2 | `BtTerms` | LayoutElement,ContentSizeFitterWrap | [0.0, -1680.0, 0.0, 0.0] | [0.0, -1680.0, 0.0, 0.0] | [0.0, 0.0] |
| 2 | `PresentationDialogToggle` | LayoutElement,SettingsElementView,ContentSizeFitterWrap | [0.0, -1680.0, 0.0, 0.0] | [0.0, -1680.0, 0.0, 0.0] | [0.0, 0.0] |
| 2 | `InfoHintsToggle` | LayoutElement,SettingsElementView,ContentSizeFitterWrap | [0.0, -1680.0, 0.0, 0.0] | [0.0, -1680.0, 0.0, 0.0] | [0.0, 0.0] |
| 2 | `HelicInputDropdown` | LayoutElement,SettingsElementView,ContentSizeFitterWrap | [0.0, -1680.0, 0.0, 0.0] | [0.0, -1680.0, 0.0, 0.0] | [0.0, 0.0] |
| 2 | `UseAutoRepeatToggle` | LayoutElement,SettingsElementView,ContentSizeFitterWrap | [0.0, -1680.0, 0.0, 0.0] | [0.0, -1680.0, 0.0, 0.0] | [0.0, 0.0] |
| 2 | `UseVehicleAimPointToggle` | LayoutElement,SettingsElementView,ContentSizeFitterWrap | [0.0, -1680.0, 0.0, 0.0] | [0.0, -1680.0, 0.0, 0.0] | [0.0, 0.0] |
| 2 | `SensivitySliderAim` | LayoutElement,SettingsElementView,ContentSizeFitterWrap | [0.0, -1680.0, 0.0, 0.0] | [0.0, -1680.0, 0.0, 0.0] | [0.0, 0.0] |
| 2 | `SensivitySlider` | LayoutElement,SettingsElementView,ContentSizeFitterWrap | [0.0, -1680.0, 0.0, 0.0] | [0.0, -1680.0, 0.0, 0.0] | [0.0, 0.0] |
| 2 | `Key3DMarkerInHudToggle` | LayoutElement,SettingsElementView,ContentSizeFitterWrap | [0.0, -1680.0, 0.0, 0.0] | [0.0, -1680.0, 0.0, 0.0] | [0.0, 0.0] |
| 2 | `SoundLocaleDropdown` | LayoutElement,SettingsElementView,ContentSizeFitterWrap | [0.0, -1680.0, 0.0, 0.0] | [0.0, -1680.0, 0.0, 0.0] | [0.0, 0.0] |
| 2 | `LocaleDropdown` | LayoutElement,SettingsElementView,ContentSizeFitterWrap | [0.0, -1680.0, 0.0, 0.0] | [0.0, -1680.0, 0.0, 0.0] | [0.0, 0.0] |
| 2 | `Separator` | CanvasRenderer,GraphicsPalette,Image,LayoutElement | [0.0, -120.73, 1368.8, 56.36] | [0.0, -120.73, 1368.8, 56.36] | [1368.8, 56.36] |
| 2 | `PlayerIdContainer` | HorizontalLayoutGroupWrap | [0.0, -95.31, 1368.8, 28.12] | [0.0, -95.31, 1368.8, 28.12] | [1368.8, 28.12] |
| 2 | `PlayerNameContainer` | HorizontalLayoutGroupWrap | [0.0, -29.73, 1368.8, 29.73] | [0.0, -29.73, 1368.8, 29.73] | [1368.8, 29.73] |
| 2 | `BtChangeRegion` | LayoutElement,ContentSizeFitterWrap,SettingsElementView | [0.0, -1680.0, 0.0, 0.0] | [0.0, -1680.0, 0.0, 0.0] | [0.0, 0.0] |
| 2 | `BtSurrenderFederal` | LayoutElement,ContentSizeFitterWrap | [0.0, -1680.0, 0.0, 0.0] | [0.0, -1680.0, 0.0, 0.0] | [0.0, 0.0] |
| 2 | `BtSkipTutorial` | LayoutElement,ContentSizeFitterWrap,SettingsElementView | [0.0, -1680.0, 0.0, 0.0] | [0.0, -1680.0, 0.0, 0.0] | [0.0, 0.0] |
| 2 | `BtSuicide` | LayoutElement,ContentSizeFitterWrap | [0.0, -1680.0, 0.0, 0.0] | [0.0, -1680.0, 0.0, 0.0] | [0.0, 0.0] |
| 1 | `OtherAdvancedContainer` | PerformanceInfoSettingsView,VerticalLayoutGroupWrap,ContentSizeFitterWrap,LayoutElement | [0.0, -472.0, 1042.41, 572.0] | [0.0, -472.0, 1042.41, 572.0] | [1042.41, 572.0] |
| 2 | `Title` | LayoutElement | [0.0, 26.0, 1042.41, 74.0] | [0.0, 26.0, 1042.41, 74.0] | [1042.41, 74.0] |
| 2 | `DisplayingMessagesGeneralDropdown` | LayoutElement,SettingsElementView,ContentSizeFitterWrap | [0.0, -62.0, 1042.41, 80.0] | [0.0, -62.0, 1042.41, 80.0] | [1042.41, 80.0] |
| 2 | `FPSToggle` | LayoutElement,SettingsElementView,ContentSizeFitterWrap | [0.0, -144.0, 1042.41, 74.0] | [0.0, -144.0, 1042.41, 74.0] | [1042.41, 74.0] |
| 2 | `PINGToggle` | LayoutElement,SettingsElementView,ContentSizeFitterWrap | [0.0, -226.0, 1042.41, 74.0] | [0.0, -226.0, 1042.41, 74.0] | [1042.41, 74.0] |
| 2 | `LosseToggle` | LayoutElement,SettingsElementView,ContentSizeFitterWrap | [0.0, -308.0, 1042.41, 74.0] | [0.0, -308.0, 1042.41, 74.0] | [1042.41, 74.0] |
| 2 | `NetStats` | LayoutElement,SettingsElementView,ContentSizeFitterWrap | [0.0, -390.0, 1042.41, 74.0] | [0.0, -390.0, 1042.41, 74.0] | [1042.41, 74.0] |
| 2 | `NetGraph` | LayoutElement,SettingsElementView,ContentSizeFitterWrap | [0.0, -472.0, 1042.41, 74.0] | [0.0, -472.0, 1042.41, 74.0] | [1042.41, 74.0] |

### space-global_assets_all / -（根 `TouchModalCatchyHint`）

canvasSize=[275.33001708984375, 40.15999984741211] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TouchModalCatchyHint` | LayoutGroupElement,CanvasGroup,ModalDescriptionView | [0.0, 188.5, 275.33, 40.16] | [0.0, 0.0, 100.0, 100.0] | [275.33, 40.16] |
| 1 | `bg` | CanvasRenderer,GraphicsPalette,Image,LayoutElement | [0.0, 188.5, 275.33, 40.16] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `Text (TMP)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [20.0, 190.5, 235.33, 36.16] | [7.26, 4.98, 85.47, 90.04] | [235.33, 36.16] |

### space-global_assets_all / -（根 `KeyboardMousePopUpEnterGvg`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `KeyboardMousePopUpEnterGvg` | ClanBattleEnterDialogView,Animation | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `BgBlurButtonClose` | CanvasRenderer,GraphicsPalette,Image,Button | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `Content` | - | [0.0, 306.5, 1920.0, 467.0] | [0.0, 28.38, 100.0, 43.24] | [0.0, 467.0] |
| 2 | `Back` | CanvasRenderer,Image,Mask,CanvasGroup | [-10.0, 307.0, 1940.0, 466.0] | [-0.52, 28.43, 101.04, 43.15] | [20.0, -1.0] |
| 2 | `TextGroup` | CanvasGroup | [1003.0, 423.0, 602.0, 290.0] | [52.24, 39.17, 31.35, 26.85] | [602.0, 290.0] |
| 2 | `BottomPanel` | CanvasRenderer,GraphicsPalette,Image,HorizontalLayoutGroup | [-10.0, 306.5, 1940.0, 64.0] | [-0.52, 28.38, 101.04, 5.93] | [20.0, 64.0] |
| 2 | `ShowNoMore` | CanvasGroup | [1605.0, 317.5, 217.78, 42.0] | [83.59, 29.4, 11.34, 3.89] | [217.78, 42.0] |
| 1 | `Container` | ContentSizeFitterWrap,LayoutElement,CanvasRenderer,Image | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `BtExit` | CanvasGroup | [-25.55, -9.55, 127.09, 41.1] | [-1.33, -0.88, 6.62, 3.81] | [127.09, 41.1] |

### space-global_assets_all / -（根 `KeybordMouseClanRanksDialog`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `KeybordMouseClanRanksDialog` | ClanRankDialogView,KeyboardMouseClanRankDialogView | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `Fon` | CanvasRenderer,GraphicsPalette,Image,Button | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `PopUpGroup` | - | [0.0, 210.0, 1920.0, 660.0] | [0.0, 19.44, 100.0, 61.11] | [0.0, 660.0] |
| 2 | `Bg` | CanvasRenderer,GraphicsPalette,Image | [0.0, 210.0, 1920.0, 660.0] | [0.0, 19.44, 100.0, 61.11] | [0.0, 0.0] |
| 2 | `Title` | - | [147.26, 761.0, 1625.48, 80.0] | [7.67, 70.46, 84.66, 7.41] | [1625.48, 80.0] |
| 2 | `Text (TMP)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [351.0, 730.0, 1218.0, 28.0] | [18.28, 67.59, 63.44, 2.59] | [1218.0, 28.0] |
| 2 | `MemberRankCard` | StateGroup,Animator | [179.0, 308.0, 486.0, 400.0] | [9.32, 28.52, 25.31, 37.04] | [486.0, 400.0] |
| 2 | `OfficerRankCard` | StateGroup,Animator | [717.0, 308.0, 486.0, 400.0] | [37.34, 28.52, 25.31, 37.04] | [486.0, 400.0] |
| 2 | `DeputyHeadRankCard` | StateGroup,Animator | [1255.0, 308.0, 486.0, 400.0] | [65.36, 28.52, 25.31, 37.04] | [486.0, 400.0] |
| 2 | `BottomPanel` | CanvasRenderer,GraphicsPalette,Image | [0.0, 210.0, 1920.0, 64.0] | [0.0, 19.44, 100.0, 5.93] | [0.0, 64.0] |
| 1 | `Container` | CanvasRenderer,LayoutElement,ContentSizeFitterWrap,GraphicsPalette | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `BtExit` | HoldPointerButtonView,ClickButtonView,PointerButtonView,CompositeButtonView | [-2.38, -5.2, 80.75, 32.41] | [-0.12, -0.48, 4.21, 3.0] | [80.75, 32.41] |
| 1 | `BtHintGroup` | HoldPointerButtonView,ClickButtonView,PointerButtonView,CompositeButtonView | [-20.94, -5.2, 117.89, 32.41] | [-1.09, -0.48, 6.14, 3.0] | [117.89, 32.41] |
| 2 | `HintBg` | CanvasRenderer,GraphicsPalette,Image,StateGraphicColor | [-20.94, -5.2, 117.89, 32.41] | [-1.09, -0.48, 6.14, 3.0] | [0.0, 0.0] |
| 2 | `FakeBg` | CanvasRenderer,LayoutElementWrap,Image | [-20.94, -5.2, 117.89, 32.41] | [-1.09, -0.48, 6.14, 3.0] | [0.0, 0.0] |
| 2 | `Progress` | CanvasRenderer,LayoutElementWrap,GraphicsPalette,SlicedFilledImage | [-20.94, -5.2, 117.89, 32.41] | [-1.09, -0.48, 6.14, 3.0] | [0.0, 0.0] |
| 2 | `Frame` | CanvasRenderer,Image,CanvasGroup,LayoutElementWrap | [-26.82, -11.08, 129.8, 44.23] | [-1.4, -1.03, 6.76, 4.09] | [11.91, 11.82] |
| 2 | `Cnt` | CanvasGroup,LayoutGroupElement | [-10.94, 0.8, 97.89, 20.41] | [-0.57, 0.07, 5.1, 1.89] | [97.89, 20.41] |

### space-global_assets_all / -（根 `KeyboardMouseSetPacks`）

canvasSize=[48.0, 48.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `KeyboardMouseSetPacks` | CanvasRenderer,GraphicsPalette,Image,LayoutGroupElement | [0.0, -24.0, 48.0, 48.0] | [0.0, 0.0, 100.0, 100.0] | [48.0, 48.0] |
| 1 | `TooltipInfoButton` | PointerButtonView,LayoutElement | [20.0, -5.0, 20.0, 26.0] | [41.67, 39.58, 41.67, 54.17] | [20.0, 26.0] |
| 2 | `Image (2)` | CanvasRenderer,GraphicsPalette,Image | [27.5, 1.3, 14.0, 14.0] | [57.29, 52.71, 29.17, 29.17] | [14.0, 14.0] |
| 2 | `ToolTipContainer` | - | [340.0, 121.0, 0.0, 0.0] | [708.33, 302.08, 0.0, 0.0] | [0.0, 0.0] |
| 1 | `Timer` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,StateTextMeshProColor | [-84.0, -8.0, 100.0, 32.0] | [-175.0, 33.33, 208.33, 66.67] | [100.0, 32.0] |

### space-global_assets_all / -（根 `KeyboardMouseServerSchedule_TimePanel`）

canvasSize=[44.0, 28.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `KeyboardMouseServerSchedule_TimePanel` | RealmScheduleTimeView | [-44.0, -14.0, 44.0, 28.0] | [0.0, 0.0, 100.0, 100.0] | [44.0, 28.0] |
| 1 | `Bg_2` | CanvasRenderer,GraphicsPalette,Image | [-44.0, -14.0, 44.0, 28.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `DayText` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [-46.0, -13.0, 48.0, 28.0] | [-4.55, 3.57, 109.09, 100.0] | [48.0, 28.0] |

### space-global_assets_all / KeyboardMouseSettingsSocialTab（根 `KeyboardMouseSettingsSocialTab`）

canvasSize=[1137.0, 1032.0] renderMode=2

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `KeyboardMouseSettingsSocialTab` | VerticalLayoutGroup,ChatSettingsView,ContentSizeFitter,Canvas | [0.0, 0.0, 1137.0, 1032.0] | [0.0, 0.0, 100.0, 100.0] | [1137.0, 1032.0] |
| 1 | `StreamerSoftwareSourceName` | LayoutElementWrap,SettingsElementView,Animator,Button | [0.0, -270.0, 1137.0, 50.0] | [0.0, -26.16, 100.0, 4.84] | [1137.0, 50.0] |
| 2 | `Root` | - | [0.0, -270.0, 1137.0, 50.0] | [0.0, -26.16, 100.0, 4.84] | [0.0, 0.0] |
| 1 | `StreamerSoftwareSecret` | LayoutElementWrap,SettingsElementView,Animator,Button | [0.0, -216.0, 1137.0, 50.0] | [0.0, -20.93, 100.0, 4.84] | [1137.0, 50.0] |
| 2 | `Root` | - | [0.0, -216.0, 1137.0, 50.0] | [0.0, -20.93, 100.0, 4.84] | [0.0, 0.0] |
| 1 | `StreamerSoftwarePort` | LayoutElementWrap,SettingsElementView,Animator,Button | [0.0, -162.0, 1137.0, 50.0] | [0.0, -15.7, 100.0, 4.84] | [1137.0, 50.0] |
| 2 | `Root` | - | [0.0, -162.0, 1137.0, 50.0] | [0.0, -15.7, 100.0, 4.84] | [0.0, 0.0] |
| 1 | `StreamerSoftwareIp` | LayoutElementWrap,SettingsElementView,Animator,Button | [0.0, -108.0, 1137.0, 50.0] | [0.0, -10.47, 100.0, 4.84] | [1137.0, 50.0] |
| 2 | `Root` | - | [0.0, -108.0, 1137.0, 50.0] | [0.0, -10.47, 100.0, 4.84] | [0.0, 0.0] |
| 1 | `StreamerSoftware` | LayoutElementWrap,SettingsElementView | [0.0, -54.0, 1137.0, 50.0] | [0.0, -5.23, 100.0, 4.84] | [1137.0, 50.0] |
| 2 | `Root` | - | [0.0, -54.0, 1137.0, 50.0] | [0.0, -5.23, 100.0, 4.84] | [0.0, 0.0] |
| 1 | `StreamerModeToggle` | LayoutElementWrap,SettingsElementView | [0.0, 0.0, 1137.0, 50.0] | [0.0, 0.0, 100.0, 4.84] | [1137.0, 50.0] |
| 2 | `ErrorIcon` | CanvasRenderer,GraphicsPalette,Image | [1049.0, 6.0, 38.0, 38.0] | [92.26, 0.58, 3.34, 3.68] | [38.0, 38.0] |
| 2 | `Root` | CanvasRenderer,GraphicsPalette,Image,CanvasGroup | [0.0, 0.0, 1137.0, 50.0] | [0.0, 0.0, 100.0, 4.84] | [0.0, 0.0] |
| 1 | `StreamModeTitle` | LayoutElementWrap | [0.0, 54.0, 1137.0, 60.0] | [0.0, 5.23, 100.0, 5.81] | [1137.0, 60.0] |
| 2 | `Bg` | CanvasRenderer,GraphicsPalette,Image | [0.0, 54.0, 1137.0, 60.0] | [0.0, 5.23, 100.0, 5.81] | [0.0, 0.0] |
| 2 | `Label` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [-285.73, 62.0, 571.46, 48.0] | [-25.13, 6.01, 50.26, 4.65] | [571.46, -12.0] |
| 1 | `AutoApplyBecomeRobberInviteToggle` | LayoutElementWrap,SettingsElementView | [0.0, 118.0, 1137.0, 50.0] | [0.0, 11.43, 100.0, 4.84] | [1137.0, 50.0] |
| 2 | `ErrorIcon` | CanvasRenderer,GraphicsPalette,Image | [1049.0, 124.0, 38.0, 38.0] | [92.26, 12.02, 3.34, 3.68] | [38.0, 38.0] |
| 2 | `Root` | CanvasRenderer,GraphicsPalette,Image,CanvasGroup | [0.0, 118.0, 1137.0, 50.0] | [0.0, 11.43, 100.0, 4.84] | [0.0, 0.0] |
| 1 | `AutoApplyEnterToLocationInviteToggle` | LayoutElementWrap,SettingsElementView | [0.0, 172.0, 1137.0, 50.0] | [0.0, 16.67, 100.0, 4.84] | [1137.0, 50.0] |
| 2 | `ErrorIcon` | CanvasRenderer,GraphicsPalette,Image | [1049.0, 178.0, 38.0, 38.0] | [92.26, 17.25, 3.34, 3.68] | [38.0, 38.0] |
| 2 | `Root` | CanvasRenderer,GraphicsPalette,Image,CanvasGroup | [0.0, 172.0, 1137.0, 50.0] | [0.0, 16.67, 100.0, 4.84] | [0.0, 0.0] |
| 1 | `AutoApplyPoliceReinforcementToggle` | LayoutElementWrap,SettingsElementView | [0.0, 226.0, 1137.0, 50.0] | [0.0, 21.9, 100.0, 4.84] | [1137.0, 50.0] |
| 2 | `ErrorIcon` | CanvasRenderer,GraphicsPalette,Image | [1049.0, 232.0, 38.0, 38.0] | [92.26, 22.48, 3.34, 3.68] | [38.0, 38.0] |
| 2 | `Root` | CanvasRenderer,GraphicsPalette,Image,CanvasGroup | [0.0, 226.0, 1137.0, 50.0] | [0.0, 21.9, 100.0, 4.84] | [0.0, 0.0] |
| 1 | `SoundReceivedPrivateMessagesToggle` | LayoutElementWrap,SettingsElementView | [0.0, 280.0, 1137.0, 50.0] | [0.0, 27.13, 100.0, 4.84] | [1137.0, 50.0] |
| 2 | `ErrorIcon` | CanvasRenderer,GraphicsPalette,Image | [1049.0, 286.0, 38.0, 38.0] | [92.26, 27.71, 3.34, 3.68] | [38.0, 38.0] |
| 2 | `Root` | CanvasRenderer,GraphicsPalette,Image,CanvasGroup | [0.0, 280.0, 1137.0, 50.0] | [0.0, 27.13, 100.0, 4.84] | [0.0, 0.0] |
| 1 | `ReceivingPrivateMessagesDropdown` | LayoutElementWrap,SettingsElementView | [0.0, 172.0, 1186.0, 50.0] | [0.0, 16.67, 104.31, 4.84] | [1186.0, 50.0] |
| 2 | `Root` | - | [0.0, 172.0, 1186.0, 50.0] | [0.0, 16.67, 104.31, 4.84] | [0.0, 0.0] |
| 1 | `PostprocessBadwordsFilterToggle` | LayoutElementWrap,SettingsElementView | [0.0, 550.0, 1186.0, 50.0] | [0.0, 53.29, 104.31, 4.84] | [1186.0, 50.0] |
| 2 | `ErrorIcon` | CanvasRenderer,GraphicsPalette,Image | [1098.0, 556.0, 38.0, 38.0] | [96.57, 53.88, 3.34, 3.68] | [38.0, 38.0] |
| 2 | `Root` | CanvasRenderer,GraphicsPalette,Image,CanvasGroup | [0.0, 550.0, 1186.0, 50.0] | [0.0, 53.29, 104.31, 4.84] | [0.0, 0.0] |
| 1 | `ShowHudNotificationToggle` | LayoutElementWrap,SettingsElementView | [0.0, 334.0, 1137.0, 50.0] | [0.0, 32.36, 100.0, 4.84] | [1137.0, 50.0] |
| 2 | `ErrorIcon` | CanvasRenderer,GraphicsPalette,Image | [1049.0, 340.0, 38.0, 38.0] | [92.26, 32.95, 3.34, 3.68] | [38.0, 38.0] |
| 2 | `Root` | CanvasRenderer,GraphicsPalette,Image,CanvasGroup | [0.0, 334.0, 1137.0, 50.0] | [0.0, 32.36, 100.0, 4.84] | [0.0, 0.0] |
| 1 | `ShowMiniChatToggle` | LayoutElementWrap,SettingsElementView | [0.0, 388.0, 1137.0, 50.0] | [0.0, 37.6, 100.0, 4.84] | [1137.0, 50.0] |
| 2 | `ErrorIcon` | CanvasRenderer,GraphicsPalette,Image | [1049.0, 394.0, 38.0, 38.0] | [92.26, 38.18, 3.34, 3.68] | [38.0, 38.0] |
| 2 | `Root` | CanvasRenderer,GraphicsPalette,Image,CanvasGroup | [0.0, 388.0, 1137.0, 50.0] | [0.0, 37.6, 100.0, 4.84] | [0.0, 0.0] |
| 1 | `FilteringObsceneLanguage` | LayoutElementWrap,SettingsElementView | [0.0, 442.0, 1137.0, 50.0] | [0.0, 42.83, 100.0, 4.84] | [1137.0, 50.0] |
| 2 | `ErrorIcon` | CanvasRenderer,GraphicsPalette,Image | [1049.0, 448.0, 38.0, 38.0] | [92.26, 43.41, 3.34, 3.68] | [38.0, 38.0] |
| 2 | `Root` | CanvasRenderer,GraphicsPalette,Image,CanvasGroup | [0.0, 442.0, 1137.0, 50.0] | [0.0, 42.83, 100.0, 4.84] | [0.0, 0.0] |
| 1 | `DuplicateClanMessagesToggle` | LayoutElementWrap,SettingsElementView | [0.0, 496.0, 1137.0, 50.0] | [0.0, 48.06, 100.0, 4.84] | [1137.0, 50.0] |
| 2 | `ErrorIcon` | CanvasRenderer,GraphicsPalette,Image | [1049.0, 502.0, 38.0, 38.0] | [92.26, 48.64, 3.34, 3.68] | [38.0, 38.0] |
| 2 | `Root` | CanvasRenderer,GraphicsPalette,Image,CanvasGroup | [0.0, 496.0, 1137.0, 50.0] | [0.0, 48.06, 100.0, 4.84] | [0.0, 0.0] |
| 1 | `DuplicatePartyMessagesToggle` | LayoutElementWrap,SettingsElementView | [0.0, 550.0, 1137.0, 50.0] | [0.0, 53.29, 100.0, 4.84] | [1137.0, 50.0] |
| 2 | `ErrorIcon` | CanvasRenderer,GraphicsPalette,Image | [1049.0, 556.0, 38.0, 38.0] | [92.26, 53.88, 3.34, 3.68] | [38.0, 38.0] |
| 2 | `Root` | CanvasRenderer,GraphicsPalette,Image,CanvasGroup | [0.0, 550.0, 1137.0, 50.0] | [0.0, 53.29, 100.0, 4.84] | [0.0, 0.0] |
| 1 | `DuplicateLocationMessagesToggle` | LayoutElementWrap,SettingsElementView | [0.0, 604.0, 1137.0, 50.0] | [0.0, 58.53, 100.0, 4.84] | [1137.0, 50.0] |
| 2 | `ErrorIcon` | CanvasRenderer,GraphicsPalette,Image | [1049.0, 610.0, 38.0, 38.0] | [92.26, 59.11, 3.34, 3.68] | [38.0, 38.0] |
| 2 | `Root` | CanvasRenderer,GraphicsPalette,Image,CanvasGroup | [0.0, 604.0, 1137.0, 50.0] | [0.0, 58.53, 100.0, 4.84] | [0.0, 0.0] |
| 1 | `DuplicateSystemMessagesToggle` | LayoutElementWrap,SettingsElementView | [0.0, 658.0, 1137.0, 50.0] | [0.0, 63.76, 100.0, 4.84] | [1137.0, 50.0] |
| 2 | `ErrorIcon` | CanvasRenderer,GraphicsPalette,Image | [1049.0, 664.0, 38.0, 38.0] | [92.26, 64.34, 3.34, 3.68] | [38.0, 38.0] |
| 2 | `Root` | CanvasRenderer,GraphicsPalette,Image,CanvasGroup | [0.0, 658.0, 1137.0, 50.0] | [0.0, 63.76, 100.0, 4.84] | [0.0, 0.0] |
| 1 | `DisplayingMessagesGeneralDropdown` | LayoutElementWrap,SettingsElementView | [0.0, 712.0, 1137.0, 50.0] | [0.0, 68.99, 100.0, 4.84] | [1137.0, 50.0] |
| 2 | `Root` | - | [0.0, 712.0, 1137.0, 50.0] | [0.0, 68.99, 100.0, 4.84] | [0.0, 0.0] |
| 1 | `InvitationsToTheClan` | LayoutElementWrap,SettingsElementView | [0.0, 766.0, 1137.0, 50.0] | [0.0, 74.22, 100.0, 4.84] | [1137.0, 50.0] |
| 2 | `Root` | - | [0.0, 766.0, 1137.0, 50.0] | [0.0, 74.22, 100.0, 4.84] | [0.0, 0.0] |
| 1 | `InvitationsToTheGroup` | LayoutElementWrap,SettingsElementView | [0.0, 820.0, 1137.0, 50.0] | [0.0, 79.46, 100.0, 4.84] | [1137.0, 50.0] |
| 2 | `Root` | - | [0.0, 820.0, 1137.0, 50.0] | [0.0, 79.46, 100.0, 4.84] | [0.0, 0.0] |
| 1 | `FriendRequests` | LayoutElementWrap,SettingsElementView | [0.0, 874.0, 1137.0, 50.0] | [0.0, 84.69, 100.0, 4.84] | [1137.0, 50.0] |
| 2 | `Root` | - | [0.0, 874.0, 1137.0, 50.0] | [0.0, 84.69, 100.0, 4.84] | [0.0, 0.0] |
| 1 | `PrivateChatFilter` | LayoutElementWrap,SettingsElementView | [0.0, 928.0, 1137.0, 50.0] | [0.0, 89.92, 100.0, 4.84] | [1137.0, 50.0] |
| 2 | `Root` | - | [0.0, 928.0, 1137.0, 50.0] | [0.0, 89.92, 100.0, 4.84] | [0.0, 0.0] |
| 1 | `BtBlacklist` | LayoutElementWrap,SettingsElementView,Animator,Button | [0.0, 982.0, 1137.0, 50.0] | [0.0, 95.16, 100.0, 4.84] | [1137.0, 50.0] |
| 2 | `Root` | - | [0.0, 982.0, 1137.0, 50.0] | [0.0, 95.16, 100.0, 4.84] | [0.0, 0.0] |

### space-global_assets_all / -（根 `KeybordMouseTutorialFinishDialogView`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `KeybordMouseTutorialFinishDialogView` | TutorialFinishDialogView,Animation | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `BgBlurButtonClose` | CanvasRenderer,GraphicsPalette,Image,Button | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `Content` | - | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `Back` | CanvasRenderer,Image,Mask,CanvasGroup | [-10.0, 246.0, 1940.0, 588.0] | [-0.52, 22.78, 101.04, 54.44] | [20.0, 588.0] |
| 2 | `TextGroup` | CanvasGroup,LayoutGroupElement | [1160.0, 377.12, 600.0, 365.76] | [60.42, 34.92, 31.25, 33.87] | [600.0, 365.76] |
| 2 | `BottomPanel` | CanvasRenderer,GraphicsPalette,Image,CanvasGroup | [-10.0, 246.0, 1940.0, 64.0] | [-0.52, 22.78, 101.04, 5.93] | [20.0, 64.0] |
| 1 | `Container` | CanvasRenderer,GraphicsPalette,Image,LayoutElement | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `BtExit` | CanvasGroup | [-35.52, -8.05, 147.03, 41.1] | [-1.85, -0.75, 7.66, 3.81] | [147.03, 41.1] |

### space-global_assets_all / -（根 `TouchBattlePassPremiumDialog`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TouchBattlePassPremiumDialog` | BattlePassPremiumDialogView | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `BgBlur` | CanvasRenderer,GraphicsPalette,Image,Button | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `Root` | - | [274.5, 138.0, 1371.0, 804.0] | [14.3, 12.78, 71.41, 74.44] | [1371.0, 804.0] |
| 2 | `PanelPremium` | CanvasRenderer,Image,GraphicsPalette,Mask | [273.5, 138.0, 670.0, 804.0] | [14.24, 12.78, 34.9, 74.44] | [670.0, 804.0] |
| 2 | `PanelPremiumPlus` | CanvasRenderer,Image,GraphicsPalette,Mask | [976.5, 138.0, 670.0, 804.0] | [50.86, 12.78, 34.9, 74.44] | [670.0, 804.0] |
| 1 | `Back` | - | [136.0, 952.0, 1220.32, 64.0] | [7.08, 88.15, 63.56, 5.93] | [1220.32, 64.0] |
| 2 | `BackButton` | CanvasRenderer,GraphicsPalette,Image,LayoutGroupElement | [136.0, 955.75, 179.76, 56.51] | [7.08, 88.49, 9.36, 5.23] | [179.76, 56.51] |
| 1 | `Header` | BattlePassSeasonHeaderView | [166.0, 859.0, 370.0, 81.0] | [8.65, 79.54, 19.27, 7.5] | [370.0, 81.0] |
| 2 | `Timer` | StateGroup | [116.0, 895.0, 100.0, 30.0] | [6.04, 82.87, 5.21, 2.78] | [100.0, 30.0] |
| 2 | `Title` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [166.0, 845.5, 400.0, 50.0] | [8.65, 78.29, 20.83, 4.63] | [400.0, 50.0] |

### space-global_assets_all / -（根 `TouchMailErrorText`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TouchMailErrorText` | MailDialogErrorLabelView,CanvasRenderer,GraphicsPalette,TextMeshProUGUI | [0.0, 0.0, 0.0, 0.0] | - | [0.0, 0.0] |
| 1 | `Image` | CanvasRenderer,GraphicsPalette,Image | [0.0, -10.0, 20.0, 20.0] | - | [20.0, 20.0] |

### space-global_assets_all / -（根 `KeyboardMouseSettlementCard`）

canvasSize=[364.0, 604.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `KeyboardMouseSettlementCard` | CanvasRenderer,SettlementCardView | [-182.0, -302.0, 364.0, 604.0] | [0.0, 0.0, 100.0, 100.0] | [364.0, 604.0] |
| 1 | `Active` | StateGameObject | [-182.0, -302.0, 364.0, 604.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `Bg` | CanvasRenderer,GraphicsPalette,Image | [-182.0, -302.0, 364.0, 604.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `Header` | - | [-182.0, 198.0, 364.0, 104.0] | [0.0, 82.78, 100.0, 17.22] | [0.0, 104.0] |
| 2 | `Image_Settlements` | CanvasRenderer,GraphicsPalette,Image,StateImage | [-182.0, 58.0, 364.0, 140.0] | [0.0, 59.6, 100.0, 23.18] | [0.0, 140.0] |
| 2 | `BuildingGoup` | StateGroup | [-156.32, -232.18, 311.82, 276.56] | [7.05, 11.56, 85.66, 45.79] | [311.82, 276.56] |
| 2 | `TimerGroup` | StateGroup | [-162.0, -70.0, 324.0, 108.0] | [5.49, 38.41, 89.01, 17.88] | [-40.0, 108.0] |
| 1 | `Empty` | StateGameObject | [-182.0, -302.0, 364.0, 604.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `BG` | CanvasRenderer,GraphicsPalette,Image | [-182.0, -302.0, 364.0, 604.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `Image` | CanvasRenderer,GraphicsPalette,Image | [-32.0, 37.9, 64.0, 40.0] | [41.21, 56.28, 17.58, 6.62] | [64.0, 40.0] |
| 2 | `Decor` | CanvasRenderer,GraphicsPalette,Image | [-52.87, 37.9, 105.74, 105.74] | [35.47, 56.28, 29.05, 17.51] | [105.74, 105.74] |
| 2 | `Text (TMP) (1)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [-157.79, -222.22, 315.57, 222.23] | [6.65, 13.21, 86.7, 36.79] | [315.57, 222.23] |

### space-global_assets_all / -（根 `TouchMailListItem`）

canvasSize=[500.0, 100.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TouchMailListItem` | MailDialogListItemView,CanvasRenderer,GraphicsPalette,Image | [-250.0, -50.0, 500.0, 100.0] | [0.0, 0.0, 100.0, 100.0] | [500.0, 100.0] |
| 1 | `SelectedShadow` | CanvasRenderer,GraphicsPalette,Image,StateGameObject | [-256.0, -56.0, 512.0, 112.0] | [-1.2, -6.0, 102.4, 112.0] | [12.0, 12.0] |
| 1 | `TouchNotificationNew` | NewContentIndicatorView,StateGroup | [214.0, 14.0, 60.0, 60.0] | [92.8, 64.0, 12.0, 60.0] | [60.0, 60.0] |
| 2 | `DefaultContent` | Animator | [214.0, 14.0, 60.0, 60.0] | [92.8, 64.0, 12.0, 60.0] | [0.0, 0.0] |
| 1 | `TitleText` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,StateGraphicColor | [-240.0, -7.0, 600.0, 50.0] | [2.0, 43.0, 120.0, 50.0] | [600.0, 50.0] |
| 2 | `RealmIcon` | CanvasRenderer,GraphicsPalette,Image,StateGraphicColor | [-274.0, 2.0, 32.0, 32.0] | [-4.8, 52.0, 6.4, 32.0] | [32.0, 32.0] |
| 1 | `ReceivedTime` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [151.0, -7.0, 90.0, 50.0] | [80.2, 43.0, 18.0, 50.0] | [90.0, 50.0] |
| 1 | `ExpirationTimer` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [-490.0, -26.5, 500.0, 25.0] | [-48.0, 23.5, 100.0, 25.0] | [500.0, 25.0] |
| 1 | `AttachmentLayout` | HorizontalLayoutGroupWrap | [-103.0, -40.0, 343.0, 48.0] | [29.4, 10.0, 68.6, 48.0] | [343.0, 48.0] |
| 1 | `SelectButton` | CanvasRenderer,Image,ClickButtonView,Button | [-250.0, -50.0, 500.0, 100.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |

### space-global_assets_all / -（根 `Logo_WaveAnimation`）

canvasSize=[360.0, 180.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `Logo_WaveAnimation` | CanvasRenderer,GraphicsPalette,Image,Animator | [0.0, 0.0, 360.0, 180.0] | [0.0, 0.0, 100.0, 100.0] | [360.0, 180.0] |

### space-global_assets_all / -（根 `KeyboardPersonalCodexNotification`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `KeyboardPersonalCodexNotification` | PersonalNotificationView,ClickButtonView,Button,Animation | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `NotificationBig` | CanvasRenderer,GraphicsPalette,Image,CanvasGroup | [841.0, 132.0, 238.0, 36.0] | [43.8, 12.22, 12.4, 3.33] | [238.0, 36.0] |
| 2 | `Decor` | CanvasRenderer,Image | [811.94, 132.0, 298.36, 36.0] | [42.29, 12.22, 15.54, 3.33] | [298.36, 36.0] |
| 2 | `Text` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI | [841.0, 132.0, 238.0, 35.88] | [43.8, 12.22, 12.4, 3.32] | [0.0, -0.12] |
| 2 | `Icon` | CanvasRenderer,GraphicsPalette,Image | [845.3, 133.94, 32.0, 32.0] | [44.03, 12.4, 1.67, 2.96] | [32.0, 32.0] |
| 1 | `NotificationMini` | CanvasRenderer,GraphicsPalette,Image,CanvasGroup | [942.0, 132.0, 36.0, 36.0] | [49.06, 12.22, 1.88, 3.33] | [36.0, 36.0] |
| 2 | `Icon` | CanvasRenderer,GraphicsPalette,Image | [944.0, 134.0, 32.0, 32.0] | [49.17, 12.41, 1.67, 2.96] | [32.0, 32.0] |

### space-global_assets_all / -（根 `KeyboardMouseClanShowdownListItem`）

canvasSize=[547.0, 222.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `KeyboardMouseClanShowdownListItem` | ClanShowdownLineView,StateGroup,StateGroup,LayoutElement | [-33.5, -969.0, 547.0, 222.0] | [0.0, 0.0, 100.0, 100.0] | [547.0, 222.0] |
| 1 | `Bg` | CanvasRenderer,GraphicsPalette,Image | [-33.5, -969.0, 547.0, 222.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `Info` | CanvasRenderer,GraphicsPalette,Image | [-33.5, -829.0, 547.0, 82.0] | [0.0, 63.06, 100.0, 36.94] | [0.0, 82.0] |
| 2 | `InfoGroup` | HorizontalLayoutGroup | [-9.0, -776.0, 307.78, 20.0] | [4.48, 86.94, 56.27, 9.01] | [307.78, 20.0] |
| 2 | `BusinessName` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [29.9, -816.0, 348.0, 40.0] | [11.59, 68.92, 63.62, 18.02] | [348.0, 40.0] |
| 2 | `DateTime` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizedDateView | [427.5, -794.0, 72.0, 38.0] | [84.28, 78.83, 13.16, 17.12] | [72.0, 38.0] |
| 1 | `DecorLine` | CanvasRenderer,GraphicsPalette,Image,StateGraphicColor | [-33.5, -969.0, 6.0, 222.0] | [0.0, 0.0, 1.1, 100.0] | [6.0, 0.0] |
| 1 | `Label` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [58.5, -860.0, 348.0, 20.0] | [16.82, 49.1, 63.62, 9.01] | [348.0, 20.0] |
| 1 | `IconGroup` | - | [-15.5, -897.5, 62.0, 62.0] | [3.29, 32.21, 11.33, 27.93] | [62.0, 62.0] |
| 2 | `Icon` | CanvasRenderer,GraphicsPalette,Image,StateImage | [-11.0, -893.0, 53.0, 53.0] | [4.11, 34.23, 9.69, 23.87] | [53.0, 53.0] |
| 2 | `Decor` | CanvasRenderer,GraphicsPalette,Image,StateGraphicColor | [-15.5, -897.5, 62.0, 23.0] | [3.29, 32.21, 11.33, 10.36] | [62.0, 23.0] |
| 2 | `TeamCapacity` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI | [-15.5, -897.5, 62.0, 23.0] | [3.29, 32.21, 11.33, 10.36] | [62.0, 23.0] |
| 1 | `SyndicateName` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [58.5, -893.0, 348.0, 28.0] | [16.82, 34.23, 63.62, 12.61] | [348.0, 28.0] |
| 1 | `LoadingIcon` | LoadingView,StateGameObject | [225.0, -949.0, 30.0, 30.0] | [47.26, 9.01, 5.48, 13.51] | [30.0, 30.0] |
| 2 | `Icon` | CanvasRenderer,GraphicsPalette,Image,RotateTweenAnimation | [227.0, -947.0, 26.0, 26.0] | [47.62, 9.91, 4.75, 11.71] | [26.0, 26.0] |
| 1 | `ButtonBattle` | CanvasRenderer,GraphicsPalette,Image,Button | [-15.5, -955.0, 515.0, 42.0] | [3.29, 6.31, 94.15, 18.92] | [-32.0, 42.0] |
| 2 | `Root` | - | [-15.5, -955.0, 515.0, 42.0] | [3.29, 6.31, 94.15, 18.92] | [0.0, 0.0] |
| 1 | `TimerPanel` | CanvasRenderer,GraphicsPalette,Image,StateGameObject | [-15.5, -955.0, 515.0, 42.0] | [3.29, 6.31, 94.15, 18.92] | [-32.0, 42.0] |
| 2 | `WaitForAppointmentTimer` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [-15.5, -955.0, 515.0, 42.0] | [3.29, 6.31, 94.15, 18.92] | [0.0, 0.0] |
| 1 | `BattlePanel` | StateGameObject,CanvasRenderer,GraphicsPalette,Image | [-9.5, -955.0, 509.0, 42.0] | [4.39, 6.31, 93.05, 18.92] | [-38.0, 42.0] |
| 2 | `Text` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,ContentSizeFitter | [199.99, -949.0, 90.02, 30.0] | [42.69, 9.01, 16.46, 13.51] | [90.02, 30.0] |

### space-global_assets_all / -（根 `KeyboardMouseItemLayoutDialogView`）

canvasSize=[160.0, 100.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `KeyboardMouseItemLayoutDialogView` | CanvasRenderer,GraphicsPalette,Image,PointerButtonView | [38.0, -215.0, 160.0, 100.0] | [0.0, 0.0, 100.0, 100.0] | [160.0, 100.0] |
| 1 | `Root` | - | [38.0, -215.0, 160.0, 100.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `Bg` | CanvasRenderer,GraphicsPalette,Image | [38.0, -215.0, 160.0, 100.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `RarityGradient` | CanvasRenderer,GraphicsPalette,Image,StateGraphicColor | [38.0, -215.0, 160.0, 100.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `Background` | CanvasRenderer,GraphicsPalette,Image | [38.0, -215.0, 160.0, 100.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `Price` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI | [48.45, -209.04, 142.0, 20.0] | [6.53, 5.96, 88.75, 20.0] | [-18.0, 20.0] |
| 2 | `LoadingIconDark` | LoadingView,StateGameObject | [105.0, -178.0, 26.0, 26.0] | [41.88, 37.0, 16.25, 26.0] | [26.0, 26.0] |

### space-global_assets_all / -（根 `TouchServerSchedule_TimePanel`）

canvasSize=[44.0, 28.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TouchServerSchedule_TimePanel` | RealmScheduleTimeView | [-44.0, -14.0, 44.0, 28.0] | [0.0, 0.0, 100.0, 100.0] | [44.0, 28.0] |
| 1 | `Bg_2` | CanvasRenderer,GraphicsPalette,Image | [-44.0, -14.0, 44.0, 28.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `DayText` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [-46.0, -13.0, 48.0, 28.0] | [-4.55, 3.57, 109.09, 100.0] | [48.0, 28.0] |

### space-global_assets_all / -（根 `TouchCurrencies`）

canvasSize=[1000.0, 60.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TouchCurrencies` | LayoutGroupElement,CurrenciesView,StateRectTransform | [-136.0, -66.0, 1000.0, 60.0] | [0.0, 0.0, 100.0, 100.0] | [1000.0, 60.0] |
| 1 | `GameObject` | HorizontalLayoutGroupWrap | [-136.0, -63.51, 1000.0, 57.51] | [0.0, 4.15, 100.0, 95.85] | [1000.0, 57.51] |
| 2 | `TouchDirtyCashContainer` | MoneyView,StateGroup,StateRectTransform,LayoutGroupElement | [441.35, -115.51, 182.65, 57.51] | [57.74, -82.52, 18.26, 95.85] | [182.65, 57.51] |
| 2 | `TouchTermImprisonment` | LayoutGroupElement,TermImprisonmentView | [-219.64, -121.02, 83.64, 57.51] | [-8.36, -91.7, 8.36, 95.85] | [83.64, 57.51] |
| 2 | `TouchHardValue` | MoneyView,StateGroup,LayoutGroupElement,StateGroup | [-307.64, -121.02, 171.64, 57.51] | [-17.16, -91.7, 17.16, 95.85] | [171.64, 57.51] |
| 2 | `TouchPoliceCurrency` | MoneyView,StateGroup,StateRectTransform,LayoutGroupElement | [198.48, -63.51, 168.46, 57.51] | [33.45, 4.15, 16.85, 95.85] | [168.46, 57.51] |
| 2 | `TouchClanCashCurrency` | LayoutGroupElement,MoneyView,StateGroup,StateRectTransform | [382.94, -63.51, 282.72, 57.51] | [51.89, 4.15, 28.27, 95.85] | [282.72, 57.51] |
| 2 | `TouchCleanCashContainer` | MoneyView,StateGroup,StateRectTransform,LayoutGroupElement | [441.35, -115.51, 182.65, 57.51] | [57.74, -82.52, 18.26, 95.85] | [182.65, 57.51] |
| 2 | `TouchBattlePassCurrencyContainer` | StateGroup,StateRectTransform,LayoutGroupElement,StateGroup | [441.35, -115.51, 182.65, 57.51] | [57.74, -82.52, 18.26, 95.85] | [182.65, 57.51] |

### space-global_assets_all / -（根 `TouchPersonalBlock`）

canvasSize=[1384.0, 80.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TouchPersonalBlock` | LayoutElementWrap,PrivateChatContactView | [0.0, 0.0, 1384.0, 80.0] | [0.0, 0.0, 100.0, 100.0] | [1384.0, 80.0] |
| 1 | `Bg` | CanvasRenderer,GraphicsPalette,Image,StateGraphicColor | [0.0, 0.0, 1384.0, 80.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `TouchButtonButtonIcon` | CanvasRenderer,GraphicsPalette,Image,Button | [1304.0, 0.0, 80.0, 80.0] | [94.22, 0.0, 5.78, 100.0] | [80.0, 0.0] |
| 2 | `Root` | - | [1304.0, 0.0, 80.0, 80.0] | [94.22, 0.0, 5.78, 100.0] | [0.0, 0.0] |
| 1 | `Decor` | CanvasRenderer,GraphicsPalette,Image | [0.0, 0.0, 6.0, 80.0] | [0.0, 0.0, 0.43, 100.0] | [6.0, 0.0] |
| 1 | `Icon` | CanvasRenderer,GraphicsPalette,Image | [22.0, 18.0, 44.0, 44.0] | [1.59, 22.5, 3.18, 55.0] | [44.0, 44.0] |
| 1 | `Nickname` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI | [84.0, 0.0, 1204.0, 80.0] | [6.07, 0.0, 86.99, 100.0] | [-180.0, 0.0] |
| 1 | `Notification` | CanvasRenderer,GraphicsPalette,Image,StateGraphicColor | [1365.0, 61.0, 16.0, 16.0] | [98.63, 76.25, 1.16, 20.0] | [16.0, 16.0] |

### space-global_assets_all / -（根 `KeyboardMouseSettingsDialog`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `KeyboardMouseSettingsDialog` | CanvasRenderer,KeyboardMouseSettingsView,GraphicsPalette,Image | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `Vignette` | CanvasRenderer | [-1200.0, 0.0, 4320.0, 1080.0] | [-62.5, 0.0, 225.0, 100.0] | [2400.0, 0.0] |
| 2 | `Line1` | CanvasRenderer,Image | [2260.0, 0.0, 860.0, 1080.0] | [117.71, 0.0, 44.79, 100.0] | [-1300.0, 0.0] |
| 2 | `Line2` | CanvasRenderer,Image | [-1200.0, 0.0, 860.0, 1080.0] | [-62.5, 0.0, 44.79, 100.0] | [-1300.0, 0.0] |
| 2 | `Grad2` | CanvasRenderer,Image | [-360.0, 0.0, 360.0, 1080.0] | [-18.75, 0.0, 18.75, 100.0] | [360.0, 0.0] |
| 2 | `Image (1)` | CanvasRenderer,Image | [1560.0, 0.0, 360.0, 1080.0] | [81.25, 0.0, 18.75, 100.0] | [360.0, 0.0] |
| 1 | `Decor` | CanvasRenderer,GraphicsPalette,Image | [257.49, -20.0, 1381.02, 1100.0] | [13.41, -1.85, 71.93, 101.85] | [-538.98, 20.0] |
| 1 | `BgText` | - | [38.0, 490.0, 1882.0, 534.0] | [1.98, 45.37, 98.02, 49.44] | [-38.0, -546.0] |
| 2 | `White` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [49.7, 540.8, 1748.93, 600.0] | [2.59, 50.07, 91.09, 55.56] | [1748.93, 600.0] |
| 2 | `Stroke` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [769.53, 207.0, 1748.93, 600.0] | [40.08, 19.17, 91.09, 55.56] | [1748.93, 600.0] |
| 1 | `Bg (1)` | CanvasRenderer,GraphicsPalette,Image,LayoutElement | [0.0, 0.0, 1920.0, 54.0] | [0.0, 0.0, 100.0, 5.0] | [0.0, 54.0] |
| 1 | `Container` | CanvasRenderer,GraphicsPalette,Image,LayoutElement | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `TitleMain` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [40.97, 965.4, 1213.03, 73.41] | [2.13, 89.39, 63.18, 6.8] | [1213.03, 73.41] |
| 2 | `Container` | CanvasRenderer,Image | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [1920.0, 0.0] |
| 2 | `KeyboardMouseBottomPanel` | CanvasRenderer | [0.0, -27.0, 1920.0, 54.0] | [0.0, -2.5, 100.0, 5.0] | [0.0, 54.0] |

### space-global_assets_all / -（根 `TouchMailDialog`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TouchMailDialog` | MailDialogView,CanvasRenderer,GraphicsPalette,Image | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `BgText` | - | [38.0, 490.0, 1882.0, 534.0] | [1.98, 45.37, 98.02, 49.44] | [-38.0, -546.0] |
| 2 | `White` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [50.0, 540.0, 1748.0, 600.0] | [2.6, 50.0, 91.04, 55.56] | [1748.0, 600.0] |
| 2 | `Stroke` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [770.0, 207.0, 1748.0, 600.0] | [40.1, 19.17, 91.04, 55.56] | [1748.0, 600.0] |
| 1 | `Root` | CanvasRenderer,GraphicsPalette,Image,LayoutElement | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `MainTitle` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [130.0, 955.0, 1700.0, 70.0] | [6.77, 88.43, 88.54, 6.48] | [1700.0, 70.0] |
| 2 | `ContentContainer` | - | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |

### space-global_assets_all / KeyboardMouseSettingsControlsTab（根 `KeyboardMouseSettingsControlsTab`）

canvasSize=[1920.0, 1080.0] renderMode=2

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `KeyboardMouseSettingsControlsTab` | VerticalLayoutGroupWrap,ContentSizeFitterWrap,Canvas,GraphicRaycaster | [0.0, 0.0, 0.0, 0.0] | - | [0.0, 0.0] |
| 1 | `ControlBinderContainer` | VerticalLayoutGroupWrap,ContentSizeFitterWrap,ControlBinderPanelView | [0.0, -4370.0, 1137.0, 3884.0] | - | [1137.0, 3884.0] |
| 2 | `KeyboardMouseControlInteractionUse` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -4370.0, 1137.0, 50.0] | - | [1137.0, 50.0] |
| 2 | `KeyboardMouseTitle (5)` | LayoutElementWrap | [0.0, -4316.0, 1137.0, 60.0] | - | [1137.0, 60.0] |
| 2 | `KeyboardMouseControlOtherEmotion (5)` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -4388.0, 1137.0, 50.0] | - | [1137.0, 50.0] |
| 2 | `KeyboardMouseControlOtherEmotion (6)` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -3722.0, 1138.82, 50.0] | - | [1138.82, 50.0] |
| 2 | `KeyboardMouseControlOtherEmotion (3)` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -3560.0, 1138.82, 50.0] | - | [1138.82, 50.0] |
| 2 | `KeyboardMouseControlOtherEmotion (4)` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -3614.0, 1138.82, 50.0] | - | [1138.82, 50.0] |
| 2 | `KeyboardMouseControlOtherEmotion (2)` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -3506.0, 1138.82, 50.0] | - | [1138.82, 50.0] |
| 2 | `KeyboardMouseControlOtherEmotion (1)` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -3452.0, 1138.82, 50.0] | - | [1138.82, 50.0] |
| 2 | `KeyboardMouseControlOtherEmotionalWheel` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -4252.0, 1137.0, 50.0] | - | [1137.0, 50.0] |
| 2 | `KeyboardMouseControlOtherConflictWindow` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -4370.0, 0.0, 0.0] | - | [0.0, 0.0] |
| 2 | `KeyboardMouseControlOtherGvgWindow` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -4198.0, 1137.0, 50.0] | - | [1137.0, 50.0] |
| 2 | `KeyboardMouseControlOtherGuildWindow` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -4144.0, 1137.0, 50.0] | - | [1137.0, 50.0] |
| 2 | `KeyboardMouseControlOtherGroupWindow` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -4090.0, 1137.0, 50.0] | - | [1137.0, 50.0] |
| 2 | `KeyboardMouseControlOtherQuickMark` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -3398.0, 1138.82, 50.0] | - | [1138.82, 50.0] |
| 2 | `KeyboardMouseControlOtherSwitchChatBack` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -3290.0, 1138.82, 50.0] | - | [1138.82, 50.0] |
| 2 | `KeyboardMouseControlOtherOpenMail` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -3568.0, 1138.82, 50.0] | - | [1138.82, 50.0] |
| 2 | `KeyboardMouseControlOtherOpenVendorTree` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -3568.0, 1138.82, 50.0] | - | [1138.82, 50.0] |
| 2 | `KeyboardMouseControlOtherOpenBuffPanel` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -4036.0, 1137.0, 50.0] | - | [1137.0, 50.0] |
| 2 | `KeyboardMouseControlOtherVoiceChat` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -3982.0, 1137.0, 50.0] | - | [1137.0, 50.0] |
| 2 | `KeyboardMouseControlOtherOpenChat` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -3928.0, 1137.0, 50.0] | - | [1137.0, 50.0] |
| 2 | `KeyboardMouseControlOtherOpenCodex` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -3874.0, 1137.0, 50.0] | - | [1137.0, 50.0] |
| 2 | `KeyboardMouseControlOtherSideMenu` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -4370.0, 0.0, 0.0] | - | [0.0, 0.0] |
| 2 | `KeyboardMouseControlOtherZoom` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -3128.0, 1138.82, 50.0] | - | [1138.82, 50.0] |
| 2 | `KeyboardMouseControlOtherOpenMap` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -3820.0, 1137.0, 50.0] | - | [1137.0, 50.0] |
| 2 | `KeyboardMouseControlOtherSplitOnDrop` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -3766.0, 1137.0, 50.0] | - | [1137.0, 50.0] |
| 2 | `KeyboardMouseControlBecomeRobber` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -3712.0, 1137.0, 50.0] | - | [1137.0, 50.0] |
| 2 | `KeyboardMouseControlOtherTransferHold` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -3288.0, 1138.82, 50.0] | - | [1138.82, 50.0] |
| 2 | `KeyboardMouseControlOtherDeleteHold` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -3288.0, 1138.82, 50.0] | - | [1138.82, 50.0] |
| 2 | `KeyboardMouseControlFastInventoryMove` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -3658.0, 1137.0, 50.0] | - | [1137.0, 50.0] |
| 2 | `KeyboardMouseControlOtherOpenInventory` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -3604.0, 1137.0, 50.0] | - | [1137.0, 50.0] |
| 2 | `KeyboardMouseControlOtherSwitchChatForward` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -3236.0, 1138.82, 50.0] | - | [1138.82, 50.0] |
| 2 | `KeyboardMouseControlOtherConfirm` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -2912.0, 1138.82, 50.0] | - | [1138.82, 50.0] |
| 2 | `KeyboardMouseControlOtherCancel` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -3120.0, 1138.82, 50.0] | - | [1138.82, 50.0] |
| 2 | `KeyboardMouseTitle (4)` | LayoutElementWrap | [0.0, -3550.0, 1137.0, 60.0] | - | [1137.0, 60.0] |
| 2 | `KeyboardMouseControlHelicopterForwardAltGTA` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -3486.0, 1137.0, 50.0] | - | [1137.0, 50.0] |
| 2 | `KeyboardMouseControlHelicopterBackwardGTA` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -3432.0, 1137.0, 50.0] | - | [1137.0, 50.0] |
| 2 | `KeyboardMouseControlHelicopterForwardGTA` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -3378.0, 1137.0, 50.0] | - | [1137.0, 50.0] |
| 2 | `KeyboardMouseControlHelicopterRightGTA` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -3324.0, 1137.0, 50.0] | - | [1137.0, 50.0] |
| 2 | `KeyboardMouseControlHelicopterLeftGTA` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -3270.0, 1137.0, 50.0] | - | [1137.0, 50.0] |
| 2 | `KeyboardMouseControlHelicopterRotateRightGTA` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -3216.0, 1137.0, 50.0] | - | [1137.0, 50.0] |
| 2 | `KeyboardMouseControlHelicopterRotateLeftGTA` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -3162.0, 1137.0, 50.0] | - | [1137.0, 50.0] |
| 2 | `KeyboardMouseControlHelicopterDownGTA` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -3108.0, 1137.0, 50.0] | - | [1137.0, 50.0] |
| 2 | `KeyboardMouseControlHelicopterUpGTA` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -3054.0, 1137.0, 50.0] | - | [1137.0, 50.0] |
| 2 | `KeyboardMouseTitle (3)` | LayoutElementWrap | [0.0, -3000.0, 1137.0, 60.0] | - | [1137.0, 60.0] |
| 2 | `KeyboardMouseControlHelicopterFreeCamera` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -2936.0, 1137.0, 50.0] | - | [1137.0, 50.0] |
| 2 | `KeyboardMouseControlHelicopterBackwardCod` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -2882.0, 1137.0, 50.0] | - | [1137.0, 50.0] |
| 2 | `KeyboardMouseControlHelicopterForwardCod` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -2828.0, 1137.0, 50.0] | - | [1137.0, 50.0] |
| 2 | `KeyboardMouseControlHelicopterRightCod` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -2774.0, 1137.0, 50.0] | - | [1137.0, 50.0] |
| 2 | `KeyboardMouseControlHelicopterLeftCod` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -2720.0, 1137.0, 50.0] | - | [1137.0, 50.0] |
| 2 | `KeyboardMouseControlHelicopterDownCod` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -2666.0, 1137.0, 50.0] | - | [1137.0, 50.0] |
| 2 | `KeyboardMouseControlHelicopterUpCod` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -2612.0, 1137.0, 50.0] | - | [1137.0, 50.0] |
| 2 | `KeyboardMouseTitle (6)` | LayoutElementWrap | [0.0, -2558.0, 1137.0, 60.0] | - | [1137.0, 60.0] |
| 2 | `KeyboardMouseControlRadio` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -2494.0, 1137.0, 50.0] | - | [1137.0, 50.0] |
| 2 | `KeyboardMouseControlPoliceSiren` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -2440.0, 1137.0, 50.0] | - | [1137.0, 50.0] |
| 2 | `KeyboardMouseControlCarHong` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -2386.0, 1137.0, 50.0] | - | [1137.0, 50.0] |
| 2 | `KeyboardMouseControlCarHandbreaker` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -2332.0, 1137.0, 50.0] | - | [1137.0, 50.0] |
| 2 | `KeyboardMouseControlCarRight` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -2278.0, 1137.0, 50.0] | - | [1137.0, 50.0] |
| 2 | `KeyboardMouseControlCarLeft` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -2224.0, 1137.0, 50.0] | - | [1137.0, 50.0] |
| 2 | `KeyboardMouseControlCarBackWard` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -2170.0, 1137.0, 50.0] | - | [1137.0, 50.0] |
| 2 | `KeyboardMouseControlCarForward` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -2116.0, 1137.0, 50.0] | - | [1137.0, 50.0] |
| 2 | `KeyboardMouseTitle (2)` | LayoutElementWrap | [0.0, -2062.0, 1137.0, 60.0] | - | [1137.0, 60.0] |
| 2 | `KeyboardMouseControlDropCargo` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -1998.0, 1137.0, 50.0] | - | [1137.0, 50.0] |
| 2 | `KeyboardMouseControlBindingsPingMark` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -1944.0, 1137.0, 50.0] | - | [1137.0, 50.0] |
| 2 | `KeyboardMouseControlBindingsBolard` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -1890.0, 1137.0, 50.0] | - | [1137.0, 50.0] |
| 2 | `KeyboardMouseControlBindingsOfferBribe` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -1928.0, 1138.82, 50.0] | - | [1138.82, 50.0] |
| 2 | `KeyboardMouseControlBindingsSurrender` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -1836.0, 1137.0, 50.0] | - | [1137.0, 50.0] |
| 2 | `KeyboardMouseControlBindingsAttack` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -1782.0, 1137.0, 50.0] | - | [1137.0, 50.0] |
| 2 | `KeyboardMouseControlBindingsRemoveWeapon` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -1728.0, 1137.0, 50.0] | - | [1137.0, 50.0] |
| 2 | `KeyboardMouseControlBindingsPrevSlot` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -1674.0, 1137.0, 50.0] | - | [1137.0, 50.0] |
| 2 | `KeyboardMouseControlBindingsNextSlot` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -1620.0, 1137.0, 50.0] | - | [1137.0, 50.0] |
| 2 | `KeyboardMouseControlBindingsQuickSlot (3)` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -1566.0, 1137.0, 50.0] | - | [1137.0, 50.0] |
| 2 | `KeyboardMouseControlBindingsQuickSlot (2)` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -1512.0, 1137.0, 50.0] | - | [1137.0, 50.0] |
| 2 | `KeyboardMouseControlBindingsQuickSlot (1)` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -1458.0, 1137.0, 50.0] | - | [1137.0, 50.0] |
| 2 | `KeyboardMouseControlBindingsQuickSlot` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -1404.0, 1137.0, 50.0] | - | [1137.0, 50.0] |
| 2 | `KeyboardMouseControlBindingsWeapon2` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -1350.0, 1137.0, 50.0] | - | [1137.0, 50.0] |
| 2 | `KeyboardMouseControlBindingsWeapon1` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -1296.0, 1137.0, 50.0] | - | [1137.0, 50.0] |
| 2 | `KeyboardMouseControlBindingsReloading` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -1242.0, 1137.0, 50.0] | - | [1137.0, 50.0] |
| 2 | `KeyboardMouseControlBindingsAimShoulder` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -1188.0, 1137.0, 50.0] | - | [1137.0, 50.0] |
| 2 | `KeyboardMouseControlBindingsTurnAimMode (1)` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -1134.0, 1137.0, 50.0] | - | [1137.0, 50.0] |
| 2 | `KeyboardMouseControlBindingsAim` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -1080.0, 1137.0, 50.0] | - | [1137.0, 50.0] |
| 2 | `KeyboardMouseControlBindingsFire` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -1026.0, 1137.0, 50.0] | - | [1137.0, 50.0] |
| 2 | `KeyboardMouseTitle (1)` | LayoutElementWrap | [0.0, -972.0, 1137.0, 60.0] | - | [1137.0, 60.0] |
| 2 | `KeyboardMouseControlBindingsSit` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -908.0, 1137.0, 50.0] | - | [1137.0, 50.0] |
| 2 | `KeyboardMouseControlBindingsJump` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -854.0, 1137.0, 50.0] | - | [1137.0, 50.0] |
| 2 | `KeyboardMouseControlBindingsSprint` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -800.0, 1137.0, 50.0] | - | [1137.0, 50.0] |
| 2 | `KeyboardMouseControlBindingsRight` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -746.0, 1137.0, 50.0] | - | [1137.0, 50.0] |
| 2 | `KeyboardMouseControlBindingsLeft` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -692.0, 1137.0, 50.0] | - | [1137.0, 50.0] |
| 2 | `KeyboardMouseControlBindingsBackward` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -638.0, 1137.0, 50.0] | - | [1137.0, 50.0] |
| 2 | `KeyboardMouseControlBindingsForward` | LayoutElementWrap,ControlActionBinderView,StateGroup | [0.0, -584.0, 1137.0, 50.0] | - | [1137.0, 50.0] |
| 2 | `KeyboardMouseTitle` | LayoutElementWrap | [0.0, -530.0, 1137.0, 44.0] | - | [1137.0, 44.0] |
| 1 | `AutoAimToggle` | LayoutElementWrap,SettingsElementView | [0.0, -736.0, 1137.0, 50.0] | - | [1137.0, 50.0] |
| 2 | `ErrorIcon` | CanvasRenderer,GraphicsPalette,Image | [1049.0, -730.0, 38.0, 38.0] | - | [38.0, 38.0] |
| 2 | `Root` | CanvasRenderer,GraphicsPalette,Image,CanvasGroup | [0.0, -736.0, 1137.0, 50.0] | - | [0.0, 0.0] |
| 1 | `AutoFireToggle` | LayoutElementWrap,SettingsElementView | [0.0, -680.0, 1137.0, 50.0] | - | [1137.0, 50.0] |
| 2 | `ErrorIcon` | CanvasRenderer,GraphicsPalette,Image | [1049.0, -674.0, 38.0, 38.0] | - | [38.0, 38.0] |
| 2 | `Root` | CanvasRenderer,GraphicsPalette,Image,CanvasGroup | [0.0, -680.0, 1137.0, 50.0] | - | [0.0, 0.0] |
| 1 | `AimAssistLawlessToggle` | LayoutElementWrap,SettingsElementView | [0.0, -624.0, 1137.0, 50.0] | - | [1137.0, 50.0] |
| 2 | `ErrorIcon` | CanvasRenderer,GraphicsPalette,Image | [1049.0, -618.0, 38.0, 38.0] | - | [38.0, 38.0] |
| 2 | `Root` | CanvasRenderer,GraphicsPalette,Image,CanvasGroup | [0.0, -624.0, 1137.0, 50.0] | - | [0.0, 0.0] |
| 1 | `AimAssistToggle` | LayoutElementWrap,SettingsElementView | [0.0, -568.0, 1137.0, 50.0] | - | [1137.0, 50.0] |
| 2 | `ErrorIcon` | CanvasRenderer,GraphicsPalette,Image | [1049.0, -562.0, 38.0, 38.0] | - | [38.0, 38.0] |
| 2 | `Root` | CanvasRenderer,GraphicsPalette,Image,CanvasGroup | [0.0, -568.0, 1137.0, 50.0] | - | [0.0, 0.0] |
| 1 | `Title` | LayoutElementWrap | [0.0, -512.0, 1137.0, 64.0] | - | [1137.0, 64.0] |
| 2 | `Bg` | CanvasRenderer,GraphicsPalette,Image | [0.0, -512.0, 1137.0, 64.0] | - | [0.0, 0.0] |
| 2 | `Label` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [-285.73, -535.0, 571.46, 50.0] | - | [571.46, 50.0] |
| 1 | `HelicInputDropdown` | LayoutElementWrap,SettingsElementView | [0.0, -25.0, 0.0, 50.0] | - | [0.0, 50.0] |
| 2 | `Root` | - | [0.0, -25.0, 0.0, 50.0] | - | [0.0, 0.0] |
| 1 | `UseAutoRepeatToggle` | LayoutElementWrap,SettingsElementView | [0.0, -25.0, 0.0, 50.0] | - | [0.0, 50.0] |
| 2 | `ErrorIcon` | CanvasRenderer,GraphicsPalette,Image | [-88.0, -19.0, 38.0, 38.0] | - | [38.0, 38.0] |
| 2 | `Root` | CanvasRenderer,GraphicsPalette,Image,CanvasGroup | [0.0, -25.0, 0.0, 50.0] | - | [0.0, 0.0] |
| 1 | `UseVehicleAimPointToggle` | LayoutElementWrap,SettingsElementView | [0.0, -25.0, 0.0, 50.0] | - | [0.0, 50.0] |
| 2 | `ErrorIcon` | CanvasRenderer,GraphicsPalette,Image | [-88.0, -19.0, 38.0, 38.0] | - | [38.0, 38.0] |
| 2 | `Root` | CanvasRenderer,GraphicsPalette,Image,CanvasGroup | [0.0, -25.0, 0.0, 50.0] | - | [0.0, 0.0] |
| 1 | `CrouchToggle` | LayoutElementWrap,SettingsElementView | [0.0, -25.0, 0.0, 50.0] | - | [0.0, 50.0] |
| 2 | `ErrorIcon` | CanvasRenderer,GraphicsPalette,Image | [-88.0, -19.0, 38.0, 38.0] | - | [38.0, 38.0] |
| 2 | `Root` | CanvasRenderer,GraphicsPalette,Image,CanvasGroup | [0.0, -25.0, 0.0, 50.0] | - | [0.0, 0.0] |
| 1 | `SprintToggle` | LayoutElementWrap,SettingsElementView | [0.0, -25.0, 0.0, 50.0] | - | [0.0, 50.0] |
| 2 | `ErrorIcon` | CanvasRenderer,GraphicsPalette,Image | [-88.0, -19.0, 38.0, 38.0] | - | [38.0, 38.0] |
| 2 | `Root` | CanvasRenderer,GraphicsPalette,Image,CanvasGroup | [0.0, -25.0, 0.0, 50.0] | - | [0.0, 0.0] |
| 1 | `AimingToggle` | LayoutElementWrap,SettingsElementView | [0.0, -25.0, 0.0, 50.0] | - | [0.0, 50.0] |
| 2 | `ErrorIcon` | CanvasRenderer,GraphicsPalette,Image | [-88.0, -19.0, 38.0, 38.0] | - | [38.0, 38.0] |
| 2 | `Root` | CanvasRenderer,GraphicsPalette,Image,CanvasGroup | [0.0, -25.0, 0.0, 50.0] | - | [0.0, 0.0] |
| 1 | `AimPointKickToggle` | LayoutElementWrap,SettingsElementView | [0.0, -25.0, 0.0, 50.0] | - | [0.0, 50.0] |
| 2 | `ErrorIcon` | CanvasRenderer,GraphicsPalette,Image | [-88.0, -19.0, 38.0, 38.0] | - | [38.0, 38.0] |
| 2 | `Root` | CanvasRenderer,GraphicsPalette,Image,CanvasGroup | [0.0, -25.0, 0.0, 50.0] | - | [0.0, 0.0] |
| 1 | `CloseInfoDialogOnCameraMoveToggle` | LayoutElementWrap,SettingsElementView | [0.0, -25.0, 0.0, 50.0] | - | [0.0, 50.0] |
| 2 | `ErrorIcon` | CanvasRenderer,GraphicsPalette,Image | [-88.0, -19.0, 38.0, 38.0] | - | [38.0, 38.0] |
| 2 | `Root` | CanvasRenderer,GraphicsPalette,Image,CanvasGroup | [0.0, -25.0, 0.0, 50.0] | - | [0.0, 0.0] |
| 1 | `SensivitySliderAim` | LayoutElementWrap,SettingsElementView | [0.0, -25.0, 0.0, 50.0] | - | [0.0, 50.0] |
| 2 | `Root` | - | [0.0, -25.0, 0.0, 50.0] | - | [0.0, 0.0] |
| 1 | `InvertMouseYToggle` | LayoutElementWrap,SettingsElementView | [0.0, -25.0, 0.0, 50.0] | - | [0.0, 50.0] |
| 2 | `ErrorIcon` | CanvasRenderer,GraphicsPalette,Image | [-88.0, -19.0, 38.0, 38.0] | - | [38.0, 38.0] |
| 2 | `Root` | CanvasRenderer,GraphicsPalette,Image,CanvasGroup | [0.0, -25.0, 0.0, 50.0] | - | [0.0, 0.0] |
| 1 | `SensivitySlider` | LayoutElementWrap,SettingsElementView | [0.0, -25.0, 0.0, 50.0] | - | [0.0, 50.0] |
| 2 | `Root` | - | [0.0, -25.0, 0.0, 50.0] | - | [0.0, 0.0] |

### space-global_assets_all / -（根 `TouchReputationDialog`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TouchReputationDialog` | CanvasRenderer,TouchReputationDialogView,LocalizeStringEvent,LocalizeStringEvent | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `SceneClickZone` | CanvasRenderer,GraphicsPalette,ImageExtend,CameraClickInputView | [574.0, 0.0, 1346.0, 1080.0] | [29.9, 0.0, 70.1, 100.0] | [-574.0, 0.0] |
| 1 | `TouchQueueBottomPanel` | StateGameObject | [800.0, 981.0, 320.0, 54.0] | [41.67, 90.83, 16.67, 5.0] | [320.0, 54.0] |
| 2 | `Text` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,ContentSizeFitter | [878.29, 996.0, 163.43, 24.0] | [45.74, 92.22, 8.51, 2.22] | [163.43, 24.0] |
| 1 | `ButtonClose` | CanvasRenderer,GraphicsPalette,Image,ClickButtonView | [1672.51, 936.05, 130.0, 120.0] | [87.11, 86.67, 6.77, 11.11] | [130.0, 120.0] |
| 2 | `BgBlack` | CanvasRenderer,GraphicsPalette,Image | [1695.51, 959.05, 94.0, 94.0] | [88.31, 88.8, 4.9, 8.7] | [94.0, 94.0] |
| 2 | `BgWhite` | CanvasRenderer,GraphicsPalette,Image | [1708.51, 949.05, 94.0, 94.0] | [88.98, 87.88, 4.9, 8.7] | [94.0, 94.0] |
| 1 | `GenderButton` | SkinCenterGenderToggleSwitchView | [1660.0, 862.32, 128.0, 50.0] | [86.46, 79.84, 6.67, 4.63] | [128.0, 50.0] |
| 2 | `Bg` | CanvasRenderer,GraphicsPalette,Image,Button | [1660.0, 862.32, 128.0, 50.0] | [86.46, 79.84, 6.67, 4.63] | [128.0, 50.0] |
| 2 | `Switch` | CanvasRenderer,Image,Mask,Animation | [1660.0, 862.32, 67.78, 50.0] | [86.46, 79.84, 3.53, 4.63] | [67.78, 50.0] |
| 1 | `Header` | SkinCenterContainerView | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `Title` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [136.0, 934.0, 360.0, 102.0] | [7.08, 86.48, 18.75, 9.44] | [360.0, 102.0] |
| 1 | `LoadingIndicator` | CanvasRenderer,GraphicsPalette,Image,RotateTweenAnimation | [935.0, 515.0, 50.0, 50.0] | [48.7, 47.69, 2.6, 4.63] | [50.0, 50.0] |
| 1 | `TattooInfo` | CanvasRenderer,GraphicsPalette,Image | [136.54, 768.98, 386.49, 82.03] | [7.11, 71.2, 20.13, 7.6] | [386.49, 82.03] |
| 2 | `TouchCheckBoxPanel` | CanvasRenderer,GraphicsPalette,Image,CanvasGroup | [161.54, 777.0, 275.83, 66.0] | [8.41, 71.94, 14.37, 6.11] | [275.83, 66.0] |
| 1 | `Info` | VerticalLayoutGroup | [1054.14, 138.0, 733.86, 571.49] | [54.9, 12.78, 38.22, 52.92] | [733.86, 571.49] |
| 2 | `Container` | LayoutElement,VerticalLayoutGroup | [687.21, 138.0, 733.86, 0.0] | [35.79, 12.78, 38.22, 0.0] | [733.86, 0.0] |
| 2 | `PrisonConditions` | SkinCenterContainerView,LayoutElement | [1288.0, 228.0, 500.0, 80.0] | [67.08, 21.11, 26.04, 7.41] | [500.0, 80.0] |
| 2 | `GameObject` | LayoutElement,CanvasRenderer,GraphicsPalette,Image | [804.14, 138.0, 500.0, 0.0] | [41.88, 12.78, 26.04, 0.0] | [500.0, 0.0] |
| 1 | `TitleSetGroup` | - | [132.0, 849.0, 633.0, 68.0] | [6.88, 78.61, 32.97, 6.3] | [633.0, 68.0] |
| 2 | `NameSet` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [357.99, 849.0, 0.0, 68.0] | [18.65, 78.61, 0.0, 6.3] | [0.0, 68.0] |
| 1 | `ScrollsContainer` | - | [-145.5, 204.0, 563.0, 772.0] | [-7.58, 18.89, 29.32, 71.48] | [563.0, -308.0] |
| 2 | `ScrollWithStickyHeadersView` | CanvasRenderer,GraphicsPalette,Image,ScrollRect | [-145.5, 204.0, 563.0, 772.0] | [-7.58, 18.89, 29.32, 71.48] | [563.0, 0.0] |
| 1 | `TouchTermImprisonment` | LayoutGroupElement,TermImprisonmentView | [1477.95, 967.3, 83.64, 57.51] | [76.98, 89.56, 4.36, 5.32] | [83.64, 57.51] |
| 2 | `back` | CanvasRenderer,GraphicsPalette,Image,LayoutElement | [1477.95, 967.3, 83.64, 57.51] | [76.98, 89.56, 4.36, 5.32] | [0.0, 0.0] |
| 2 | `TermImprisonment` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RebuildLayoutOnTextChange | [1495.95, 977.3, 51.64, 37.51] | [77.91, 90.49, 2.69, 3.47] | [51.64, 37.51] |
| 2 | `Parent` | LayoutElement | [1519.77, 967.3, 0.0, 0.0] | [79.15, 89.56, 0.0, 0.0] | [0.0, 0.0] |
| 1 | `PersonalNotification` | PersonalNotificationView,ClickButtonView,Button,Animation | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `Notification` | CanvasRenderer,LayoutGroupElement,CanvasGroup | [1286.0, 50.0, 504.0, 72.82] | [66.98, 4.63, 26.25, 6.74] | [504.0, 72.82] |
| 1 | `BlackScreen` | Animation,BlackScreenView | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `Root` | CanvasRenderer,GraphicsPalette,Image | [0.0, -5.0, 1920.0, 1090.0] | [0.0, -0.46, 100.0, 100.93] | [0.0, 10.0] |

### space-global_assets_all / -（根 `KeyboardMouseBigReward`）

canvasSize=[158.0, 136.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `KeyboardMouseBigReward` | ReputationRewardView,Button,Animator,ClickButtonView | [-79.0, -68.0, 158.0, 136.0] | [0.0, 0.0, 100.0, 100.0] | [158.0, 136.0] |
| 1 | `Root` | - | [-79.0, -68.0, 158.0, 136.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `Content` | CanvasRenderer,GraphicsPalette,Image,CanvasGroup | [-153.92, -100.0, 310.0, 200.0] | [-47.41, -23.53, 196.2, 147.06] | [310.0, 200.0] |
| 2 | `Bg` | CanvasRenderer,GraphicsPalette,Image | [-79.0, -68.0, 158.0, 136.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `RarityGradient` | CanvasRenderer,GraphicsPalette,Image | [-79.0, -68.0, 158.0, 136.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `Image` | CanvasRenderer,GraphicsPalette,Image,StateRectTransform | [-75.0, -68.0, 126.0, 118.0] | [2.53, 0.0, 79.75, 86.76] | [-32.0, -18.0] |
| 2 | `Ready` | CanvasRenderer,GraphicsPalette,Image,StateSpriteImage | [50.46, -8.0, 16.0, 16.0] | [81.93, 44.12, 10.13, 11.76] | [16.0, 16.0] |
| 2 | `Frame` | CanvasRenderer,GraphicsPalette,Image | [-85.0, -74.0, 170.0, 148.0] | [-3.8, -4.41, 107.59, 108.82] | [12.0, 12.0] |
| 2 | `LoadingIndicator` | CanvasRenderer,GraphicsPalette,Image,RotateTweenAnimation | [-27.0, -15.0, 30.0, 30.0] | [32.91, 38.97, 18.99, 22.06] | [30.0, 30.0] |
| 2 | `KeyboardMouseNotificationNew` | NewContentIndicatorView,StateGroup | [-75.0, 52.0, 12.0, 12.0] | [2.53, 88.24, 7.59, 8.82] | [12.0, 12.0] |
| 1 | `ProgressBar` | - | [79.0, -68.0, 82.11, 136.0] | [100.0, -0.0, 51.97, 100.0] | [82.11, 136.0] |
| 2 | `Progress` | StateRectTransform | [95.0, -114.0, 12.0, 114.0] | [110.13, -33.82, 7.59, 83.82] | [12.0, -22.0] |
| 2 | `TermImprisonment` | LayoutGroupElement,StateGraphicColor | [111.18, -17.83, 59.82, 35.65] | [120.37, 36.89, 37.86, 26.21] | [59.82, 35.65] |

### space-global_assets_all / -（根 `KeyboardMousePersonalBlock`）

canvasSize=[566.0, 42.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `KeyboardMousePersonalBlock` | PrivateChatContactView | [-283.0, -21.0, 566.0, 42.0] | [0.0, 0.0, 100.0, 100.0] | [566.0, 42.0] |
| 1 | `Bg` | CanvasRenderer,GraphicsPalette,Image,StateGraphicColor | [-283.0, -21.0, 566.0, 42.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `Decor` | CanvasRenderer,GraphicsPalette,Image | [-283.0, -21.0, 4.0, 42.0] | [0.0, 0.0, 0.71, 100.0] | [4.0, 42.0] |
| 1 | `Icon` | CanvasRenderer,GraphicsPalette,Image | [-270.1, -12.0, 24.0, 24.0] | [2.28, 21.43, 4.24, 57.14] | [24.0, 24.0] |
| 1 | `Nickname` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI | [-279.0, -21.0, 562.0, 42.0] | [0.71, 0.0, 99.29, 100.0] | [-4.0, 0.0] |
| 1 | `ButtonSearch` | CanvasRenderer,GraphicsPalette,Image,Button | [241.0, -21.0, 42.0, 42.0] | [92.58, 0.0, 7.42, 100.0] | [42.0, 42.0] |
| 2 | `Root` | - | [241.0, -21.0, 42.0, 42.0] | [92.58, 0.0, 7.42, 100.0] | [0.0, 0.0] |
| 1 | `Notification` | CanvasRenderer,GraphicsPalette,Image,StateGraphicColor | [271.1, 8.4, 9.0, 9.0] | [97.9, 70.0, 1.59, 21.43] | [9.0, 9.0] |

### space-global_assets_all / -（根 `TouchSideMenu`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TouchSideMenu` | SideMenuDialogView | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `Background` | CanvasRenderer,GraphicsPalette,Image,PointerButtonView | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `MenuPanel` | CanvasRenderer,GraphicsPalette,Image,UIBlurReceiver | [1160.0, -10.0, 770.0, 1100.0] | [60.42, -0.93, 40.1, 101.85] | [770.0, 20.0] |
| 2 | `Decor` | CanvasRenderer,GraphicsPalette,Image | [1756.0, -10.0, 174.0, 1100.0] | [91.46, -0.93, 9.06, 101.85] | [174.0, 0.0] |
| 2 | `CaptionPanel` | CanvasRenderer | [1160.0, 874.04, 672.0, 215.96] | [60.42, 80.93, 35.0, 20.0] | [672.0, 215.96] |
| 2 | `ButtonsPanel` | CanvasRenderer,GraphicsPalette,Image,ScrollRect | [1202.0, 128.0, 502.0, 710.0] | [62.6, 11.85, 26.15, 65.74] | [502.0, -390.0] |
| 2 | `Vip` | CanvasRenderer,Animation | [950.0, -14.0, 502.0, 72.0] | [49.48, -1.3, 26.15, 6.67] | [502.0, 72.0] |

### space-global_assets_all / -（根 `KeyboardCheckBoxList`）

canvasSize=[281.8599853515625, 226.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `KeyboardCheckBoxList` | LayoutGroupElement,RadioGroupView | [0.0, -113.0, 281.86, 226.0] | [0.0, 0.0, 100.0, 100.0] | [281.86, 226.0] |
| 1 | `KeyboardMouseCheckBoxPanel` | CanvasRenderer,GraphicsPalette,Image,CanvasGroup | [0.0, 71.0, 266.38, 42.0] | [0.0, 81.42, 94.51, 18.58] | [266.38, 42.0] |
| 2 | `Bg` | CanvasRenderer,Image,LayoutElementWrap | [8.0, 76.0, 32.0, 32.0] | [2.84, 83.63, 11.35, 14.16] | [32.0, 32.0] |
| 2 | `Description` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [46.0, 82.62, 208.38, 18.76] | [16.32, 86.56, 73.93, 8.3] | [208.38, 18.76] |
| 1 | `KeyboardMouseCheckBoxPanel (1)` | CanvasRenderer,GraphicsPalette,Image,CanvasGroup | [0.0, 25.0, 215.44, 42.0] | [0.0, 61.06, 76.44, 18.58] | [215.44, 42.0] |
| 2 | `Bg` | CanvasRenderer,Image,LayoutElementWrap | [8.0, 30.0, 32.0, 32.0] | [2.84, 63.27, 11.35, 14.16] | [32.0, 32.0] |
| 2 | `Description` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [46.0, 36.62, 157.44, 18.76] | [16.32, 66.2, 55.86, 8.3] | [157.44, 18.76] |
| 1 | `KeyboardMouseCheckBoxPanel (2)` | CanvasRenderer,GraphicsPalette,Image,CanvasGroup | [0.0, -21.0, 281.86, 42.0] | [0.0, 40.71, 100.0, 18.58] | [281.86, 42.0] |
| 2 | `Bg` | CanvasRenderer,Image,LayoutElementWrap | [8.0, -16.0, 32.0, 32.0] | [2.84, 42.92, 11.35, 14.16] | [32.0, 32.0] |
| 2 | `Description` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [46.0, -9.38, 223.86, 18.76] | [16.32, 45.85, 79.42, 8.3] | [223.86, 18.76] |
| 1 | `KeyboardMouseCheckBoxPanel (3)` | CanvasRenderer,GraphicsPalette,Image,CanvasGroup | [0.0, -67.0, 171.44, 42.0] | [0.0, 20.35, 60.82, 18.58] | [171.44, 42.0] |
| 2 | `Bg` | CanvasRenderer,Image,LayoutElementWrap | [8.0, -62.0, 32.0, 32.0] | [2.84, 22.57, 11.35, 14.16] | [32.0, 32.0] |
| 2 | `Description` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [46.0, -55.38, 113.44, 18.76] | [16.32, 25.5, 40.25, 8.3] | [113.44, 18.76] |
| 1 | `KeyboardMouseCheckBoxPanel (4)` | CanvasRenderer,GraphicsPalette,Image,CanvasGroup | [0.0, -113.0, 97.74, 42.0] | [0.0, 0.0, 34.68, 18.58] | [97.74, 42.0] |
| 2 | `Bg` | CanvasRenderer,Image,LayoutElementWrap | [8.0, -108.0, 32.0, 32.0] | [2.84, 2.21, 11.35, 14.16] | [32.0, 32.0] |
| 2 | `Description` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [46.0, -101.38, 39.74, 18.76] | [16.32, 5.14, 14.1, 8.3] | [39.74, 18.76] |

### space-global_assets_all / -（根 `DELETE_KeyboardMouseSliderInputField`）

canvasSize=[620.0, 91.22799682617188] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `DELETE_KeyboardMouseSliderInputField` | SliderInputFieldView,Slider,LayoutElement,CanvasGroup | [0.0, -5.61, 620.0, 91.23] | [0.0, 0.0, 100.0, 100.0] | [620.0, 91.23] |
| 1 | `Container` | - | [0.0, 47.49, 620.0, 30.0] | [0.0, 58.21, 100.0, 32.88] | [620.0, 30.0] |
| 2 | `CountInput` | CanvasRenderer,GraphicsPalette,Image,InputFieldView | [260.0, 2.89, 100.0, 26.0] | [41.94, 9.32, 16.13, 28.5] | [100.0, 26.0] |
| 2 | `Bg` | CanvasRenderer,GraphicsPalette,Image | [0.0, 47.49, 620.0, 30.0] | [0.0, 58.21, 100.0, 32.88] | [0.0, 0.0] |
| 2 | `Fill Area` | - | [0.0, 47.49, 620.0, 30.0] | [0.0, 58.21, 100.0, 32.88] | [0.0, 0.0] |
| 2 | `Handle Slide Area` | - | [0.0, 47.49, 620.0, 30.0] | [0.0, 58.21, 100.0, 32.88] | [0.0, 0.0] |

### space-global_assets_all / -（根 `TouchBuff`）

canvasSize=[70.0, 80.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TouchBuff` | LayoutElementWrap,PercentBuffView,CanvasGroup,AlphaCanvasGroupTweenAnimation | [0.0, 0.0, 70.0, 80.0] | [0.0, 0.0, 100.0, 100.0] | [70.0, 80.0] |
| 1 | `Bg` | CanvasRenderer,GraphicsPalette,Image,StateGraphicColor | [10.0, 19.2, 50.0, 50.0] | [14.29, 24.0, 71.43, 62.5] | [50.0, 50.0] |
| 2 | `Icon` | CanvasRenderer,GraphicsPalette,Image,ColorTweenAnimation | [12.0, 21.2, 46.0, 46.0] | [17.14, 26.5, 65.71, 57.5] | [46.0, 46.0] |
| 2 | `BgAnimation` | CanvasRenderer,GraphicsPalette,Image,ColorTweenAnimation | [10.0, 19.2, 50.0, 50.0] | [14.29, 24.0, 71.43, 62.5] | [0.0, 0.0] |
| 2 | `Progress` | CanvasRenderer,GraphicsPalette,Image | [11.0, 20.2, 48.0, 48.0] | [15.71, 25.25, 68.57, 60.0] | [-2.0, -2.0] |
| 1 | `Stack` | CanvasRenderer,GraphicsPalette,Image | [44.0, 51.7, 26.0, 26.0] | [62.86, 64.63, 37.14, 32.5] | [26.0, 26.0] |
| 2 | `StackText` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [44.0, 51.7, 26.0, 26.0] | [62.86, 64.63, 37.14, 32.5] | [0.0, 0.0] |
| 1 | `Modifier` | CanvasRenderer,GraphicsPalette,Image,StateGroup | [0.0, -4.8, 70.0, 24.0] | [0.0, -6.0, 100.0, 30.0] | [0.0, 24.0] |
| 2 | `ModifierText` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [0.0, -4.8, 70.0, 24.0] | [0.0, -6.0, 100.0, 30.0] | [0.0, 0.0] |

### space-global_assets_all / -（根 `TouchClanPointLine`）

canvasSize=[1428.0, 184.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TouchClanPointLine` | ClanProtectionLineView,StateGroup | [0.0, -23.0, 1428.0, 184.0] | [0.0, 0.0, 100.0, 100.0] | [1428.0, 184.0] |
| 1 | `BG` | CanvasRenderer,GraphicsPalette,Image | [0.0, -23.0, 1428.0, 184.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `Name` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [74.78, 59.9, 238.75, 50.0] | [5.24, 45.05, 16.72, 27.17] | [238.75, 50.0] |
| 2 | `Icon` | CanvasRenderer,GraphicsPalette,Image | [21.68, 61.9, 46.0, 46.0] | [1.52, 46.14, 3.22, 25.0] | [46.0, 46.0] |
| 1 | `Statistics` | - | [352.86, -3.0, 684.0, 144.0] | [24.71, 10.87, 47.9, 78.26] | [-744.0, 144.0] |
| 2 | `Laundering` | CanvasRenderer | [352.86, -3.0, 319.35, 144.0] | [24.71, 10.87, 22.36, 78.26] | [-364.65, -0.0] |
| 2 | `Profit` | CanvasRenderer | [716.51, -3.0, 319.35, 144.0] | [50.18, 10.87, 22.36, 78.26] | [-364.65, 0.0] |
| 2 | `Divider` | CanvasRenderer,GraphicsPalette,Image,StateGameObject | [693.36, 19.0, 3.0, 100.0] | [48.55, 22.83, 0.21, 54.35] | [3.0, 100.0] |
| 1 | `Decor` | CanvasRenderer,GraphicsPalette,Image,StateGraphicColor | [0.0, -23.0, 8.0, 184.0] | [0.0, 0.0, 0.56, 100.0] | [8.0, 0.0] |
| 1 | `InfoGroup` | - | [26.0, 116.0, 453.71, 30.0] | [1.82, 75.54, 31.77, 16.3] | [453.71, 30.0] |
| 2 | `LocationCity` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [26.0, 116.0, 122.16, 30.0] | [1.82, 75.54, 8.55, 16.3] | [122.16, 30.0] |
| 1 | `ProtectionTimeContainer` | StateGroup | [1062.51, -3.0, 345.49, 144.0] | [74.41, 10.87, 24.19, 78.26] | [345.49, -40.0] |
| 2 | `Time` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,ContentSizeFitter | [1407.99, 97.0, 0.0, 44.0] | [98.6, 65.22, 0.0, 23.91] | [0.0, 44.0] |
| 2 | `ButtonChange` | CanvasRenderer,GraphicsPalette,Image,Button | [1062.51, -2.0, 345.49, 68.0] | [74.41, 11.41, 24.19, 36.96] | [0.0, 68.0] |

### space-global_assets_all / -（根 `KeyboardMouseMailMoreItems`）

canvasSize=[48.0, 48.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `KeyboardMouseMailMoreItems` | MailDialogMoreItemsView,CanvasRenderer,GraphicsPalette,Image | [133.0, 0.0, 48.0, 48.0] | [0.0, 0.0, 100.0, 100.0] | [48.0, 48.0] |
| 1 | `ItemsCounter` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [137.0, 12.0, 40.0, 24.0] | [8.33, 25.0, 83.33, 50.0] | [40.0, 24.0] |

### space-global_assets_all / -（根 `KeyboardSkinCenterItem`）

canvasSize=[120.0, 120.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `KeyboardSkinCenterItem` | SkinCenterItemView,StateGroup,Animator,CanvasRenderer | [38.0, -215.0, 120.0, 120.0] | [0.0, 0.0, 100.0, 100.0] | [120.0, 120.0] |
| 1 | `Root` | - | [38.0, -215.0, 120.0, 120.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `Frame` | CanvasRenderer,GraphicsPalette,Image,StateGameObject | [32.0, -221.0, 132.0, 132.0] | [-5.0, -5.0, 110.0, 110.0] | [12.0, 12.0] |
| 2 | `Bg` | CanvasRenderer,GraphicsPalette,Image,Button | [38.0, -215.0, 120.0, 120.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `RarityGradient` | CanvasRenderer,GraphicsPalette,Image,StateGraphicColor | [38.0, -215.0, 120.0, 120.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `FrontRare` | CanvasRenderer,GraphicsPalette,Image,StateGraphicColor | [38.0, -215.0, 120.0, 4.0] | [0.0, 0.0, 100.0, 3.33] | [0.0, 4.0] |
| 2 | `Content` | CanvasGroup | [38.0, -215.0, 120.0, 120.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `Confirmed` | CanvasRenderer,GraphicsPalette,Image | [42.0, -121.0, 22.0, 22.0] | [3.33, 78.33, 18.33, 18.33] | [22.0, 22.0] |
| 2 | `Locked` | CanvasRenderer,StateGameObject | [38.0, -215.0, 120.0, 120.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `Name` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [46.0, -125.0, 104.0, 26.0] | [6.67, 75.0, 86.67, 21.67] | [-16.0, 26.0] |
| 2 | `Index` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI | [41.0, -118.0, 15.0, 20.0] | [2.5, 80.83, 12.5, 16.67] | [15.0, 20.0] |
| 2 | `PartsCount` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [137.0, -213.57, 15.0, 20.0] | [82.5, 1.19, 12.5, 16.67] | [15.0, 20.0] |
| 2 | `CoinsCount` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI | [46.0, -209.2, 15.0, 20.0] | [6.67, 4.83, 12.5, 16.67] | [15.0, 20.0] |
| 2 | `LoadingIndicator` | CanvasRenderer,GraphicsPalette,Image,RotateTweenAnimation | [83.0, -170.0, 30.0, 30.0] | [37.5, 37.5, 25.0, 25.0] | [30.0, 30.0] |
| 2 | `ADD_NotificationNew` | NewContentIndicatorView,StateGroup | [131.2, -122.4, 40.0, 40.0] | [77.67, 77.17, 33.33, 33.33] | [40.0, 40.0] |

### space-global_assets_all / -（根 `KeyboardMouseChangeRegionList`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `KeyboardMouseChangeRegionList` | RegionSwitchListView,VerticalLayoutGroup,ContentSizeFitter | [0.0, 754.0, 1920.0, 0.0] | - | [1920.0, 0.0] |

### space-global_assets_all / -（根 `TouchBlacklistMember`）

canvasSize=[525.0, 64.13500213623047] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TouchBlacklistMember` | BlackListItemView | [-262.5, -32.07, 525.0, 64.14] | [0.0, 0.0, 100.0, 100.0] | [525.0, 64.14] |
| 1 | `Bg` | CanvasRenderer,GraphicsPalette,Image | [-262.5, -32.07, 525.0, 64.14] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `Nickname` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI | [-263.0, -32.07, 525.0, 64.14] | [-0.1, 0.0, 100.0, 100.0] | [525.0, 64.14] |
| 1 | `BtDelPlayer` | CanvasRenderer,GraphicsPalette,Image,Button | [198.5, -32.0, 64.0, 64.0] | [87.81, 0.11, 12.19, 99.79] | [64.0, 64.0] |
| 2 | `Image` | CanvasRenderer,GraphicsPalette,Image | [198.5, -32.0, 64.0, 64.0] | [87.81, 0.11, 12.19, 99.79] | [0.0, 0.0] |
| 2 | `Icon` | CanvasRenderer,GraphicsPalette,Image | [194.07, -36.43, 36.43, 36.43] | [86.97, -6.8, 6.94, 56.8] | [36.43, 36.43] |

### space-global_assets_all / -（根 `KeyboardMouseBattlePassReward`）

canvasSize=[88.0, 88.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `KeyboardMouseBattlePassReward` | CanvasRenderer,GraphicsPalette,Image,LayoutElement | [113.0, 20.0, 88.0, 88.0] | [0.0, 0.0, 100.0, 100.0] | [88.0, 88.0] |
| 1 | `Root` | - | [113.0, 20.0, 88.0, 88.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `KeyboardMouseInventoryCellsItemRare` | CanvasRenderer,LineAndBackgroundRareView | [113.0, 20.0, 88.0, 88.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `Content` | CanvasGroup | [113.0, 20.0, 88.0, 88.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `KeyboardMouseInventoryItemCount` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,InventoryItemCountView | [113.0, 20.0, 88.0, 88.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `StateOverlay` | CanvasRenderer,GraphicsPalette,Image,StateGameObject | [113.0, 20.0, 88.0, 88.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `Price` | CanvasRenderer,TextMeshProUGUI,GraphicsPalette,LocalizeStringEvent | [117.0, 84.0, 80.0, 21.0] | [4.55, 72.73, 90.91, 23.86] | [-8.0, 21.0] |
| 2 | `Frame` | CanvasRenderer,Image,GraphicsPalette | [107.0, 14.0, 100.0, 100.0] | [-6.82, -6.82, 113.64, 113.64] | [12.0, 12.0] |
| 2 | `LoadingIndicator` | CanvasRenderer,GraphicsPalette,Image,RotateTweenAnimation | [142.0, 49.0, 30.0, 30.0] | [32.95, 32.95, 34.09, 34.09] | [30.0, 30.0] |

### space-global_assets_all / -（根 `TouchCodexBuffPageElement`）

canvasSize=[1920.0, 80.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TouchCodexBuffPageElement` | CanvasRenderer,GraphicsPalette,Image,Animator | [1436.9, 0.0, -1310.0, 80.0] | [-0.0, 0.0, 100.0, 100.0] | [-3230.0, 80.0] |
| 1 | `Root` | - | [1436.9, 0.0, -1310.0, 80.0] | [-0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `Bg` | CanvasRenderer,GraphicsPalette,Image | [1436.9, 0.0, -1310.0, 80.0] | [-0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `Frame` | CanvasRenderer,GraphicsPalette,Image,LayoutElementWrap | [1430.9, -6.0, -1298.0, 92.0] | [0.46, -7.5, 99.08, 115.0] | [12.0, 12.0] |
| 2 | `Text` | RectMask2D | [1436.9, 0.0, -1310.0, 80.0] | [-0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `Active` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [-12.11, 1.0, 115.01, 80.0] | [110.61, 1.25, -8.78, 100.0] | [115.01, 0.0] |
| 2 | `IconHolder` | CanvasRenderer,GraphicsPalette,Image,LayoutElementWrap | [1460.9, 16.0, 50.0, 50.0] | [-1.83, 20.0, -3.82, 62.5] | [50.0, 50.0] |
| 2 | `Content` | StateGroup | [1478.9, 66.0, 0.0, 0.0] | [-3.21, 82.5, -0.0, 0.0] | [0.0, 0.0] |
| 2 | `TouchNotificationNew` | NewContentIndicatorView,StateGroup | [82.2, 33.8, 60.0, 60.0] | [103.41, 42.25, -4.58, 75.0] | [60.0, 60.0] |

### space-global_assets_all / -（根 `KeyboardMouseClanDialog`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `KeyboardMouseClanDialog` | CanvasRenderer,GraphicsPalette,Image,KeyboardClanDialogView | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `Vignette (1)` | CanvasRenderer | [-1200.0, 0.0, 4320.0, 1080.0] | [-62.5, 0.0, 225.0, 100.0] | [2400.0, 0.0] |
| 2 | `Line1` | CanvasRenderer,Image | [2260.0, 0.0, 860.0, 1080.0] | [117.71, 0.0, 44.79, 100.0] | [-1300.0, 0.0] |
| 2 | `Line2` | CanvasRenderer,Image | [-1200.0, 0.0, 860.0, 1080.0] | [-62.5, 0.0, 44.79, 100.0] | [-1300.0, 0.0] |
| 2 | `Grad2` | CanvasRenderer,Image | [-360.0, 0.0, 360.0, 1080.0] | [-18.75, 0.0, 18.75, 100.0] | [360.0, 0.0] |
| 2 | `Image (1)` | CanvasRenderer,Image | [1560.0, 0.0, 360.0, 1080.0] | [81.25, 0.0, 18.75, 100.0] | [360.0, 0.0] |
| 1 | `BgText` | - | [38.0, 490.0, 1882.0, 534.0] | [1.98, 45.37, 98.02, 49.44] | [-38.0, -546.0] |
| 2 | `White` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [49.7, 540.8, 1748.93, 600.0] | [2.59, 50.07, 91.09, 55.56] | [1748.93, 600.0] |
| 2 | `Stroke` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [-1039.47, 185.0, 1748.93, 600.0] | [-54.14, 17.13, 91.09, 55.56] | [1748.93, 600.0] |
| 1 | `BgArt` | CanvasRenderer,GraphicsPalette,Image | [-153.19, 0.0, 1180.37, 639.75] | [-7.98, 0.0, 61.48, 59.24] | [1180.37, 639.75] |
| 1 | `Bg (1)` | CanvasRenderer,GraphicsPalette,Image,LayoutElement | [0.0, 0.0, 1920.0, 54.0] | [0.0, 0.0, 100.0, 5.0] | [0.0, 54.0] |
| 1 | `Image` | CanvasRenderer,GraphicsPalette,Image,ContentSizeFitterWrap | [258.0, 0.0, 1404.0, 1080.0] | [13.44, 0.0, 73.12, 100.0] | [-516.0, 0.0] |
| 2 | `ClanName` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [296.0, 948.7, 642.0, 90.0] | [15.42, 87.84, 33.44, 8.33] | [642.0, 90.0] |
| 2 | `Events` | StateGameObject,CanvasGroup,AlphaCanvasGroupTweenAnimation,TweenGroup | [1214.72, 102.0, 457.6, 746.0] | [63.27, 9.44, 23.83, 69.07] | [36.4, -334.0] |
| 2 | `Appointments` | ClanAppointmentsContainer,StateGameObject | [294.54, 102.0, 876.06, 746.0] | [15.34, 9.44, 45.63, 69.07] | [-36.54, -334.0] |
| 2 | `Info` | StateGameObject,ClanInfoContainerView | [294.54, 102.0, 876.06, 746.0] | [15.34, 9.44, 45.63, 69.07] | [-36.54, -334.0] |
| 2 | `Protection` | ClanProtectionContainerView,StateGameObject | [296.0, 102.0, 874.6, 746.0] | [15.42, 9.44, 45.55, 69.07] | [-38.0, -334.0] |
| 2 | `Members` | StateGameObject | [296.0, 102.0, 1328.0, 746.0] | [15.42, 9.44, 69.17, 69.07] | [-76.0, -334.0] |
| 2 | `TopMenu` | HorizontalLayoutGroup | [293.1, 899.2, 1659.64, 38.0] | [15.27, 83.26, 86.44, 3.52] | [1659.64, 38.0] |
| 2 | `ADD_ChangeTimePopUp` | - | [962.0, 332.0, 320.0, 330.0] | [50.1, 30.74, 16.67, 30.56] | [320.0, 330.0] |
| 2 | `KeyboardMouseBottomPanel` | CanvasRenderer,GraphicsPalette,Image | [258.0, 0.0, 1404.0, 54.0] | [13.44, 0.0, 73.12, 5.0] | [0.0, 54.0] |

### space-global_assets_all / -（根 `KeyboardDescriptionPanel`）

canvasSize=[300.0, 45.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `KeyboardDescriptionPanel` | LayoutGroupElement,LayoutGroupElement | [0.0, 79.0, 300.0, 45.0] | [0.0, 0.0, 100.0, 100.0] | [300.0, 45.0] |
| 1 | `TitelTxt` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,CanvasGroup | [0.0, 79.53, 180.0, 44.47] | [0.0, 1.18, 60.0, 98.82] | [180.0, 44.47] |
| 1 | `Description` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [338.0, 79.53, 314.13, 44.47] | [112.67, 1.18, 104.71, 98.82] | [314.13, 44.47] |
| 1 | `Line` | CanvasRenderer,GraphicsPalette,Image,LayoutElement | [0.0, 122.0, 300.0, 2.0] | [0.0, 95.56, 100.0, 4.44] | [0.0, 2.0] |

### space-global_assets_all / -（根 `TouchPopupConfirmationPopup`）

canvasSize=[622.0, 220.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TouchPopupConfirmationPopup` | CanvasRenderer,GraphicsPalette,Image,PopupNotificationDialogView | [-132.0, -164.0, 622.0, 220.0] | [0.0, 0.0, 100.0, 100.0] | [622.0, 220.0] |
| 1 | `TimerBarHolder (1)` | - | [-132.0, 46.0, 622.0, 10.0] | [0.0, 95.45, 100.0, 4.55] | [0.0, 10.0] |
| 2 | `BaseTimerBar` | CanvasRenderer,GraphicsPalette,Image | [-132.0, 56.0, 622.0, 10.0] | [0.0, 100.0, 100.0, 4.55] | [0.0, 10.0] |
| 2 | `TimerBar (1)` | CanvasRenderer,GraphicsPalette,SlicedFilledImage | [-132.0, 56.0, 622.0, 10.0] | [0.0, 100.0, 100.0, 4.55] | [0.0, 10.0] |
| 1 | `Text` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [-116.0, -66.0, 590.0, 92.0] | [2.57, 44.55, 94.86, 41.82] | [-32.0, -128.0] |
| 1 | `ButtonsPanel` | HorizontalLayoutGroup | [-116.0, -148.0, 590.0, 80.0] | [2.57, 7.27, 94.86, 36.36] | [-32.0, 80.0] |
| 2 | `ButtonDecline` | CanvasRenderer,GraphicsPalette,Image,Button | [-260.0, -148.0, 288.0, 0.0] | [-20.58, 7.27, 46.3, 0.0] | [288.0, 0.0] |
| 2 | `ButtonAccept` | CanvasRenderer,GraphicsPalette,Image,Button | [-260.0, -148.0, 288.0, 0.0] | [-20.58, 7.27, 46.3, 0.0] | [288.0, 0.0] |
| 1 | `NotificationPanel` | CanvasRenderer,GraphicsPalette,Image | [-132.0, -224.2, 622.0, 60.0] | [0.0, -27.36, 100.0, 27.27] | [622.0, 60.0] |
| 2 | `Notification` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [-132.0, -224.2, 622.0, 60.0] | [0.0, -27.36, 100.0, 27.27] | [0.0, 0.0] |

### space-global_assets_all / -（根 `TouchMiniChatMessage`）

canvasSize=[360.0, 44.12999725341797] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TouchMiniChatMessage` | GraphicsPalette,Image,ChatMessageView,CanvasGroup | [-180.0, -22.06, 360.0, 44.13] | [0.0, 0.0, 100.0, 100.0] | [360.0, 44.13] |
| 1 | `GameObject` | VerticalLayoutGroupWrap,ContentSizeFitterWrap,LayoutElementWrap | [-180.0, -22.06, 0.0, 0.0] | [0.0, 0.0, 0.0, 0.0] | [0.0, 0.0] |
| 2 | `Background` | CanvasRenderer,GraphicsPalette,Image,LayoutElement | [-252.0, -22.06, 74.0, 0.0] | [-20.0, 0.0, 20.56, 0.0] | [74.0, 0.0] |
| 2 | `Text` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,ShortenedProxyTextSetter | [-180.0, -50.19, 20.38, 28.13] | [0.0, -63.74, 5.66, 63.74] | [20.38, 28.13] |
| 1 | `Time` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LayoutElementWrap | [-180.0, -22.06, 0.0, 0.0] | [0.0, 0.0, 0.0, 0.0] | [0.0, 0.0] |

### space-global_assets_all / -（根 `KeyboardMouseFriendsViewAllTooltipItem`）

canvasSize=[244.0, 56.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `KeyboardMouseFriendsViewAllTooltipItem` | LayoutElementWrap,SwitchRealmFriendsTooltipLineView | [-264.0, 28.0, 244.0, 56.0] | [0.0, 0.0, 100.0, 100.0] | [244.0, 56.0] |
| 1 | `Root` | - | [-264.0, 28.0, 244.0, 56.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `Bg` | CanvasRenderer,GraphicsPalette,Image | [-264.0, 28.0, 244.0, 56.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `PortraitContainer` | - | [-260.0, 32.0, 48.0, 48.0] | [1.64, 7.14, 19.67, 85.71] | [48.0, 48.0] |
| 2 | `NameText` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI | [-208.0, 53.5, 182.0, 25.0] | [22.95, 45.54, 74.59, 44.64] | [182.0, 25.0] |
| 2 | `OnlineText` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LayoutElementWrap | [-208.0, 34.0, 182.0, 20.0] | [22.95, 10.71, 74.59, 35.71] | [182.0, 20.0] |

### space-global_assets_all / LogoScreen（根 `LogoScreen`）

canvasSize=[1920.0, 1080.0] renderMode=0

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `LogoScreen` | LogoScreenView,Canvas,CanvasScaler | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `Background` | CanvasRenderer,GraphicsPalette,Image | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `DELETELogo` | CanvasRenderer,GraphicsPalette,Image,Animator | [780.0, 450.0, 360.0, 180.0] | [40.62, 41.67, 18.75, 16.67] | [360.0, 180.0] |
| 1 | `KefirLogo` | CanvasRenderer,GraphicsPalette,Image,CanvasGroup | [770.0, 425.0, 380.0, 230.0] | [40.1, 39.35, 19.79, 21.3] | [380.0, 230.0] |

### space-global_assets_all / -（根 `TouchBattlePassMoreRewards`）

canvasSize=[52.0, 88.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TouchBattlePassMoreRewards` | CanvasRenderer,GraphicsPalette,Image,LayoutElement | [131.0, 20.0, 52.0, 88.0] | [0.0, 0.0, 100.0, 100.0] | [52.0, 88.0] |
| 1 | `Root` | - | [131.0, 20.0, 52.0, 88.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `Content` | CanvasGroup | [131.0, 20.0, 52.0, 88.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `Frame` | CanvasRenderer,Image,GraphicsPalette | [125.0, 14.0, 64.0, 100.0] | [-11.54, -6.82, 123.08, 113.64] | [12.0, 12.0] |

### space-global_assets_all / -（根 `TouchChangeRegionPanel`）

canvasSize=[600.0, 60.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TouchChangeRegionPanel` | RegionEntryView,CanvasRenderer,GraphicsPalette,Image | [-300.0, -30.0, 600.0, 60.0] | [0.0, 0.0, 100.0, 100.0] | [600.0, 60.0] |
| 1 | `Bg` | CanvasRenderer,GraphicsPalette,Image | [-300.0, -30.0, 600.0, 60.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `RegionText` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [-292.0, -20.0, 350.0, 40.0] | [1.33, 16.67, 58.33, 66.67] | [350.0, 40.0] |
| 1 | `PingText` | CanvasRenderer,TextMeshProUGUI | [-68.0, -20.0, 350.0, 40.0] | [38.67, 16.67, 58.33, 66.67] | [350.0, 40.0] |
| 1 | `CheckIcon` | CanvasRenderer,GraphicsPalette,Image,StateGameObject | [-290.0, -14.0, 28.0, 28.0] | [1.67, 26.67, 4.67, 46.67] | [28.0, 28.0] |
| 1 | `Select` | CanvasRenderer,GraphicsPalette,Image,StateGameObject | [-306.0, -36.0, 612.0, 72.0] | [-1.0, -10.0, 102.0, 120.0] | [12.0, 12.0] |

### space-global_assets_all / -（根 `KeyboardMouseChatContextualMenu`）

canvasSize=[300.0, 52.367698669433594] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `KeyboardMouseChatContextualMenu` | VerticalLayoutGroupWrap,ContentSizeFitterWrap,ChatContextView,ResetWrappers | [150.0, 26.18, 300.0, 52.37] | [0.0, 0.0, 100.0, 100.0] | [300.0, 52.37] |
| 1 | `Shadow` | CanvasRenderer,GraphicsPalette,Image,LayoutElementWrap | [146.4, 22.58, 307.2, 59.57] | [-1.2, -6.87, 102.4, 113.75] | [7.2, 7.2] |
| 1 | `BG` | CanvasRenderer,GraphicsPalette,Image,LayoutElementWrap | [150.0, 26.18, 300.0, 52.37] | [0.0, -0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `Nickname` | - | [150.0, 10.0, 0.0, 32.37] | [0.0, -30.9, 0.0, 61.81] | [0.0, 32.37] |
| 2 | `Text (TMP)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [10.0, 10.18, 280.0, 32.0] | [-46.67, -30.55, 93.33, 61.11] | [280.0, 32.0] |

### space-global_assets_all / -（根 `TouchSmallReward`）

canvasSize=[310.0, 200.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TouchSmallReward` | ReputationRewardView,Button,Animator,ClickButtonView | [-155.0, -100.0, 310.0, 200.0] | [0.0, 0.0, 100.0, 100.0] | [310.0, 200.0] |
| 1 | `Root` | - | [-310.0, -200.0, 310.0, 200.0] | [-50.0, -50.0, 100.0, 100.0] | [310.0, 200.0] |
| 2 | `Bg` | CanvasRenderer,GraphicsPalette,Image | [-310.0, -200.0, 310.0, 200.0] | [-50.0, -50.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `Content` | CanvasRenderer,GraphicsPalette,Image,CanvasGroup | [-308.92, -200.0, 310.0, 200.0] | [-49.65, -50.0, 100.0, 100.0] | [310.0, 200.0] |
| 2 | `RarityGradient` | CanvasRenderer,GraphicsPalette,Image | [-310.0, -200.0, 310.0, 200.0] | [-50.0, -50.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `image` | CanvasRenderer,GraphicsPalette,Image,StateGraphicColor | [-286.0, -186.0, 206.0, 172.0] | [-42.26, -43.0, 66.45, 86.0] | [-104.0, -28.0] |
| 2 | `TouchInventoryItemLocked` | SlotLockedView,StateGroup,StateGameObject | [-310.0, -200.0, 310.0, 200.0] | [-50.0, -50.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `Ready` | CanvasRenderer,GraphicsPalette,Image,StateSpriteImage | [-66.0, -123.0, 46.0, 46.0] | [28.71, -11.5, 14.84, 23.0] | [46.0, 46.0] |
| 2 | `Frame` | CanvasRenderer,GraphicsPalette,Image | [-316.0, -206.0, 322.0, 212.0] | [-51.94, -53.0, 103.87, 106.0] | [12.0, 12.0] |
| 2 | `LoadingIndicator` | CanvasRenderer,GraphicsPalette,Image,RotateTweenAnimation | [-190.0, -123.0, 46.0, 46.0] | [-11.29, -11.5, 14.84, 23.0] | [46.0, 46.0] |
| 2 | `TouchNotificationNew` | NewContentIndicatorView,StateGroup | [-316.0, -54.0, 60.0, 60.0] | [-51.94, 23.0, 19.35, 30.0] | [60.0, 60.0] |
| 1 | `ProgressBar` | - | [155.0, -100.0, 200.0, 200.0] | [100.0, 0.0, 64.52, 100.0] | [200.0, 0.0] |
| 2 | `Progress` | StateRectTransform | [187.0, -200.0, 24.0, 200.0] | [110.32, -50.0, 7.74, 100.0] | [24.0, 0.0] |
| 2 | `TermImprisonment` | LayoutGroupElement,StateGraphicColor | [242.71, -33.08, 98.22, 66.16] | [128.29, 33.46, 31.68, 33.08] | [98.22, 66.16] |

### space-global_assets_all / -（根 `KeyboardSkinCenterDialog`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `KeyboardSkinCenterDialog` | CanvasRenderer,KeyboardSkinCenterDialogView,SkinCenterDialogView,SkinCenterDialogRequirementsView | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `SceneClickZone` | CanvasRenderer,GraphicsPalette,ImageExtend,CameraDragInputView | [574.0, 0.0, 1346.0, 1080.0] | [29.9, 0.0, 70.1, 100.0] | [-574.0, 0.0] |
| 1 | `Vignette` | CanvasRenderer | [-1200.0, 0.0, 4320.0, 1080.0] | [-62.5, 0.0, 225.0, 100.0] | [2400.0, 0.0] |
| 2 | `Line1` | CanvasRenderer,Image | [2177.25, 0.0, 1023.0, 1080.0] | [113.4, 0.0, 53.28, 100.0] | [-1137.0, 0.0] |
| 2 | `Line2` | CanvasRenderer,Image | [-1280.25, 0.0, 1023.0, 1080.0] | [-66.68, 0.0, 53.28, 100.0] | [-1137.0, 0.0] |
| 2 | `Grad2` | CanvasRenderer,Image | [-257.25, 0.0, 270.0, 1080.0] | [-13.4, 0.0, 14.06, 100.0] | [270.0, 0.0] |
| 2 | `Grad1` | CanvasRenderer,Image | [1639.25, 0.0, 270.0, 1080.0] | [85.38, 0.0, 14.06, 100.0] | [270.0, 0.0] |
| 1 | `Coins` | SkinCenterContainerView | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `Bg` | CanvasRenderer,GraphicsPalette,Image | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `BgText` | - | [38.0, 490.0, 1882.0, 534.0] | [1.98, 45.37, 98.02, 49.44] | [-38.0, -546.0] |
| 2 | `Image (1)` | CanvasRenderer,GraphicsPalette,Image,LayoutElement | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `LoadingIndicator` | CanvasRenderer,GraphicsPalette,Image,RotateTweenAnimation | [945.0, 525.0, 30.0, 30.0] | [49.22, 48.61, 1.56, 2.78] | [30.0, 30.0] |
| 1 | `KeyboardMouseBottomPanel` | - | [0.0, -27.0, 1920.0, 54.0] | [0.0, -2.5, 100.0, 5.0] | [0.0, 54.0] |
| 2 | `Bg` | CanvasRenderer,GraphicsPalette,Image | [0.0, -27.0, 1920.0, 54.0] | [0.0, -2.5, 100.0, 5.0] | [0.0, 0.0] |
| 1 | `Container` | GraphicsPalette,Image,ContentSizeFitterWrap,LayoutElement | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `KeyboardMouseShopPacksDialogView` | CanvasRenderer,GraphicsPalette,Image,SkinCenterShopPacksView | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `KeyboardMouseBattlePassDialogView` | CanvasRenderer,GraphicsPalette,Image,BattlePassBannerView | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `KeyboardMouseBattlePassRewardsView` | BattlePassRewardsView | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `KeyboardMouseVipDialogView` | CanvasRenderer | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `Header` | SkinCenterContainerView | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `Breadcrumb` | SkinCenterBreadcrumbView | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `Info` | SkinCenterInfoView,StateGroup,VerticalLayoutGroup | [1340.0, 102.0, 542.0, 346.0] | [69.79, 9.44, 28.23, 32.04] | [542.0, 346.0] |
| 2 | `QueueBottomPanel` | StateGameObject | [1562.0, 0.0, 320.0, 54.0] | [81.35, 0.0, 16.67, 5.0] | [320.0, 54.0] |
| 2 | `KeyboardMouseWeaponArrowsView` | SkinCenterArrowsView,StateRectTransform | [1118.0, 100.0, 208.0, 50.0] | [58.23, 9.26, 10.83, 4.63] | [208.0, 50.0] |
| 2 | `ScrollsContainer` | StateGroup,StateRectTransform | [38.0, 78.0, 488.0, 772.0] | [1.98, 7.22, 25.42, 71.48] | [488.0, -308.0] |
| 2 | `SideTabs` | - | [38.0, 126.0, 42.0, 724.0] | [1.98, 11.67, 2.19, 67.04] | [42.0, -356.0] |
| 2 | `ADD_CheckBoxMask` | CanvasRenderer,GraphicsPalette,Image,CanvasGroup | [634.0, 814.0, 207.28, 36.0] | [33.02, 75.37, 10.8, 3.33] | [207.28, 36.0] |
| 2 | `ColorContent` | CanvasRenderer,GraphicsPalette,Image,SkinCenterContainerView | [634.0, 850.0, 204.0, 0.0] | [33.02, 78.7, 10.62, 0.0] | [204.0, 0.0] |
| 2 | `GenderButton` | SkinCenterGenderToggleSwitchView | [1754.0, 908.0, 128.0, 50.0] | [91.35, 84.07, 6.67, 4.63] | [128.0, 50.0] |
| 2 | `Offers` | StateGameObject | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `KeyboardMouseBottomPanel` | - | [0.0, -27.0, 1920.0, 54.0] | [0.0, -2.5, 100.0, 5.0] | [0.0, 54.0] |
| 1 | `PurchaseStub` | CanvasRenderer,Image | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |

## space-realm_assets_all（`space-realm_assets_all.bundle`，2.2 MB）

- Canvas：1；UI 根树：21；RectTransform 节点：2534
- CanvasScaler：`{"Canvas": {"uiScaleMode": 0, "referenceResolution": {"x": 800.0, "y": 600.0}, "screenMatchMode": 0, "matchWidthOrHeight": 0.0, "referencePixelsPerUnit": 100.0, "scaleFactor": 1.0}}`
  - Canvas `Canvas` renderMode=2 sortingOrder=3

### space-realm_assets_all / -（根 `KeyboardMouseRealmUI`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `KeyboardMouseRealmUI` | RealmUiView,RealmHudActiveView,KeyboardRealmUiView,StateGroup | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `Vignette` | CanvasRenderer | [-1200.0, 0.0, 4320.0, 1080.0] | [-62.5, 0.0, 225.0, 100.0] | [2400.0, 0.0] |
| 2 | `Line1` | CanvasRenderer,Image | [2280.0, 0.0, 860.42, 1080.0] | [118.75, 0.0, 44.81, 100.0] | [-1299.58, 0.0] |
| 2 | `Line2` | CanvasRenderer,Image | [-1220.0, 0.0, 860.0, 1080.0] | [-63.54, 0.0, 44.79, 100.0] | [-1300.0, 0.0] |
| 2 | `Grad2` | CanvasRenderer,Image | [-360.0, 0.0, 360.0, 1080.0] | [-18.75, 0.0, 18.75, 100.0] | [360.0, 0.0] |
| 2 | `Image (1)` | CanvasRenderer,Image | [1560.0, 0.0, 360.0, 1080.0] | [81.25, 0.0, 18.75, 100.0] | [360.0, 0.0] |
| 1 | `CameraInputPointerView` | CanvasRenderer,GraphicsPalette,Image,CameraClickInputView | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `Shadow` | CanvasRenderer,GraphicsPalette,Image | [-139.13, 0.0, 2156.11, 246.63] | [-7.25, 0.0, 112.3, 22.84] | [236.11, 246.63] |
| 1 | `Shadow (2)` | CanvasRenderer,GraphicsPalette,Image | [-201.05, 1120.0, 2156.11, 246.63] | [-10.47, 103.7, 112.3, 22.84] | [236.11, 246.63] |
| 1 | `Shadow (1)` | CanvasRenderer,GraphicsPalette,Image | [-1208.62, -1066.62, 2417.25, 606.52] | [-62.95, -98.76, 125.9, 56.16] | [2417.25, 606.52] |
| 1 | `GameObject` | CanvasRenderer,Image,ContentSizeFitterWrap,LayoutElement | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `LocationMarkersContainer` | - | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `AdditionalMarkersContainer` | - | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `Locations` | - | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `RealmZoomPanel` | RealmZoomView | [33.0, 339.76, 115.2, 402.47] | [1.72, 31.46, 6.0, 37.27] | [115.2, 402.47] |
| 2 | `Legend` | - | [37.5, 867.9, 322.86, 174.0] | [1.95, 80.36, 16.82, 16.11] | [322.86, 174.0] |
| 2 | `MenuHint` | - | [1794.0, 1015.0, 86.0, 25.0] | [93.44, 93.98, 4.48, 2.31] | [86.0, 25.0] |
| 2 | `ZoomInCanvas` | RealmMapCanvas,CanvasGroup,AlphaCanvasGroupTweenAnimation | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `TopLeftNotificationsPanel` | VerticalLayoutGroupWrap | [36.7, 694.0, 57.0, 233.0] | [1.91, 64.26, 2.97, 21.57] | [57.0, 233.0] |
| 2 | `KeyboardMouseQuestTutorial` | QuestTutorialView,TweenGroup,TweenGroup,TweenGroup | [1609.0, 840.22, 278.0, 131.78] | [83.8, 77.8, 14.48, 12.2] | [278.0, 131.78] |
| 2 | `ChatGroup` | ChatHudView,RectMask2D,StateRectTransform | [-262.35, -162.25, 599.71, 384.5] | [-13.66, -15.02, 31.23, 35.6] | [599.71, 384.5] |
| 2 | `Locations` | LayoutGroupElement | [658.0, 30.0, 604.0, 84.0] | [34.27, 2.78, 31.46, 7.78] | [604.0, 84.0] |
| 2 | `SafeZone` | - | [430.0, 114.0, 1460.0, 816.0] | [22.4, 10.56, 76.04, 75.56] | [-460.0, -264.0] |

### space-realm_assets_all / -（根 `TouchRealmUI`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TouchRealmUI` | RealmUiView,RealmHudActiveView,TouchRealmUiView,StateGroup | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `CameraInputPointerView` | CanvasRenderer,GraphicsPalette,Image,CameraClickInputView | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `LocationMarkersContainer` | - | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `AdditionalMarkersContainer` | - | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `Shadow` | CanvasRenderer,GraphicsPalette,Image | [0.0, -0.0, 1920.0, 223.82] | [0.0, -0.0, 100.0, 20.72] | [0.0, 223.82] |
| 1 | `Shadow (2)` | CanvasRenderer,GraphicsPalette,Image | [0.0, 856.18, 1920.0, 223.82] | [0.0, 79.28, 100.0, 20.72] | [0.0, 223.82] |
| 1 | `Shadow (1)` | CanvasRenderer,GraphicsPalette,Image | [-1500.0, 1669.0, 3000.0, 550.0] | [-78.12, 154.54, 156.25, 50.93] | [3000.0, 550.0] |
| 1 | `RealmInfo` | RealmInfoView | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `InfoName` | - | [131.0, 915.0, 400.0, 120.0] | [6.82, 84.72, 20.83, 11.11] | [400.0, 120.0] |
| 1 | `btSideMenu` | Button,CanvasRenderer,GraphicsPalette,Image | [1714.1, 961.0, 74.0, 74.0] | [89.28, 88.98, 3.85, 6.85] | [74.0, 74.0] |
| 2 | `Icon` | CanvasRenderer,GraphicsPalette,Image | [1731.42, 977.5, 41.0, 41.0] | [90.18, 90.51, 2.14, 3.8] | [41.0, 41.0] |
| 1 | `ZoomPanel` | RealmZoomView | [1509.62, 463.61, 520.75, 76.39] | [78.63, 42.93, 27.12, 7.07] | [520.75, 76.39] |
| 2 | `Expansion` | CanvasRenderer,GraphicsPalette,Image,Button | [1702.53, 672.56, 134.95, 87.69] | [88.67, 62.27, 7.03, 8.12] | [134.95, 87.69] |
| 2 | `Decrease` | CanvasRenderer,GraphicsPalette,Image,Button | [1702.53, 235.75, 134.94, 80.91] | [88.67, 21.83, 7.03, 7.49] | [134.94, 80.91] |
| 2 | `ZoomSlider` | CanvasRenderer,Slider,SliderView | [1605.58, 490.71, 328.84, 10.0] | [83.62, 45.44, 17.13, 0.93] | [328.84, 10.0] |
| 1 | `Legend` | - | [131.0, 807.0, 396.0, 228.0] | [6.82, 74.72, 20.62, 21.11] | [396.0, 228.0] |
| 2 | `GameObject` | - | [131.0, 983.0, 396.0, 52.0] | [6.82, 91.02, 20.62, 4.81] | [396.0, 52.0] |
| 2 | `GameObject (1)` | - | [131.0, 927.0, 396.0, 52.0] | [6.82, 85.83, 20.62, 4.81] | [396.0, 52.0] |
| 2 | `GameObject (3)` | - | [131.0, 871.0, 396.0, 52.0] | [6.82, 80.65, 20.62, 4.81] | [396.0, 52.0] |
| 2 | `GameObject (2)` | - | [131.0, 814.3, 396.0, 52.0] | [6.82, 75.4, 20.62, 4.81] | [396.0, 52.0] |
| 1 | `ZoomInCanvas` | RealmMapCanvas,CanvasGroup,AlphaCanvasGroupTweenAnimation | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `InfoDistrict` | StateGroup,LayoutGroupElement,RealmSectorNameUiView,StateGroup | [771.29, 893.41, 377.43, 141.59] | [40.17, 82.72, 19.66, 13.11] | [377.43, 141.59] |
| 1 | `TopLeftNotificationsPanel` | LayoutGroupElement | [131.0, 549.49, 406.0, 337.51] | [6.82, 50.88, 21.15, 31.25] | [406.0, 337.51] |
| 2 | `TouchQuestTutorial` | LayoutGroupElement,QuestTutorialView | [131.0, 771.49, 406.0, 115.51] | [6.82, 71.43, 21.15, 10.7] | [406.0, 115.51] |
| 2 | `ClanShowdownButton` | ClanShowdownIconUiView,StateGroup,Animation,LayoutElementWrap | [131.0, 701.49, 180.0, 56.0] | [6.82, 64.95, 9.38, 5.19] | [180.0, 56.0] |
| 2 | `TouchSignalingTimer` | LayoutElement | [131.0, 631.49, 65.86, 56.0] | [6.82, 58.47, 3.43, 5.19] | [65.86, 56.0] |
| 2 | `TouchTaxesNotification` | LayoutGroupElement,IconNotificationView | [131.0, 549.49, 319.24, 68.0] | [6.82, 50.88, 16.63, 6.3] | [319.24, 68.0] |
| 1 | `Locations` | LayoutGroupElement | [-170.0, -4.0, 604.0, 84.0] | [-8.85, -0.37, 31.46, 7.78] | [604.0, 84.0] |
| 2 | `EffectButtonTutorial` | HighlightAnimationView,Animation,LayoutElementWrap | [-170.0, 0.44, 136.0, 67.12] | [-8.85, 0.04, 7.08, 6.22] | [136.0, 67.12] |
| 2 | `Home` | Button,ButtonView,ClickButtonView,PointerButtonView | [-170.0, -4.0, 136.0, 84.0] | [-8.85, -0.37, 7.08, 7.78] | [136.0, 84.0] |
| 2 | `Trade` | Button,ButtonView,ClickButtonView,PointerButtonView | [-14.0, -4.0, 136.0, 84.0] | [-0.73, -0.37, 7.08, 7.78] | [136.0, 84.0] |
| 2 | `Hub` | Button,ButtonView,ClickButtonView,PointerButtonView | [142.0, -4.0, 136.0, 84.0] | [7.4, -0.37, 7.08, 7.78] | [136.0, 84.0] |
| 2 | `Looty` | Button,ButtonView,ClickButtonView,PointerButtonView | [298.0, -4.0, 136.0, 84.0] | [15.52, -0.37, 7.08, 7.78] | [136.0, 84.0] |
| 1 | `ChatGroup` | ChatHudView | [734.0, 765.14, 500.0, 283.72] | [38.23, 70.85, 26.04, 26.27] | [500.0, 283.72] |
| 2 | `ChatPreview` | MiniChatView | [874.0, 783.0, 360.0, 150.0] | [45.52, 72.5, 18.75, 13.89] | [360.0, 150.0] |
| 2 | `btEChat` | Button,CanvasRenderer,GraphicsPalette,Image | [1160.0, 961.0, 74.0, 74.0] | [60.42, 88.98, 3.85, 6.85] | [74.0, 74.0] |

### space-realm_assets_all / -（根 `RealmSectorMarkerView`）

canvasSize=[64.0, 75.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `RealmSectorMarkerView` | RealmSectorMarkerView,TweenGroup,StateGroup,CanvasGroup | [0.0, 7.5, 64.0, 75.0] | [0.0, 0.0, 100.0, 100.0] | [64.0, 75.0] |
| 1 | `FlagContent` | CanvasGroup,AlphaCanvasGroupTweenAnimation | [15.42, 42.48, 33.17, 44.47] | [24.09, 46.64, 51.83, 59.29] | [33.17, 44.47] |
| 2 | `Background` | CanvasRenderer,GraphicsPalette,Image,StateGraphicColor | [15.38, 42.48, 33.24, 44.47] | [24.03, 46.64, 51.94, 59.29] | [33.24, 44.47] |
| 2 | `LIne` | CanvasRenderer,GraphicsPalette,Image,StateGameObject | [30.99, 69.34, 2.01, 33.11] | [48.42, 82.45, 3.15, 44.15] | [-31.16, 33.11] |
| 2 | `Emblem` | CanvasRenderer,GraphicsPalette,Image,StateGameObject | [18.25, 53.16, 27.5, 27.5] | [28.51, 60.88, 42.97, 36.67] | [27.5, 27.5] |
| 1 | `EmptyEmblem` | CanvasRenderer,Image,AlphaImageTweenAnimation | [7.0, 13.0, 44.0, 44.0] | [10.94, 7.33, 68.75, 58.67] | [44.0, 44.0] |
| 1 | `Name` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [-68.6, 23.0, 200.0, 24.0] | [-107.19, 20.67, 312.5, 32.0] | [200.0, 24.0] |
| 1 | `Tier` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [-68.0, 11.54, 200.0, 11.46] | [-106.25, 5.38, 312.5, 15.29] | [200.0, 11.46] |

### space-realm_assets_all / -（根 `TouchPopUpDistrictOwner`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TouchPopUpDistrictOwner` | CanvasRenderer,GraphicsPalette,Image,Animation | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `BgBlurButtonClose` | CanvasRenderer,GraphicsPalette,Image,Button | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `Content` | CanvasGroup,StateGroup | [-5.0, 90.0, 1930.0, 900.0] | [-0.26, 8.33, 100.52, 83.33] | [10.0, 900.0] |
| 2 | `Back` | Mask,CanvasRenderer,Image | [-5.0, 140.0, 1930.0, 800.0] | [-0.26, 12.96, 100.52, 74.07] | [0.0, 800.0] |
| 2 | `TextGroup` | CanvasGroup,LayoutGroupElement | [1010.0, 259.72, 920.0, 614.56] | [52.6, 24.05, 47.92, 56.9] | [920.0, 614.56] |
| 2 | `BottomPanel` | CanvasRenderer,GraphicsPalette,Image | [-5.0, 90.0, 1930.0, 120.0] | [-0.26, 8.33, 100.52, 11.11] | [0.0, 120.0] |
| 1 | `BtExit` | CanvasRenderer,GraphicsPalette,Image,CanvasGroup | [1693.0, 773.0, 89.0, 89.0] | [88.18, 71.57, 4.64, 8.24] | [89.0, 89.0] |
| 2 | `Bg` | CanvasRenderer,GraphicsPalette,Image | [1693.0, 773.0, 89.0, 89.0] | [88.18, 71.57, 4.64, 8.24] | [0.0, 0.0] |
| 2 | `Icon` | CanvasRenderer,GraphicsPalette,Image | [1716.18, 794.88, 42.64, 42.64] | [89.38, 73.6, 2.22, 3.95] | [42.64, 42.64] |

### space-realm_assets_all / -（根 `RealmLocationMarkerView`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `RealmLocationMarkerView` | CanvasRenderer,CanvasGroup,RealmLocationMarkerView,RealmMarkerSelectionView | [960.0, 540.0, 0.0, 0.0] | - | [0.0, 0.0] |
| 1 | `ScaleContainer` | CompositeButtonView,ClickButtonView,PointerButtonView,Button | [960.0, 590.0, 0.0, 0.0] | - | [0.0, 0.0] |
| 2 | `Location` | - | [910.0, 540.0, 100.0, 100.0] | - | [100.0, 100.0] |
| 2 | `ArrowHolder` | - | [910.0, 540.0, 100.0, 100.0] | - | [100.0, 100.0] |

### space-realm_assets_all / -（根 `KeyboardMouseTopRealmUI`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `KeyboardMouseTopRealmUI` | TopRealmUiView,TopRealmHudActiveView | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `InputHoldView` | CanvasRenderer,GlobalInputHoldView | [910.0, 490.0, 100.0, 100.0] | [47.4, 45.37, 5.21, 9.26] | [100.0, 100.0] |
| 2 | `UnlockProgressContainer` | CanvasRenderer,GraphicsPalette,Image | [925.0, 505.0, 70.0, 70.0] | [48.18, 46.76, 3.65, 6.48] | [-30.0, -30.0] |
| 1 | `MoneyPopupContainer` | - | [1804.0, 976.0, 0.0, 0.0] | [93.96, 90.37, 0.0, 0.0] | [0.0, 0.0] |
| 1 | `GlobalNotifications` | - | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `GlobalNotificationView` | Animation,GlobalNotificationView,ClickButtonView,Button | [960.0, 870.0, 0.0, 0.0] | [50.0, 80.56, 0.0, 0.0] | [0.0, 0.0] |
| 2 | `StartGvGNotificationView` | Animation,ClanShowdownNotificationView | [0.0, 870.0, 1920.0, 0.0] | [0.0, 80.56, 100.0, 0.0] | [0.0, 0.0] |
| 2 | `GlobalNotificationGvG` | Animation,AppointmentNotificationView | [960.0, 870.0, 0.0, 0.0] | [50.0, 80.56, 0.0, 0.0] | [0.0, 0.0] |
| 2 | `ConfiscationNotificationView` | Animation,ConfiscationNotificationView | [0.0, 870.0, 1920.0, 0.0] | [0.0, 80.56, 100.0, 0.0] | [0.0, 0.0] |
| 2 | `SignalingtNotification` | Animation,ClanShowdownNotificationView,PlotAlarmNotificationView,StateGroup | [0.0, 870.0, 1920.0, 0.0] | [0.0, 80.56, 100.0, 0.0] | [0.0, 0.0] |
| 2 | `EvictedNotification` | Animation,EvictedAlarmNotificationView | [0.0, 870.0, 1920.0, 0.0] | [0.0, 80.56, 100.0, 0.0] | [0.0, 0.0] |
| 2 | `CollectTaxesNotification` | CanvasRenderer,TaxPointGlobalNotificationView,TweenGroup,TweenGroup | [700.0, 738.0, 520.0, 80.0] | [36.46, 68.33, 27.08, 7.41] | [520.0, 80.0] |
| 2 | `CollectProtectionFeeNotification` | CanvasRenderer,TaxPointGlobalNotificationView,TweenGroup,TweenGroup | [700.0, 738.0, 520.0, 80.0] | [36.46, 68.33, 27.08, 7.41] | [520.0, 80.0] |
| 2 | `RealmSectorNotifications` | - | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `NotificationRouletteWinners` | Animation,WinnersNotificationView | [0.0, 870.0, 1920.0, 0.0] | [0.0, 80.56, 100.0, 0.0] | [0.0, 0.0] |
| 2 | `RouletteNotificationNumber` | Animation,WinnerNumberNotificationView | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |

### space-realm_assets_all / -（根 `TouchConfiscationDialog`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TouchConfiscationDialog` | CanvasRenderer,Animation,ConfiscationPopupView | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `BackPanel` | CanvasRenderer,Image | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `BgBlurButtonClose` | CanvasRenderer,GraphicsPalette,Image,Button | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `Content` | CanvasGroup | [0.0, 90.0, 1920.0, 900.0] | [0.0, 8.33, 100.0, 83.33] | [0.0, 900.0] |
| 2 | `Back` | Mask,CanvasRenderer,Image | [0.0, 90.0, 1920.0, 900.0] | [0.0, 8.33, 100.0, 83.33] | [0.0, 900.0] |
| 2 | `TextGroup` | CanvasGroup,LayoutGroupElement | [1028.0, 334.59, 894.0, 510.83] | [53.54, 30.98, 46.56, 47.3] | [894.0, 510.83] |
| 2 | `BottomPanel` | CanvasRenderer,GraphicsPalette,Image,HorizontalLayoutGroup | [-10.0, 90.0, 1940.0, 120.0] | [-0.52, 8.33, 101.04, 11.11] | [20.0, 120.0] |
| 1 | `ShowNoMore` | CanvasRenderer,GraphicsPalette,Image,CanvasGroup | [1506.03, 140.0, 371.97, 70.0] | [78.44, 12.96, 19.37, 6.48] | [371.97, 70.0] |
| 2 | `Bg` | CanvasRenderer,GraphicsPalette,Image,LayoutElement | [1506.03, 140.0, 371.97, 70.0] | [78.44, 12.96, 19.37, 6.48] | [0.0, 0.0] |
| 2 | `bg` | CanvasRenderer,GraphicsPalette,Image,LayoutElementWrap | [1506.03, 140.0, 371.97, 70.0] | [78.44, 12.96, 19.37, 6.48] | [0.0, 0.0] |
| 2 | `Bg` | CanvasRenderer,GraphicsPalette,Image,LayoutElementWrap | [1522.03, 148.0, 54.0, 54.0] | [79.27, 13.7, 2.81, 5.0] | [54.0, 54.0] |
| 2 | `Description` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [1586.03, 158.59, 271.97, 32.82] | [82.61, 14.68, 14.17, 3.04] | [271.97, 32.82] |

### space-realm_assets_all / -（根 `TouchRealmInfoPanelGlobalMap`）

canvasSize=[744.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TouchRealmInfoPanelGlobalMap` | CanvasRenderer,GraphicsPalette,Image,RealmInfoPanelDialogView | [-120.0, 0.0, 744.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [744.0, 0.0] |
| 1 | `Bg` | CanvasRenderer,GraphicsPalette,Image,UIBlurReceiver | [-120.0, 0.0, 744.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, -0.0] |
| 1 | `Header` | CanvasRenderer,RealmInfoTitleView,StateGroup,LayoutGroupElement | [-120.0, 890.0, 744.0, 190.0] | [0.0, 82.41, 100.0, 17.59] | [744.0, 190.0] |
| 2 | `Bg` | CanvasRenderer,GraphicsPalette,Image,LayoutElement | [-120.0, 890.0, 744.0, 190.0] | [0.0, 82.41, 100.0, 17.59] | [0.0, 0.0] |
| 2 | `Info` | RectMask2D,LayoutGroupElement,LayoutElement | [-120.0, 890.0, 744.0, 190.0] | [0.0, 82.41, 100.0, 17.59] | [744.0, 190.0] |
| 2 | `Image` | LayoutElement,StateGameObject | [-120.0, 700.0, 744.0, 190.0] | [0.0, 64.81, 100.0, 17.59] | [744.0, 190.0] |
| 1 | `ButtonClose` | CanvasRenderer,GraphicsPalette,Image,ClickButtonView | [504.0, 952.2, 120.0, 100.0] | [83.87, 88.17, 16.13, 9.26] | [120.0, 100.0] |
| 2 | `Bg` | CanvasRenderer,GraphicsPalette,Image | [527.13, 969.47, 73.73, 73.73] | [86.98, 89.77, 9.91, 6.83] | [73.73, 73.73] |
| 1 | `ScrollView` | CanvasRenderer,GraphicsPalette,Image,ScrollRect | [-120.0, 273.0, 744.0, 602.0] | [0.0, 25.28, 100.0, 55.74] | [744.0, -478.0] |
| 2 | `Viewport` | CanvasRenderer,Image,Mask | [-120.0, 273.0, 0.0, 0.0] | [0.0, 25.28, 0.0, 0.0] | [0.0, 0.0] |
| 2 | `Scrollbar` | CanvasRenderer,GraphicsPalette,Image,Scrollbar | [604.0, 293.0, 10.0, 562.0] | [97.31, 27.13, 1.34, 52.04] | [10.0, -40.0] |
| 1 | `BottomPanel` | CanvasRenderer,LayoutGroupElement,LayoutElement | [-120.0, 0.0, 744.0, 490.0] | [0.0, 0.0, 100.0, 45.37] | [744.0, 490.0] |
| 2 | `Bg` | CanvasRenderer,GraphicsPalette,Image,LayoutElement | [-120.0, 0.0, 744.0, 490.0] | [0.0, 0.0, 100.0, 45.37] | [0.0, 0.0] |
| 2 | `BetButton` | CanvasRenderer,GraphicsPalette,Image,Button | [-78.0, 370.0, 660.0, 80.0] | [5.65, 34.26, 88.71, 7.41] | [660.0, 80.0] |
| 2 | `ButtonBuySettlement` | CanvasRenderer,GraphicsPalette,Image,Button | [-78.0, 260.0, 660.0, 80.0] | [5.65, 24.07, 88.71, 7.41] | [660.0, 80.0] |
| 2 | `TwoButtonsEnter` | RealmInfoTwoButtonsEnterView,CanvasRenderer,LayoutElement,LayoutGroupElement | [-78.0, 260.0, 660.0, 80.0] | [5.65, 24.07, 88.71, 7.41] | [660.0, 80.0] |
| 2 | `LocationButton` | CanvasRenderer,GraphicsPalette,Image,Button | [-78.0, 150.0, 660.0, 80.0] | [5.65, 13.89, 88.71, 7.41] | [660.0, 80.0] |
| 2 | `LocationButtonSolo` | CanvasRenderer,GraphicsPalette,Image,Button | [-78.0, 150.0, 660.0, 80.0] | [5.65, 13.89, 88.71, 7.41] | [660.0, 80.0] |
| 2 | `ButtonPrison` | CanvasRenderer,LayoutElement | [-78.0, 40.0, 660.0, 80.0] | [5.65, 3.7, 88.71, 7.41] | [660.0, 80.0] |

### space-realm_assets_all / -（根 `KeyboardMouseRealmInfoPanelGlobalMap`）

canvasSize=[412.0, 635.02001953125] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `KeyboardMouseRealmInfoPanelGlobalMap` | CanvasRenderer,GraphicsPalette,Image,RealmInfoPanelDialogView | [779.0, -265.01, 412.0, 635.02] | [0.0, 0.0, 100.0, 100.0] | [412.0, 635.02] |
| 1 | `Bg` | CanvasRenderer,GraphicsPalette,Image,UIBlurReceiver | [779.0, -265.01, 412.0, 635.02] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `Border` | CanvasRenderer,GraphicsPalette,Image,LayoutElement | [779.0, -265.01, 412.0, 635.02] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `Header` | CanvasRenderer,RealmInfoTitleView,StateGroup,LayoutGroupElement | [779.0, 278.01, 412.0, 92.0] | [0.0, 85.51, 100.0, 14.49] | [412.0, 92.0] |
| 2 | `Info` | LayoutElement,RectMask2D,LayoutGroupElement | [779.0, 278.01, 412.0, 92.0] | [0.0, 85.51, 100.0, 14.49] | [412.0, 92.0] |
| 2 | `Image` | LayoutElement,StateGameObject,RectMask2D | [779.0, 134.01, 412.0, 144.0] | [0.0, 62.84, 100.0, 22.68] | [412.0, 144.0] |
| 1 | `Scroll View` | CanvasRenderer,ScrollRect,LayoutElement,LayoutGroupElement | [779.0, 52.99, 412.0, 215.02] | [0.0, 50.08, 100.0, 33.86] | [412.0, 215.02] |
| 2 | `Viewport` | CanvasRenderer,RectMask2D,GraphicsPalette,Image | [779.0, 52.99, 0.0, 0.0] | [0.0, 50.08, 0.0, 0.0] | [0.0, 0.0] |
| 2 | `Scrollbar` | CanvasRenderer,GraphicsPalette,Image,Scrollbar | [1178.0, 52.99, 6.0, 215.02] | [96.84, 50.08, 1.46, 33.86] | [6.0, 0.0] |
| 1 | `BottomPanel` | CanvasRenderer,GraphicsPalette,Image,LayoutElement | [779.0, -265.01, 412.0, 308.0] | [0.0, 0.0, 100.0, 48.5] | [412.0, 308.0] |
| 2 | `ButtonBuySettlement` | CanvasRenderer,GraphicsPalette,Image,Button | [803.0, -9.01, 364.0, 42.0] | [5.83, 40.31, 88.35, 6.61] | [364.0, 42.0] |
| 2 | `BetButton` | CanvasRenderer,GraphicsPalette,Image,Button | [803.0, -71.01, 364.0, 42.0] | [5.83, 30.55, 88.35, 6.61] | [364.0, 42.0] |
| 2 | `TwoButtonsEnter` | RealmInfoTwoButtonsEnterView,LayoutElement,LayoutGroupElement | [779.0, -195.01, 412.0, 100.0] | [0.0, 11.02, 100.0, 15.75] | [412.0, 100.0] |
| 2 | `LocationButton` | CanvasRenderer,GraphicsPalette,Image,Button | [803.0, -137.01, 364.0, 42.0] | [5.83, 20.16, 88.35, 6.61] | [364.0, 42.0] |
| 2 | `SoloLocationButton` | CanvasRenderer,GraphicsPalette,Image,Button | [803.0, -133.01, 364.0, 42.0] | [5.83, 20.79, 88.35, 6.61] | [364.0, 42.0] |
| 2 | `ButtonPrison` | LayoutElement,LayoutGroupElement | [779.0, -195.01, 412.0, 42.0] | [0.0, 11.02, 100.0, 6.61] | [412.0, 42.0] |
| 2 | `Line` | LayoutElement | [779.0, -265.01, 412.0, 50.0] | [0.0, 0.0, 100.0, 7.87] | [412.0, 50.0] |

### space-realm_assets_all / -（根 `KeybordMouseConquestSectorDialog`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `KeybordMouseConquestSectorDialog` | CanvasRenderer,Animation,ConquestSectorDialogView | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `BgBlurButtonClose` | CanvasRenderer,GraphicsPalette,Image,Button | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `Content` | CanvasGroup,RectMask2D,StateGroup | [-5.0, 246.0, 1930.0, 588.0] | [-0.26, 22.78, 100.52, 54.44] | [10.0, 588.0] |
| 2 | `Back` | CanvasRenderer,Image,Mask,CanvasGroup | [-10.0, 259.77, 1940.0, 573.73] | [-0.52, 24.05, 101.04, 53.12] | [10.0, 573.73] |
| 2 | `TextGroup` | CanvasGroup,LayoutGroupElement | [1030.0, 352.71, 640.0, 438.58] | [53.65, 32.66, 33.33, 40.61] | [640.0, 438.58] |
| 2 | `BottomPanel` | CanvasRenderer,GraphicsPalette,Image | [-5.0, 246.0, 1930.0, 64.0] | [-0.26, 22.78, 100.52, 5.93] | [0.0, 64.0] |
| 1 | `Container` | ContentSizeFitterWrap,LayoutElement,CanvasRenderer,GraphicsPalette | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `BtExit` | HoldPointerButtonView,ClickButtonView,PointerButtonView,CompositeButtonView | [-8.31, -5.2, 92.61, 32.41] | [-0.43, -0.48, 4.82, 3.0] | [92.61, 32.41] |

### space-realm_assets_all / -（根 `KeyboardMouseBuySettlementDialog`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `KeyboardMouseBuySettlementDialog` | CanvasRenderer,BuySettlementView,Animation | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `BgBlurButtonClose` | CanvasRenderer,GraphicsPalette,Image,Button | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `Content` | CanvasGroup | [-5.0, 246.0, 1930.0, 588.0] | [-0.26, 22.78, 100.52, 54.44] | [10.0, 588.0] |
| 2 | `Back` | CanvasRenderer,Image,Mask,CanvasGroup | [-5.0, 246.0, 1930.0, 588.0] | [-0.26, 22.78, 100.52, 54.44] | [0.0, 588.0] |
| 2 | `TextGroup` | CanvasGroup,LayoutGroupElement | [1030.0, 330.6, 640.0, 482.79] | [53.65, 30.61, 33.33, 44.7] | [640.0, 482.79] |
| 2 | `BottomPanel` | CanvasRenderer,GraphicsPalette,Image | [-5.0, 246.0, 1930.0, 64.0] | [-0.26, 22.78, 100.52, 5.93] | [0.0, 64.0] |
| 1 | `BtExit` | CanvasGroup | [-25.55, -7.55, 127.09, 41.1] | [-1.33, -0.7, 6.62, 3.81] | [127.09, 41.1] |
| 2 | `BtExit` | HoldPointerButtonView,ClickButtonView,PointerButtonView,CompositeButtonView | [-78.81, -23.25, 106.61, 32.41] | [-4.1, -2.15, 5.55, 3.0] | [106.61, 32.41] |

### space-realm_assets_all / -（根 `TouchConquestCentralSectorDialog`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TouchConquestCentralSectorDialog` | Animation,ConquestSectorDialogView | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `BgBlurButtonClose` | CanvasRenderer,GraphicsPalette,Image,Button | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `Content` | CanvasGroup,RectMask2D,StateGroup | [-5.0, 80.0, 1930.0, 920.0] | [-0.26, 7.41, 100.52, 85.19] | [10.0, 920.0] |
| 2 | `Back` | Mask,CanvasRenderer,Image | [-15.0, 200.0, 1950.0, 800.0] | [-0.78, 18.52, 101.56, 74.07] | [20.0, 800.0] |
| 2 | `TextGroup` | CanvasGroup,LayoutGroupElement | [990.0, 266.92, 920.0, 666.16] | [51.56, 24.71, 47.92, 61.68] | [920.0, 666.16] |
| 2 | `BottomPanel` | CanvasRenderer,GraphicsPalette,Image | [-5.0, 80.0, 1930.0, 120.0] | [-0.26, 7.41, 100.52, 11.11] | [0.0, 120.0] |
| 1 | `BtExit` | CanvasRenderer,GraphicsPalette,Image,CanvasGroup | [1693.0, 797.0, 89.0, 89.0] | [88.18, 73.8, 4.64, 8.24] | [89.0, 89.0] |
| 2 | `Bg` | CanvasRenderer,GraphicsPalette,Image | [1693.0, 797.0, 89.0, 89.0] | [88.18, 73.8, 4.64, 8.24] | [0.0, 0.0] |
| 2 | `Icon` | CanvasRenderer,GraphicsPalette,Image | [1716.18, 818.88, 42.64, 42.64] | [89.38, 75.82, 2.22, 3.95] | [42.64, 42.64] |

### space-realm_assets_all / -（根 `TouchBonusDetails`）

canvasSize=[648.0, 32.81999969482422] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TouchBonusDetails` | LayoutGroupElement,RealmInfoBonusView | [-121.5, -195.23, 648.0, 32.82] | [0.0, 0.0, 100.0, 100.0] | [648.0, 32.82] |
| 1 | `Icon` | CanvasRenderer,GraphicsPalette,Image,LayoutElement | [-121.5, -191.71, 28.0, 28.0] | [0.0, 10.73, 4.32, 85.31] | [28.0, 28.0] |
| 1 | `Text (TMP)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [-121.5, -195.23, 648.0, 32.82] | [0.0, 0.0, 100.0, 100.0] | [648.0, 32.82] |

### space-realm_assets_all / -（根 `RealmHomeMarkerView`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `RealmHomeMarkerView` | CanvasRenderer,CanvasGroup,RealmHomeMarkerView,RealmMarkerSelectionView | [960.0, 540.0, 0.0, 0.0] | - | [0.0, 0.0] |
| 1 | `ScaleContainer` | CompositeButtonView,ClickButtonView,PointerButtonView,Button | [960.0, 540.0, 0.0, 0.0] | - | [0.0, 0.0] |
| 2 | `ArrowHolder` | - | [910.0, 490.0, 100.0, 100.0] | - | [100.0, 100.0] |
| 2 | `IconGroupHome` | StateGroup,CanvasRenderer,VerticalLayoutGroupWrap | [910.0, 540.0, 100.0, 150.0] | - | [100.0, 150.0] |

### space-realm_assets_all / -（根 `KeyboardBonusDetails`）

canvasSize=[357.0, 18.760000228881836] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `KeyboardBonusDetails` | LayoutGroupElement,RealmInfoBonusView | [24.0, -202.26, 357.0, 18.76] | [0.0, 0.0, 100.0, 100.0] | [357.0, 18.76] |
| 1 | `Icon` | CanvasRenderer,GraphicsPalette,Image,LayoutElement | [24.0, -198.5, 12.0, 12.0] | [0.0, 20.04, 3.36, 63.97] | [12.0, 12.0] |
| 1 | `Text (TMP)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [24.0, -202.26, 357.0, 18.76] | [0.0, 0.0, 100.0, 100.0] | [357.0, 18.76] |

### space-realm_assets_all / -（根 `TouchBuySettlementDialog`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TouchBuySettlementDialog` | CanvasRenderer,BuySettlementView,Animation | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `BgBlurButtonClose` | CanvasRenderer,GraphicsPalette,Image,Button | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `Content` | CanvasGroup | [-5.0, 65.0, 1930.0, 950.0] | [-0.26, 6.02, 100.52, 87.96] | [10.0, 950.0] |
| 2 | `Back` | Mask,CanvasRenderer,Image | [-5.0, 185.0, 1930.0, 830.0] | [-0.26, 17.13, 100.52, 76.85] | [0.0, 830.0] |
| 2 | `TextGroup` | CanvasGroup,LayoutGroupElement | [1008.0, 231.54, 920.0, 724.92] | [52.5, 21.44, 47.92, 67.12] | [920.0, 724.92] |
| 2 | `BottomPanel` | CanvasRenderer,GraphicsPalette,Image | [-5.0, 65.0, 1930.0, 120.0] | [-0.26, 6.02, 100.52, 11.11] | [0.0, 120.0] |
| 1 | `BtExit` | CanvasRenderer,GraphicsPalette,Image,CanvasGroup | [1687.0, 862.0, 89.0, 89.0] | [87.86, 79.81, 4.64, 8.24] | [89.0, 89.0] |
| 2 | `Bg` | CanvasRenderer,GraphicsPalette,Image | [1687.0, 862.0, 89.0, 89.0] | [87.86, 79.81, 4.64, 8.24] | [0.0, 0.0] |
| 2 | `Icon` | CanvasRenderer,GraphicsPalette,Image | [1710.18, 883.88, 42.64, 42.64] | [89.07, 81.84, 2.22, 3.95] | [42.64, 42.64] |

### space-realm_assets_all / -（根 `KeybordMouseConquestCentralSectorDialog`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `KeybordMouseConquestCentralSectorDialog` | CanvasRenderer,Animation,ConquestSectorDialogView | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `BgBlurButtonClose` | CanvasRenderer,GraphicsPalette,Image,Button | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `Content` | CanvasGroup,RectMask2D,StateGroup | [-5.0, 246.0, 1930.0, 588.0] | [-0.26, 22.78, 100.52, 54.44] | [10.0, 588.0] |
| 2 | `Back` | CanvasRenderer,Image,Mask,CanvasGroup | [-5.0, 256.0, 1930.0, 578.0] | [-0.26, 23.7, 100.52, 53.52] | [0.0, 578.0] |
| 2 | `TextGroup` | CanvasGroup,LayoutGroupElement | [1030.0, 372.96, 640.0, 398.07] | [53.65, 34.53, 33.33, 36.86] | [640.0, 398.07] |
| 2 | `BottomPanel` | CanvasRenderer,GraphicsPalette,Image | [-5.0, 246.0, 1930.0, 64.0] | [-0.26, 22.78, 100.52, 5.93] | [0.0, 64.0] |
| 1 | `Container` | ContentSizeFitterWrap,LayoutElement,CanvasRenderer,GraphicsPalette | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `BtExit` | HoldPointerButtonView,ClickButtonView,PointerButtonView,CompositeButtonView | [-8.31, -5.2, 92.61, 32.41] | [-0.43, -0.48, 4.82, 3.0] | [92.61, 32.41] |

### space-realm_assets_all / -（根 `RealmAdditionalMarkersView`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `RealmAdditionalMarkersView` | RealmAdditionalMarkersView | [960.0, 540.0, 0.0, 0.0] | - | [0.0, 0.0] |
| 1 | `MarkersContainer` | HorizontalLayoutGroupWrap,ContentSizeFitterWrap | [920.0, 548.0, 80.0, 100.0] | - | [80.0, 100.0] |
| 2 | `Tax` | CanvasRenderer | [900.0, 548.0, 40.0, 0.0] | - | [40.0, 0.0] |
| 2 | `SpacerSmall` | CanvasRenderer | [959.0, 548.0, 38.0, 100.0] | - | [38.0, 100.0] |
| 2 | `SpacerBig` | CanvasRenderer | [966.0, 548.0, 88.0, 100.0] | - | [88.0, 100.0] |
| 2 | `Members` | CanvasRenderer,VerticalLayoutGroupWrap | [900.0, 548.0, 40.0, 0.0] | - | [40.0, 0.0] |

### space-realm_assets_all / Canvas（根 `Canvas`）

canvasSize=[1920.0, 1080.0] renderMode=2

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `Canvas` | Canvas,CanvasScaler | [960.0, 540.01, 0.0, 0.0] | - | [0.0, 0.0] |
| 1 | `AlwaysVisible` | CanvasGroup | [960.0, 540.01, 0.0, 0.0] | - | [0.0, 0.0] |
| 1 | `Detail_0` | CanvasGroup,AlphaCanvasGroupTweenAnimation,RealmMapCanvas | [960.0, 540.01, 0.0, 0.0] | - | [0.0, 0.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [946.33, 534.25, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [945.82, 533.37, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [946.83, 533.37, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [947.85, 533.37, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [948.86, 533.37, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [949.87, 533.37, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [946.33, 532.49, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [947.34, 532.49, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [948.35, 532.49, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [949.37, 532.49, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [950.38, 532.49, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [946.83, 531.61, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [947.85, 531.61, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [948.86, 531.61, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [949.87, 531.61, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [950.89, 531.61, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [946.33, 530.74, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [947.34, 530.74, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [948.35, 530.74, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [950.38, 530.74, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [951.39, 530.74, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [945.82, 529.86, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [946.83, 529.86, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [947.85, 529.86, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [950.89, 529.86, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [951.9, 529.86, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [945.31, 528.98, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [946.33, 528.98, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [947.34, 528.98, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [948.35, 528.98, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [950.38, 528.98, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [951.39, 528.98, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [952.41, 528.98, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [945.82, 528.1, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [946.83, 528.1, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [947.85, 528.1, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [948.86, 528.1, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [949.87, 528.1, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [950.89, 528.1, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [951.9, 528.1, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [952.91, 528.1, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [947.34, 527.23, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [948.35, 527.23, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [949.37, 527.23, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [950.38, 527.23, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [951.39, 527.23, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [952.41, 527.23, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [947.85, 526.35, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [948.86, 526.35, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [949.87, 526.35, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [950.89, 526.35, 1.0, 1.0] | - | [1.0, 1.0] |
| 1 | `Detail_1` | CanvasGroup,AlphaCanvasGroupTweenAnimation,RealmMapCanvas | [960.0, 540.01, 0.0, 0.0] | - | [0.0, 0.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [945.82, 543.9, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [946.83, 543.9, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [947.85, 543.9, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [948.86, 543.9, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [944.3, 543.02, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [945.31, 543.02, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [946.33, 543.02, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [947.34, 543.02, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [948.35, 543.02, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [949.37, 543.02, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [950.38, 543.02, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [944.81, 542.14, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [945.82, 542.14, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [946.83, 542.14, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [947.85, 542.14, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [948.86, 542.14, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [949.87, 542.14, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [950.89, 542.14, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [944.3, 541.26, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [945.31, 541.26, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [946.33, 541.26, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [949.37, 541.26, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [950.38, 541.26, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [951.39, 541.26, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [944.81, 540.39, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [945.82, 540.39, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [946.83, 540.39, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [949.87, 540.39, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [950.89, 540.39, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [944.3, 539.51, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [945.31, 539.51, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [946.33, 539.51, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [947.34, 539.51, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [948.35, 539.51, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [949.37, 539.51, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [950.38, 539.51, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [951.39, 539.51, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [944.81, 538.63, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [945.82, 538.63, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [946.83, 538.63, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [947.85, 538.63, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [948.86, 538.63, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [949.87, 538.63, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [950.89, 538.63, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [946.33, 537.76, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [948.35, 537.76, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [949.37, 537.76, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [950.38, 537.76, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [946.83, 536.88, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [947.85, 536.88, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [948.86, 536.88, 1.0, 1.0] | - | [1.0, 1.0] |
| 1 | `Detail_2` | CanvasGroup,AlphaCanvasGroupTweenAnimation,RealmMapCanvas | [960.0, 540.01, 0.0, 0.0] | - | [0.0, 0.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [954.43, 553.55, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [953.93, 552.67, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [954.94, 552.67, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [955.95, 552.67, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [956.97, 552.67, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [957.98, 552.67, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [958.99, 552.67, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [953.42, 551.79, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [954.43, 551.79, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [955.45, 551.79, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [956.46, 551.79, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [957.47, 551.79, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [958.49, 551.79, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [959.5, 551.79, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [952.91, 550.92, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [953.93, 550.92, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [955.95, 550.92, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [956.97, 550.92, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [958.99, 550.92, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [960.01, 550.92, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [953.42, 550.04, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [954.43, 550.04, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [955.45, 550.04, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [957.47, 550.04, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [958.49, 550.04, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [959.5, 550.04, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [952.91, 549.16, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [953.93, 549.16, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [954.94, 549.16, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [957.98, 549.16, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [958.99, 549.16, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [960.01, 549.16, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [953.42, 548.28, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [954.43, 548.28, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [955.45, 548.28, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [956.46, 548.28, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [957.47, 548.28, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [959.5, 548.28, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [953.93, 547.41, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [954.94, 547.41, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [955.95, 547.41, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [956.97, 547.41, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [957.98, 547.41, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [958.99, 547.41, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [954.43, 546.53, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [955.45, 546.53, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [956.46, 546.53, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [957.47, 546.53, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [958.49, 546.53, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [956.97, 545.65, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [957.98, 545.65, 1.0, 1.0] | - | [1.0, 1.0] |
| 1 | `Detail_3` | CanvasGroup,AlphaCanvasGroupTweenAnimation,RealmMapCanvas | [960.0, 540.01, 0.0, 0.0] | - | [0.0, 0.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [970.65, 548.28, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [971.66, 548.28, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [972.67, 548.28, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [968.11, 547.41, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [969.13, 547.41, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [970.14, 547.41, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [971.15, 547.41, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [972.17, 547.41, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [973.18, 547.41, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [967.61, 546.53, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [968.62, 546.53, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [969.63, 546.53, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [970.65, 546.53, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [971.66, 546.53, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [972.67, 546.53, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [973.69, 546.53, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [967.1, 545.65, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [968.11, 545.65, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [969.13, 545.65, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [970.14, 545.65, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [971.15, 545.65, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [972.17, 545.65, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [973.18, 545.65, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [966.59, 544.77, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [967.61, 544.77, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [968.62, 544.77, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [970.65, 544.77, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [972.67, 544.77, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [966.09, 543.9, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [967.1, 543.9, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [968.11, 543.9, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [971.15, 543.9, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [972.17, 543.9, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [973.18, 543.9, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [966.59, 543.02, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [967.61, 543.02, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [968.62, 543.02, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [969.63, 543.02, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [970.65, 543.02, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [971.66, 543.02, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [972.67, 543.02, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [967.1, 542.14, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [968.11, 542.14, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [969.13, 542.14, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [970.14, 542.14, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [971.15, 542.14, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [972.17, 542.14, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [967.61, 541.26, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [968.62, 541.26, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [969.63, 541.26, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [970.65, 541.26, 1.0, 1.0] | - | [1.0, 1.0] |
| 1 | `Detail_4` | CanvasGroup,AlphaCanvasGroupTweenAnimation,RealmMapCanvas | [960.0, 540.01, 0.0, 0.0] | - | [0.0, 0.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [975.21, 540.39, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [977.23, 540.39, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [972.67, 539.51, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [973.69, 539.51, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [974.7, 539.51, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [975.71, 539.51, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [976.73, 539.51, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [977.74, 539.51, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [971.15, 538.63, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [972.17, 538.63, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [973.18, 538.63, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [974.19, 538.63, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [975.21, 538.63, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [976.22, 538.63, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [977.23, 538.63, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [970.65, 537.76, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [971.66, 537.76, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [972.67, 537.76, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [974.7, 537.76, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [975.71, 537.76, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [976.73, 537.76, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [977.74, 537.76, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [970.14, 536.88, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [971.15, 536.88, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [972.17, 536.88, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [976.22, 536.88, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [977.23, 536.88, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [970.65, 536.0, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [971.66, 536.0, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [972.67, 536.0, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [973.69, 536.0, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [974.7, 536.0, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [975.71, 536.0, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [976.73, 536.0, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [977.74, 536.0, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [972.17, 535.12, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [973.18, 535.12, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [974.19, 535.12, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [975.21, 535.12, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [976.22, 535.12, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [977.23, 535.12, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [972.67, 534.25, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [973.69, 534.25, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [974.7, 534.25, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [975.71, 534.25, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [976.73, 534.25, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [974.19, 533.37, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [975.21, 533.37, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [976.22, 533.37, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [974.7, 532.49, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [975.71, 532.49, 1.0, 1.0] | - | [1.0, 1.0] |
| 1 | `Detail_5` | CanvasGroup,AlphaCanvasGroupTweenAnimation,RealmMapCanvas | [960.0, 540.01, 0.0, 0.0] | - | [0.0, 0.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [973.18, 529.86, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [974.19, 529.86, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [975.21, 529.86, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [972.67, 528.98, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [973.69, 528.98, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [974.7, 528.98, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [975.71, 528.98, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [970.14, 528.1, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [971.15, 528.1, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [972.17, 528.1, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [973.18, 528.1, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [974.19, 528.1, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [975.21, 528.1, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [976.22, 528.1, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [967.61, 527.23, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [968.62, 527.23, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [969.63, 527.23, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [970.65, 527.23, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [971.66, 527.23, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [972.67, 527.23, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [973.69, 527.23, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [974.7, 527.23, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [975.71, 527.23, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [968.11, 526.35, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [970.14, 526.35, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [972.17, 526.35, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [973.18, 526.35, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [974.19, 526.35, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [975.21, 526.35, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [967.61, 525.47, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [968.62, 525.47, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [969.63, 525.47, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [972.67, 525.47, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [973.69, 525.47, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [974.7, 525.47, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [967.1, 524.59, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [968.11, 524.59, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [969.13, 524.59, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [970.14, 524.59, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [971.15, 524.59, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [972.17, 524.59, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [973.18, 524.59, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [974.19, 524.59, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [966.59, 523.72, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [967.61, 523.72, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [968.62, 523.72, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [969.63, 523.72, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [970.65, 523.72, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [972.67, 523.72, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [973.69, 523.72, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [970.14, 522.84, 1.0, 1.0] | - | [1.0, 1.0] |
| 1 | `Detail_6` | CanvasGroup,AlphaCanvasGroupTweenAnimation,RealmMapCanvas | [960.0, 540.01, 0.0, 0.0] | - | [0.0, 0.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [951.9, 538.63, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [951.39, 537.76, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [952.41, 537.76, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [953.42, 537.76, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [954.43, 537.76, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [955.45, 537.76, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [951.9, 536.88, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [952.91, 536.88, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [953.93, 536.88, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [954.94, 536.88, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [951.39, 536.0, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [952.41, 536.0, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [955.45, 536.0, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [956.46, 536.0, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [950.89, 535.12, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [951.9, 535.12, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [952.91, 535.12, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [953.93, 535.12, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [954.94, 535.12, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [955.95, 535.12, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [956.97, 535.12, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [951.39, 534.25, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [952.41, 534.25, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [953.42, 534.25, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [955.45, 534.25, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [956.46, 534.25, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [957.47, 534.25, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [951.9, 533.37, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [952.91, 533.37, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [955.95, 533.37, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [956.97, 533.37, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [957.98, 533.37, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [951.39, 532.49, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [952.41, 532.49, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [953.42, 532.49, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [954.43, 532.49, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [955.45, 532.49, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [956.46, 532.49, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [951.9, 531.61, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [952.91, 531.61, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [954.94, 531.61, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [956.97, 531.61, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [953.42, 530.74, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [954.43, 530.74, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [955.45, 530.74, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [956.46, 530.74, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [953.93, 529.86, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [954.94, 529.86, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [955.95, 529.86, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [956.97, 529.86, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [956.46, 528.98, 1.0, 1.0] | - | [1.0, 1.0] |
| 1 | `Detail_7` | CanvasGroup,AlphaCanvasGroupTweenAnimation,RealmMapCanvas | [960.0, 540.01, 0.0, 0.0] | - | [0.0, 0.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [961.53, 546.53, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [962.54, 546.53, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [958.99, 545.65, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [960.01, 545.65, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [961.02, 545.65, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [962.03, 545.65, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [963.05, 545.65, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [958.49, 544.77, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [959.5, 544.77, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [960.51, 544.77, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [961.53, 544.77, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [962.54, 544.77, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [963.55, 544.77, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [957.98, 543.9, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [958.99, 543.9, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [960.01, 543.9, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [961.02, 543.9, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [962.03, 543.9, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [963.05, 543.9, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [964.06, 543.9, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [965.07, 543.9, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [957.47, 543.02, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [958.49, 543.02, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [959.5, 543.02, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [960.51, 543.02, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [962.54, 543.02, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [964.57, 543.02, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [965.58, 543.02, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [957.98, 542.14, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [958.99, 542.14, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [960.01, 542.14, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [963.05, 542.14, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [965.07, 542.14, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [958.49, 541.26, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [960.51, 541.26, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [961.53, 541.26, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [962.54, 541.26, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [963.55, 541.26, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [964.57, 541.26, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [958.99, 540.39, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [960.01, 540.39, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [961.02, 540.39, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [962.03, 540.39, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [963.05, 540.39, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [964.06, 540.39, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [965.07, 540.39, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [960.51, 539.51, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [961.53, 539.51, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [962.54, 539.51, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [963.55, 539.51, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [962.03, 538.63, 1.0, 1.0] | - | [1.0, 1.0] |
| 1 | `Detail_8` | CanvasGroup,AlphaCanvasGroupTweenAnimation,RealmMapCanvas | [960.0, 540.01, 0.0, 0.0] | - | [0.0, 0.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [968.11, 535.12, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [966.59, 534.25, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [967.61, 534.25, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [968.62, 534.25, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [969.63, 534.25, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [971.66, 534.25, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [966.09, 533.37, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [967.1, 533.37, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [968.11, 533.37, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [970.14, 533.37, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [971.15, 533.37, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [972.17, 533.37, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [966.59, 532.49, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [967.61, 532.49, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [968.62, 532.49, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [969.63, 532.49, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [970.65, 532.49, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [971.66, 532.49, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [966.09, 531.61, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [967.1, 531.61, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [968.11, 531.61, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [969.13, 531.61, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [971.15, 531.61, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [965.58, 530.74, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [967.61, 530.74, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [968.62, 530.74, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [969.63, 530.74, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [970.65, 530.74, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [964.06, 529.86, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [965.07, 529.86, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [968.11, 529.86, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [969.13, 529.86, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [970.14, 529.86, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [963.55, 528.98, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [964.57, 528.98, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [965.58, 528.98, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [966.59, 528.98, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [967.61, 528.98, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [968.62, 528.98, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [965.07, 528.1, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [966.09, 528.1, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [967.1, 528.1, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [968.11, 528.1, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [963.55, 527.23, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [964.57, 527.23, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [965.58, 527.23, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [966.59, 527.23, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [963.05, 526.35, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [964.06, 526.35, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [965.07, 526.35, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [966.09, 526.35, 1.0, 1.0] | - | [1.0, 1.0] |
| 1 | `Detail_9` | CanvasGroup,AlphaCanvasGroupTweenAnimation,RealmMapCanvas | [960.0, 540.01, 0.0, 0.0] | - | [0.0, 0.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [961.02, 538.63, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [958.49, 537.76, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [959.5, 537.76, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [960.51, 537.76, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [961.53, 537.76, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [962.54, 537.76, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [963.55, 537.76, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [957.98, 536.88, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [958.99, 536.88, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [960.01, 536.88, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [961.02, 536.88, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [962.03, 536.88, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [963.05, 536.88, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [964.06, 536.88, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [958.49, 536.0, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [960.51, 536.0, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [961.53, 536.0, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [962.54, 536.0, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [963.55, 536.0, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [964.57, 536.0, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [958.99, 535.12, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [960.01, 535.12, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [962.03, 535.12, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [964.06, 535.12, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [965.07, 535.12, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [958.49, 534.25, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [959.5, 534.25, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [960.51, 534.25, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [963.55, 534.25, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [964.57, 534.25, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [958.99, 533.37, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [960.01, 533.37, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [964.06, 533.37, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [965.07, 533.37, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [957.47, 532.49, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [958.49, 532.49, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [959.5, 532.49, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [960.51, 532.49, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [961.53, 532.49, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [962.54, 532.49, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [963.55, 532.49, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [964.57, 532.49, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [965.58, 532.49, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [958.99, 531.61, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [960.01, 531.61, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [961.02, 531.61, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [963.05, 531.61, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [964.06, 531.61, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [960.51, 530.74, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [961.53, 530.74, 1.0, 1.0] | - | [1.0, 1.0] |
| 2 | `CellText(Clone)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RealmCellView | [962.54, 530.74, 1.0, 1.0] | - | [1.0, 1.0] |

### space-realm_assets_all / -（根 `KeyboardMouseConfiscationDialog`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `KeyboardMouseConfiscationDialog` | Animation,KeyboardConfiscationPopupView,CanvasRenderer | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `BgBlur` | CanvasRenderer,GraphicsPalette,Image,Button | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `Content` | CanvasGroup | [0.0, 271.0, 1920.0, 538.0] | [0.0, 25.09, 100.0, 49.81] | [0.0, 538.0] |
| 2 | `Back` | CanvasRenderer,Image,Mask,CanvasGroup | [-10.0, 271.0, 1940.0, 538.0] | [-0.52, 25.09, 101.04, 49.81] | [20.0, 538.0] |
| 2 | `BottomPanel` | CanvasRenderer,GraphicsPalette,Image,HorizontalLayoutGroup | [-10.0, 271.0, 1940.0, 64.0] | [-0.52, 25.09, 101.04, 5.93] | [20.0, 64.0] |
| 2 | `Container` | LayoutElement,ContentSizeFitterWrap | [0.0, 271.0, 1920.0, 538.0] | [0.0, 25.09, 100.0, 49.81] | [0.0, 0.0] |

### space-realm_assets_all / -（根 `TouchTopRealmUI`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TouchTopRealmUI` | TopRealmUiView,TopRealmHudActiveView | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `InputHoldView` | CanvasRenderer,GlobalInputHoldView | [910.0, 490.0, 100.0, 100.0] | [47.4, 45.37, 5.21, 9.26] | [100.0, 100.0] |
| 2 | `UnlockProgressContainer` | CanvasRenderer,GraphicsPalette,Image | [925.0, 505.0, 70.0, 70.0] | [48.18, 46.76, 3.65, 6.48] | [-30.0, -30.0] |
| 1 | `MoneyPopupContainer` | - | [1672.0, 968.0, 0.0, 0.0] | [87.08, 89.63, 0.0, 0.0] | [0.0, 0.0] |
| 1 | `GlobalNotifications` | - | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `GlobalNotificationView` | Animation,GlobalNotificationView,ClickButtonView,Button | [960.0, 870.0, 0.0, 0.0] | [50.0, 80.56, 0.0, 0.0] | [0.0, 0.0] |
| 2 | `StartGvGNotificationView` | Animation,ClanShowdownNotificationView | [0.0, 870.0, 1920.0, 0.0] | [0.0, 80.56, 100.0, 0.0] | [0.0, 0.0] |
| 2 | `GlobalNotificationGvG` | Animation,AppointmentNotificationView | [960.0, 870.0, 0.0, 0.0] | [50.0, 80.56, 0.0, 0.0] | [0.0, 0.0] |
| 2 | `ConfiscationNotificationView` | Animation,ConfiscationNotificationView | [0.0, 870.0, 1920.0, 0.0] | [0.0, 80.56, 100.0, 0.0] | [0.0, 0.0] |
| 2 | `SignalingtNotification` | Animation,ClanShowdownNotificationView,PlotAlarmNotificationView,StateGroup | [0.0, 870.0, 1920.0, 0.0] | [0.0, 80.56, 100.0, 0.0] | [0.0, 0.0] |
| 2 | `EvictedNotification` | Animation,EvictedAlarmNotificationView | [0.0, 870.0, 1920.0, 0.0] | [0.0, 80.56, 100.0, 0.0] | [0.0, 0.0] |
| 2 | `CollectTaxesNotification` | CanvasRenderer,TaxPointGlobalNotificationView,TweenGroup,TweenGroup | [700.0, 736.0, 520.0, 80.0] | [36.46, 68.15, 27.08, 7.41] | [520.0, 80.0] |
| 2 | `CollectProtectionFeeNotification` | CanvasRenderer,TaxPointGlobalNotificationView,TweenGroup,TweenGroup | [700.0, 736.0, 520.0, 80.0] | [36.46, 68.15, 27.08, 7.41] | [520.0, 80.0] |
| 2 | `RealmSectorNotifications` | - | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `NotificationRouletteWinners` | Animation,WinnersNotificationView | [0.0, 870.0, 1920.0, 0.0] | [0.0, 80.56, 100.0, 0.0] | [0.0, 0.0] |
| 2 | `RouletteNotificationNumber` | Animation,WinnerNumberNotificationView | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |

## space-mainmenu_assets_all（`space-mainmenu_assets_all.bundle`，0.4 MB）

- Canvas：0；UI 根树：13；RectTransform 节点：1212

### space-mainmenu_assets_all / -（根 `TouchServerPanel`）

canvasSize=[1920.0, 94.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TouchServerPanel` | RealmEntryView,CanvasRenderer,GraphicsPalette,Image | [0.0, -587.0, 1196.0, 94.0] | [0.0, 0.0, 100.0, 100.0] | [-724.0, 94.0] |
| 1 | `Root` | StateGroup | [0.0, -587.0, 1196.0, 94.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `Bg` | CanvasRenderer,GraphicsPalette,Image,StateGraphicColor | [0.0, -587.0, 1196.0, 94.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `Decor` | CanvasRenderer,GraphicsPalette,Image,StateGameObject | [0.0, -587.0, 6.0, 94.0] | [0.0, 0.0, 0.5, 100.0] | [6.0, 0.0] |
| 2 | `Frame` | CanvasRenderer,GraphicsPalette,Image,StateGraphicColor | [-8.0, -595.0, 1212.0, 110.0] | [-0.67, -8.51, 101.34, 117.02] | [16.0, 16.0] |
| 2 | `Content` | CanvasGroup | [0.0, -587.0, 1196.0, 94.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |

### space-mainmenu_assets_all / -（根 `KeyboardMouseSearchServer`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `KeyboardMouseSearchServer` | CanvasRenderer,GraphicsPalette,Image,KeyboardSwitchRealmDialogView | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `CommonWindowHalfscreen` | - | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `BgText` | - | [38.0, 490.0, 1882.0, 534.0] | [1.98, 45.37, 98.02, 49.44] | [-38.0, -546.0] |
| 2 | `White` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [46.83, 543.7, 1748.93, 600.0] | [2.44, 50.34, 91.09, 55.56] | [1748.93, 600.0] |
| 2 | `Stroke` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [880.53, 185.0, 1748.93, 600.0] | [45.86, 17.13, 91.09, 55.56] | [1748.93, 600.0] |
| 1 | `HintLine` | CanvasRenderer,GraphicsPalette,Image,LayoutElement | [0.0, 0.0, 1920.0, 54.0] | [0.0, 0.0, 100.0, 5.0] | [0.0, 54.0] |
| 1 | `GameObject` | LayoutElement,ContentSizeFitterWrap | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `UI` | CanvasRenderer,Image,ContentSizeFitterWrap,LayoutElement | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `ErrorText` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [790.0, 54.0, 340.0, 38.0] | [41.15, 5.0, 17.71, 3.52] | [340.0, 38.0] |
| 2 | `Hint` | CanvasRenderer,Image,ContentSizeFitterWrap,LayoutElement | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `KeyboardMouseFriendsViewAllTooltip` | SwitchRealmFriendsTooltipView | [-292.0, 1080.0, 272.0, 0.0] | [-15.21, 100.0, 14.17, 0.0] | [272.0, 0.0] |
| 2 | `DescriptionContainer` | LayoutGroupElement | [-292.0, 992.12, 272.0, 87.88] | [-15.21, 91.86, 14.17, 8.14] | [272.0, 87.88] |

### space-mainmenu_assets_all / -（根 `KeyboardCharacterCustomizationDialog`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `KeyboardCharacterCustomizationDialog` | CanvasRenderer,KeyboardCharacterCustomizationDialogView,CharacterCustomizationDialogView | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `SceneClickZone` | CanvasRenderer,GraphicsPalette,ImageExtend,CameraDragInputView | [574.0, 0.0, 1346.0, 1080.0] | [29.9, 0.0, 70.1, 100.0] | [-574.0, 0.0] |
| 1 | `Vignette` | CanvasRenderer | [-1200.0, 0.0, 4320.0, 1080.0] | [-62.5, 0.0, 225.0, 100.0] | [2400.0, 0.0] |
| 2 | `Line1` | CanvasRenderer,Image | [2260.0, 0.0, 860.0, 1080.0] | [117.71, 0.0, 44.79, 100.0] | [-1300.0, 0.0] |
| 2 | `Line2` | CanvasRenderer,Image | [-1200.0, 0.0, 860.0, 1080.0] | [-62.5, 0.0, 44.79, 100.0] | [-1300.0, 0.0] |
| 2 | `Grad2` | CanvasRenderer,Image | [-360.0, 0.0, 360.0, 1080.0] | [-18.75, 0.0, 18.75, 100.0] | [360.0, 0.0] |
| 2 | `Image (1)` | CanvasRenderer,Image | [1560.0, 0.0, 360.0, 1080.0] | [81.25, 0.0, 18.75, 100.0] | [360.0, 0.0] |
| 1 | `LoadingIndicator` | CanvasRenderer,GraphicsPalette,Image,RotateTweenAnimation | [945.0, 525.0, 30.0, 30.0] | [49.22, 48.61, 1.56, 2.78] | [30.0, 30.0] |
| 1 | `KeyboardMouseBottomPanel` | CanvasRenderer | [0.0, -27.0, 1920.0, 54.0] | [0.0, -2.5, 100.0, 5.0] | [0.0, 54.0] |
| 2 | `Bg` | CanvasRenderer,GraphicsPalette,Image,LayoutElement | [0.0, -27.0, 1920.0, 54.0] | [0.0, -2.5, 100.0, 5.0] | [0.0, 0.0] |
| 1 | `Container` | GraphicsPalette,Image,ContentSizeFitterWrap,LayoutElement | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `Header` | SkinCenterContainerView | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `Breadcrumb` | SkinCenterBreadcrumbView | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `KeyboardMouseBottomPanel` | CanvasRenderer | [0.0, -27.0, 1920.0, 54.0] | [0.0, -2.5, 100.0, 5.0] | [0.0, 54.0] |
| 2 | `ScrollsContainer` | - | [38.0, 100.0, 488.0, 750.0] | [1.98, 9.26, 25.42, 69.44] | [488.0, -330.0] |
| 2 | `SideTabs` | - | [38.0, 126.0, 42.0, 724.0] | [1.98, 11.67, 2.19, 67.04] | [42.0, -356.0] |
| 2 | `ColorContent` | CanvasRenderer,GraphicsPalette,Image,SkinCenterContainerView | [634.0, 850.0, 204.0, 0.0] | [33.02, 78.7, 10.62, 0.0] | [204.0, 0.0] |
| 2 | `GenderButton` | SkinCenterGenderToggleSwitchView | [1754.0, 925.0, 128.0, 50.0] | [91.35, 85.65, 6.67, 4.63] | [128.0, 50.0] |
| 2 | `Confirm` | CanvasRenderer,GraphicsPalette,Image,Button | [1542.0, 100.0, 340.0, 42.0] | [80.31, 9.26, 17.71, 3.89] | [340.0, 42.0] |
| 1 | `Blocker` | CanvasRenderer,Image | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |

### space-mainmenu_assets_all / -（根 `PageIndicator_MainMenu`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `PageIndicator_MainMenu` | CanvasRenderer,GraphicsPalette,Image,PageIndicatorView | [0.0, 0.0, 0.0, 0.0] | - | [0.0, 0.0] |

### space-mainmenu_assets_all / -（根 `TouchMainMenu`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TouchMainMenu` | CanvasGroup,MainMenuDialogView | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `TouchQueueBottomPanel` | StateGameObject | [800.0, 981.0, 320.0, 54.0] | [41.67, 90.83, 16.67, 5.0] | [320.0, 54.0] |
| 2 | `Text` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,ContentSizeFitter | [878.29, 996.0, 163.43, 24.0] | [45.74, 92.22, 8.51, 2.22] | [163.43, 24.0] |
| 1 | `EditNickname` | CanvasRenderer,GraphicsPalette,Image,EditNicknameView | [132.7, 956.3, 509.43, 80.0] | [6.91, 88.55, 26.53, 7.41] | [509.43, 80.0] |
| 2 | `Bg` | CanvasRenderer,GraphicsPalette,Image | [132.7, 956.3, 80.0, 80.0] | [6.91, 88.55, 4.17, 7.41] | [80.0, 0.0] |
| 2 | `Avatar` | CanvasRenderer,GraphicsPalette,Image | [146.03, 967.54, 53.35, 57.52] | [7.61, 89.59, 2.78, 5.33] | [53.35, 57.52] |
| 2 | `Nickname` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI | [132.7, 956.3, 448.26, 80.0] | [6.91, 88.55, 23.35, 7.41] | [448.26, 80.0] |
| 2 | `TouchButtonButtonIcon` | CanvasRenderer,GraphicsPalette,Image,Button | [580.13, 956.3, 62.0, 80.0] | [30.22, 88.55, 3.23, 7.41] | [62.0, 0.0] |
| 1 | `Menu` | - | [136.0, 132.54, 740.0, 708.56] | [7.08, 12.27, 38.54, 65.61] | [740.0, 708.56] |
| 2 | `ButtonReputation` | CanvasRenderer,GraphicsPalette,Image,Animator | [136.0, 718.64, 740.0, 122.45] | [7.08, 66.54, 38.54, 11.34] | [740.0, 122.45] |
| 2 | `ButtonSkinCentre` | CanvasRenderer,GraphicsPalette,Image,Animator | [136.0, 596.19, 740.0, 122.45] | [7.08, 55.2, 38.54, 11.34] | [740.0, 122.45] |
| 2 | `ButtonSetting` | CanvasRenderer,GraphicsPalette,Image,Animator | [136.0, 473.73, 740.0, 122.46] | [7.08, 43.86, 38.54, 11.34] | [740.0, 122.46] |
| 2 | `ButtonAnnounce` | CanvasRenderer,GraphicsPalette,Image,Animator | [136.0, 351.27, 740.0, 122.46] | [7.08, 32.53, 38.54, 11.34] | [740.0, 122.46] |
| 1 | `ButtonGame` | GraphicsPalette,Image,Animator,Button | [1234.0, 48.0, 550.0, 128.0] | [64.27, 4.44, 28.65, 11.85] | [550.0, 128.0] |
| 2 | `Root` | - | [1234.0, 48.0, 550.0, 128.0] | [64.27, 4.44, 28.65, 11.85] | [0.0, 0.0] |
| 1 | `WidgetLayout` | VerticalLayoutGroup | [1304.0, 260.0, 480.0, 384.0] | [67.92, 24.07, 25.0, 35.56] | [480.0, 384.0] |
| 2 | `KeyboardMouseMainMenuBattlePassWidget` | CanvasRenderer,GraphicsPalette,Image,Button | [1257.0, 182.0, 480.0, 256.0] | [65.47, 16.85, 25.0, 23.7] | [480.0, 256.0] |
| 1 | `RealmLifetimeFootnote` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [1396.29, 190.4, 387.71, 45.2] | [72.72, 17.63, 20.19, 4.19] | [387.71, 45.2] |
| 1 | `CommunityBlock` | - | [129.0, 48.0, 550.0, 190.0] | [6.72, 4.44, 28.65, 17.59] | [550.0, 190.0] |
| 2 | `Image` | CanvasRenderer,GraphicsPalette,Image | [129.0, 48.0, 550.0, 190.0] | [6.72, 4.44, 28.65, 17.59] | [0.0, 0.0] |
| 2 | `Text (TMP)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [147.0, 137.94, 514.0, 88.06] | [7.66, 12.77, 26.77, 8.15] | [-36.0, 88.06] |
| 2 | `TouchButtonTelegram` | CanvasGroup,CanvasRenderer,GraphicsPalette,Image | [134.5, 48.0, 65.0, 65.0] | [7.01, 4.44, 3.39, 6.02] | [65.0, 65.0] |
| 2 | `TouchButtonDiscord` | CanvasGroup,CanvasRenderer,GraphicsPalette,Image | [233.0, 48.0, 65.0, 65.0] | [12.14, 4.44, 3.39, 6.02] | [65.0, 65.0] |
| 1 | `TouchCleanCashContainer` | MoneyView,StateGroup,StateRectTransform,LayoutGroupElement | [1497.35, 970.49, 182.65, 57.51] | [77.99, 89.86, 9.51, 5.32] | [182.65, 57.51] |
| 2 | `back` | CanvasRenderer,GraphicsPalette,Image,LayoutElementWrap | [1497.35, 970.49, 182.65, 57.51] | [77.99, 89.86, 9.51, 5.32] | [0.0, 0.0] |
| 2 | `CleanCashCount` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,RebuildLayoutOnTextChange | [1515.35, 980.49, 92.74, 37.51] | [78.92, 90.79, 4.83, 3.47] | [92.74, 37.51] |
| 2 | `LoadingIcon` | LoadingView,StateGameObject,LayoutElement | [1515.35, 980.5, 100.0, 37.5] | [78.92, 90.79, 5.21, 3.47] | [100.0, 37.5] |
| 2 | `Parent` | LayoutElementWrap | [1665.0, 999.25, 0.0, 0.0] | [86.72, 92.52, 0.0, 0.0] | [0.0, 0.0] |

### space-mainmenu_assets_all / -（根 `TouchCharacterCustomizationDialog`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TouchCharacterCustomizationDialog` | CanvasRenderer,TouchCharacterCustomizationDialogView,CharacterCustomizationDialogView | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `SceneClickZone` | CanvasRenderer,GraphicsPalette,ImageExtend,CameraClickInputView | [574.0, 0.0, 1346.0, 1080.0] | [29.9, 0.0, 70.1, 100.0] | [-574.0, 0.0] |
| 1 | `ButtonClose` | CanvasRenderer,GraphicsPalette,Image,ClickButtonView | [1680.0, 928.0, 130.0, 120.0] | [87.5, 85.93, 6.77, 11.11] | [130.0, 120.0] |
| 2 | `BgBlack` | CanvasRenderer,GraphicsPalette,Image | [1703.0, 951.0, 94.0, 94.0] | [88.7, 88.06, 4.9, 8.7] | [94.0, 94.0] |
| 2 | `BgWhite` | CanvasRenderer,GraphicsPalette,Image | [1703.0, 951.0, 94.0, 94.0] | [88.7, 88.06, 4.9, 8.7] | [94.0, 94.0] |
| 1 | `ButtonSettings` | CanvasRenderer,GraphicsPalette,Image,ClickButtonView | [1671.5, 928.0, 130.0, 120.0] | [87.06, 85.93, 6.77, 11.11] | [130.0, 120.0] |
| 2 | `BgBlack` | CanvasRenderer,GraphicsPalette,Image | [1712.5, 959.0, 74.0, 74.0] | [89.19, 88.8, 3.85, 6.85] | [74.0, 74.0] |
| 2 | `BgWhite` | CanvasRenderer,GraphicsPalette,Image | [1702.8, 949.9, 94.0, 94.0] | [88.69, 87.95, 4.9, 8.7] | [94.0, 94.0] |
| 1 | `GenderButton` | SkinCenterGenderToggleSwitchView | [1168.0, 44.0, 128.0, 50.0] | [60.83, 4.07, 6.67, 4.63] | [128.0, 50.0] |
| 2 | `Bg` | CanvasRenderer,GraphicsPalette,Image,Button | [1168.0, 44.0, 128.0, 50.0] | [60.83, 4.07, 6.67, 4.63] | [128.0, 50.0] |
| 2 | `Switch` | CanvasRenderer,Image,Mask,Animation | [1168.0, 44.0, 67.78, 50.0] | [60.83, 4.07, 3.53, 4.63] | [67.78, 50.0] |
| 1 | `Header` | SkinCenterContainerView | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `Title` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [136.0, 934.0, 360.0, 102.0] | [7.08, 86.48, 18.75, 9.44] | [360.0, 102.0] |
| 1 | `ScrollsContainer` | - | [136.0, 44.0, 778.0, 773.8] | [7.08, 4.07, 40.52, 71.65] | [778.0, -306.2] |
| 2 | `ScrollWithStickyHeadersView` | CanvasRenderer,GraphicsPalette,Image,ScrollRect | [136.0, 44.0, 778.0, 773.8] | [7.08, 4.07, 40.52, 71.65] | [778.0, 0.0] |
| 2 | `SliceScroll` | CanvasRenderer,GraphicsPalette,Image,ScrollRect | [264.0, 44.0, 650.0, 773.8] | [13.75, 4.07, 33.85, 71.65] | [650.0, 0.0] |
| 1 | `PrimaryColorContainer` | GridLayoutGroup,SkinCenterContainerView | [264.0, 50.0, 650.0, 772.0] | [13.75, 4.63, 33.85, 71.48] | [650.0, -308.0] |
| 1 | `SecondaryColorContainer` | GridLayoutGroup,SkinCenterContainerView | [264.0, 50.0, 650.0, 772.0] | [13.75, 4.63, 33.85, 71.48] | [650.0, -308.0] |
| 1 | `ThirdColorContainer` | GridLayoutGroup,SkinCenterContainerView | [264.0, 50.0, 650.0, 772.0] | [13.75, 4.63, 33.85, 71.48] | [650.0, -308.0] |
| 1 | `ColorScroll` | CanvasRenderer,GraphicsPalette,Image,ScrollRect | [264.0, 50.0, 650.0, 772.0] | [13.75, 4.63, 33.85, 71.48] | [-1270.0, -308.0] |
| 2 | `GridsViewport` | CanvasRenderer,RectMask2D | [264.0, 50.0, 639.0, 772.0] | [13.75, 4.63, 33.28, 71.48] | [-11.0, 0.0] |
| 2 | `Scrollbar Vertical` | CanvasRenderer,GraphicsPalette,Image,Scrollbar | [900.0, 50.0, 14.0, 772.0] | [46.88, 4.63, 0.73, 71.48] | [14.0, 0.0] |
| 1 | `ColorSwitchTab` | CanvasRenderer,GraphicsPalette,Image,StateGroup | [946.0, 730.0, 92.0, 92.0] | [49.27, 67.59, 4.79, 8.52] | [92.0, 92.0] |
| 2 | `Root` | StateTransformLocalScale | [946.0, 730.0, 92.0, 92.0] | [49.27, 67.59, 4.79, 8.52] | [0.0, 0.0] |
| 2 | `TouchNotificationNew` | NewContentIndicatorView,StateGroup | [994.1, 778.4, 60.0, 60.0] | [51.78, 72.07, 3.12, 5.56] | [60.0, 60.0] |
| 1 | `PrimaryColorTab` | CanvasRenderer,GraphicsPalette,Image,StateGroup | [136.0, 730.0, 92.0, 92.0] | [7.08, 67.59, 4.79, 8.52] | [92.0, 92.0] |
| 2 | `Root` | StateTransformLocalScale | [136.0, 730.0, 92.0, 92.0] | [7.08, 67.59, 4.79, 8.52] | [0.0, 0.0] |
| 2 | `TouchNotificationNew` | NewContentIndicatorView,StateGroup | [184.1, 778.4, 60.0, 60.0] | [9.59, 72.07, 3.12, 5.56] | [60.0, 60.0] |
| 1 | `SecondaryColorTab` | CanvasRenderer,GraphicsPalette,Image,StateGroup | [136.0, 626.0, 92.0, 92.0] | [7.08, 57.96, 4.79, 8.52] | [92.0, 92.0] |
| 2 | `Root` | StateTransformLocalScale | [136.0, 626.0, 92.0, 92.0] | [7.08, 57.96, 4.79, 8.52] | [0.0, 0.0] |
| 2 | `TouchNotificationNew` | NewContentIndicatorView,StateGroup | [184.1, 674.4, 60.0, 60.0] | [9.59, 62.44, 3.12, 5.56] | [60.0, 60.0] |
| 1 | `ThirdColorTab` | CanvasRenderer,GraphicsPalette,Image,StateGroup | [136.0, 522.0, 92.0, 92.0] | [7.08, 48.33, 4.79, 8.52] | [92.0, 92.0] |
| 2 | `Root` | StateTransformLocalScale | [136.0, 522.0, 92.0, 92.0] | [7.08, 48.33, 4.79, 8.52] | [0.0, 0.0] |
| 2 | `TouchNotificationNew` | NewContentIndicatorView,StateGroup | [184.1, 570.4, 60.0, 60.0] | [9.59, 52.81, 3.12, 5.56] | [60.0, 60.0] |
| 1 | `EyesColorTab` | CanvasRenderer,GraphicsPalette,Image,StateGroup | [136.0, 730.0, 92.0, 92.0] | [7.08, 67.59, 4.79, 8.52] | [92.0, 92.0] |
| 2 | `Root` | StateTransformLocalScale | [136.0, 730.0, 92.0, 92.0] | [7.08, 67.59, 4.79, 8.52] | [0.0, 0.0] |
| 2 | `TouchNotificationNew` | NewContentIndicatorView,StateGroup | [184.1, 778.4, 60.0, 60.0] | [9.59, 72.07, 3.12, 5.56] | [60.0, 60.0] |
| 1 | `SideTabs` | - | [136.0, 5.0, 92.0, 817.0] | [7.08, 0.46, 4.79, 75.65] | [92.0, -263.0] |
| 2 | `AppearanceTab` | SkinCenterContainerView,VerticalLayoutGroup | [136.0, 5.0, 92.0, 817.0] | [7.08, 0.46, 4.79, 75.65] | [0.0, 0.0] |
| 2 | `FAppearanceTab` | SkinCenterContainerView,VerticalLayoutGroup | [136.0, 5.0, 92.0, 817.0] | [7.08, 0.46, 4.79, 75.65] | [0.0, 0.0] |
| 1 | `Breadcrumb` | SkinCenterBreadcrumbView | [136.0, 952.0, 1220.32, 64.0] | [7.08, 88.15, 63.56, 5.93] | [1220.32, 64.0] |
| 2 | `BackButton` | CanvasRenderer,GraphicsPalette,Image,LayoutGroupElement | [136.0, 955.75, 200.91, 56.51] | [7.08, 88.49, 10.46, 5.23] | [200.91, 56.51] |
| 2 | `TitleCategory` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [136.0, 830.0, 360.0, 102.0] | [7.08, 76.85, 18.75, 9.44] | [360.0, 102.0] |
| 1 | `LoadingIndicator` | CanvasRenderer,GraphicsPalette,Image,RotateTweenAnimation | [935.0, 515.0, 50.0, 50.0] | [48.7, 47.69, 2.6, 4.63] | [50.0, 50.0] |
| 1 | `Confirm` | CanvasRenderer,GraphicsPalette,Image,Button | [1085.0, 4.0, 468.0, 80.0] | [56.51, 0.37, 24.38, 7.41] | [468.0, 80.0] |
| 2 | `Root` | - | [1085.0, 4.0, 468.0, 80.0] | [56.51, 0.37, 24.38, 7.41] | [0.0, 0.0] |
| 1 | `Blocker` | CanvasRenderer,Image | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |

### space-mainmenu_assets_all / -（根 `TouchFutureUpdatesDialog`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TouchFutureUpdatesDialog` | CanvasRenderer,GraphicsPalette,Image,FutureUpdatesDialogView | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `BgText` | - | [38.0, 490.0, 1882.0, 534.0] | [1.98, 45.37, 98.02, 49.44] | [-38.0, -546.0] |
| 2 | `White` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI | [50.0, 540.0, 1748.0, 600.0] | [2.6, 50.0, 91.04, 55.56] | [1748.0, 600.0] |
| 2 | `Stroke` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI | [770.0, 207.0, 1748.0, 600.0] | [40.1, 19.17, 91.04, 55.56] | [1748.0, 600.0] |
| 1 | `Root` | CanvasRenderer,GraphicsPalette,Image,LayoutElement | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `MainTitle` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [130.0, 955.0, 1700.0, 70.0] | [6.77, 88.43, 88.54, 6.48] | [1700.0, 70.0] |
| 2 | `DescriptionTxt` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [130.0, 724.0, 1640.0, 189.0] | [6.77, 67.04, 85.42, 17.5] | [1640.0, 189.0] |
| 2 | `Button_Right` | CanvasRenderer,GraphicsPalette,Image,Button | [1797.5, 382.5, 65.0, 65.0] | [93.62, 35.42, 3.39, 6.02] | [65.0, 65.0] |
| 2 | `Button_Left` | CanvasRenderer,GraphicsPalette,Image,Button | [57.5, 382.5, 65.0, 65.0] | [2.99, 35.42, 3.39, 6.02] | [65.0, 65.0] |
| 2 | `Scroll` | HorizontalWheelScrollRect,RectMask2D | [130.0, 106.0, 1640.0, 618.0] | [6.77, 9.81, 85.42, 57.22] | [-280.0, 618.0] |
| 1 | `ButtonClose` | CanvasRenderer,GraphicsPalette,Image,ClickButtonView | [1672.51, 936.05, 130.0, 120.0] | [87.11, 86.67, 6.77, 11.11] | [130.0, 120.0] |
| 2 | `BgBlack` | CanvasRenderer,GraphicsPalette,Image | [1695.51, 959.05, 94.0, 94.0] | [88.31, 88.8, 4.9, 8.7] | [94.0, 94.0] |
| 2 | `BgWhite` | CanvasRenderer,GraphicsPalette,Image | [1708.51, 949.05, 94.0, 94.0] | [88.98, 87.88, 4.9, 8.7] | [94.0, 94.0] |

### space-mainmenu_assets_all / -（根 `KeyboardMouseMainMenu`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `KeyboardMouseMainMenu` | CanvasGroup,MainMenuDialogView | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `Vignette (1)` | CanvasRenderer | [-1200.0, 0.0, 4320.0, 1080.0] | [-62.5, 0.0, 225.0, 100.0] | [2400.0, 0.0] |
| 2 | `Line1` | CanvasRenderer,Image | [2260.0, 0.0, 860.0, 1080.0] | [117.71, 0.0, 44.79, 100.0] | [-1300.0, 0.0] |
| 2 | `Line2` | CanvasRenderer,Image | [-1200.0, 0.0, 860.0, 1080.0] | [-62.5, 0.0, 44.79, 100.0] | [-1300.0, 0.0] |
| 2 | `Grad2` | CanvasRenderer,Image | [-360.0, 0.0, 360.0, 1080.0] | [-18.75, 0.0, 18.75, 100.0] | [360.0, 0.0] |
| 2 | `Image (1)` | CanvasRenderer,Image | [1560.0, 0.0, 360.0, 1080.0] | [81.25, 0.0, 18.75, 100.0] | [360.0, 0.0] |
| 1 | `GameObject` | CanvasRenderer,Image,ContentSizeFitterWrap,LayoutElement | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `EditNickname` | CanvasRenderer,GraphicsPalette,Image,EditNicknameView | [33.9, 992.2, 255.65, 46.0] | [1.77, 91.87, 13.32, 4.26] | [255.65, 46.0] |
| 2 | `Menu` | - | [58.0, 460.0, 510.0, 430.0] | [3.02, 42.59, 26.56, 39.81] | [510.0, 430.0] |
| 2 | `WidgetLayout` | VerticalLayoutGroup | [1408.0, 304.0, 480.0, 566.0] | [73.33, 28.15, 25.0, 52.41] | [480.0, 566.0] |
| 2 | `RealmLifetimeFootnote` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [1504.0, 188.84, 378.0, 33.51] | [78.33, 17.49, 19.69, 3.1] | [378.0, 33.51] |
| 2 | `ButtonGame` | Animator,GraphicsPalette,Image,Button | [1504.0, 92.0, 382.0, 90.0] | [78.33, 8.52, 19.9, 8.33] | [382.0, 90.0] |
| 2 | `CommunityBlock` | HorizontalLayoutGroupWrap | [-125.0, 13.0, 318.0, 42.0] | [-6.51, 1.2, 16.56, 3.89] | [318.0, 42.0] |
| 2 | `QueueBottomPanel` | StateGameObject | [1562.0, 0.0, 320.0, 54.0] | [81.35, 0.0, 16.67, 5.0] | [320.0, 54.0] |

### space-mainmenu_assets_all / -（根 `TouchFutureUpdatesPanel`）

canvasSize=[288.0, 608.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TouchFutureUpdatesPanel` | FutureUpdatesPanelView | [-144.0, -339.0, 288.0, 608.0] | [0.0, 0.0, 100.0, 100.0] | [288.0, 608.0] |
| 1 | `Root` | - | [-144.0, -339.0, 288.0, 608.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `Image` | CanvasRenderer,GraphicsPalette,Image | [-144.0, -339.0, 288.0, 608.0] | [0.0, 0.0, 100.0, 100.0] | [288.0, 608.0] |
| 2 | `FadeGradient` | CanvasRenderer,Image | [0.0, -483.0, 288.0, 288.0] | [50.0, -23.68, 100.0, 47.37] | [288.0, 288.0] |
| 2 | `Title` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [-134.0, -311.0, 268.0, 90.0] | [3.47, 4.61, 93.06, 14.8] | [268.0, 90.0] |

### space-mainmenu_assets_all / -（根 `KeyboardMouseFutureUpdatesDialog`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `KeyboardMouseFutureUpdatesDialog` | CanvasRenderer,GraphicsPalette,Image,FutureUpdatesDialogView | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `Vignette` | - | [-1200.0, 0.0, 4320.0, 1080.0] | [-62.5, 0.0, 225.0, 100.0] | [2400.0, 0.0] |
| 2 | `Line1` | CanvasRenderer,Image | [2260.0, 0.0, 860.0, 1080.0] | [117.71, 0.0, 44.79, 100.0] | [-1300.0, 0.0] |
| 2 | `Line2` | CanvasRenderer,Image | [-1200.0, 0.0, 860.0, 1080.0] | [-62.5, 0.0, 44.79, 100.0] | [-1300.0, 0.0] |
| 2 | `Grad2` | CanvasRenderer,Image | [-360.0, 0.0, 360.0, 1080.0] | [-18.75, 0.0, 18.75, 100.0] | [360.0, 0.0] |
| 2 | `Image (1)` | CanvasRenderer,Image | [1560.0, 0.0, 360.0, 1080.0] | [81.25, 0.0, 18.75, 100.0] | [360.0, 0.0] |
| 1 | `BgText` | - | [38.0, 490.0, 1882.0, 534.0] | [1.98, 45.37, 98.02, 49.44] | [-38.0, -546.0] |
| 2 | `White` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI | [49.7, 540.8, 1748.93, 600.0] | [2.59, 50.07, 91.09, 55.56] | [1748.93, 600.0] |
| 2 | `Stroke` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI | [1094.53, 195.0, 1748.93, 600.0] | [57.01, 18.06, 91.09, 55.56] | [1748.93, 600.0] |
| 1 | `Fon_Hint` | CanvasRenderer,GraphicsPalette,Image | [0.0, -27.0, 1920.0, 54.0] | [0.0, -2.5, 100.0, 5.0] | [0.0, 54.0] |
| 1 | `GameObject` | ContentSizeFitterWrap,LayoutElement,CanvasRenderer,Image | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `TitleTxt` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,StateGraphicColor | [38.0, 956.0, 1840.0, 74.0] | [1.98, 88.52, 95.83, 6.85] | [1840.0, 74.0] |
| 2 | `DescriptionTxt` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [38.0, 802.0, 1200.0, 120.0] | [1.98, 74.26, 62.5, 11.11] | [1200.0, 120.0] |
| 2 | `Button_Left` | CanvasRenderer,GraphicsPalette,Image,Button | [34.0, 459.0, 50.0, 50.0] | [1.77, 42.5, 2.6, 4.63] | [50.0, 50.0] |
| 2 | `Button_Right` | CanvasRenderer,GraphicsPalette,Image,Button | [1836.0, 459.0, 50.0, 50.0] | [95.62, 42.5, 2.6, 4.63] | [50.0, 50.0] |
| 2 | `Scroll` | HorizontalWheelScrollRect,RectMask2D | [90.0, 175.0, 1740.0, 618.0] | [4.69, 16.2, 90.62, 57.22] | [-180.0, 618.0] |
| 2 | `CloseButton` | HoldPointerButtonView,ClickButtonView,PointerButtonView,CompositeButtonView | [-9.49, -5.2, 94.97, 32.41] | [-0.49, -0.48, 4.95, 3.0] | [94.97, 32.41] |

### space-mainmenu_assets_all / -（根 `KeyboardMouseFutureUpdatesPanel`）

canvasSize=[288.0, 608.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `KeyboardMouseFutureUpdatesPanel` | FutureUpdatesPanelView | [-144.0, -339.0, 288.0, 608.0] | [0.0, 0.0, 100.0, 100.0] | [288.0, 608.0] |
| 1 | `Root` | - | [-144.0, -339.0, 288.0, 608.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `Image` | CanvasRenderer,GraphicsPalette,Image | [-144.0, -339.0, 288.0, 608.0] | [0.0, 0.0, 100.0, 100.0] | [288.0, 608.0] |
| 2 | `FadeGradient` | CanvasRenderer,Image | [0.0, -483.0, 288.0, 288.0] | [50.0, -23.68, 100.0, 47.37] | [288.0, 288.0] |
| 2 | `Title` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [-134.0, -311.0, 268.0, 90.0] | [3.47, 4.61, 93.06, 14.8] | [268.0, 90.0] |

### space-mainmenu_assets_all / -（根 `TouchSearchServer`）

canvasSize=[1920.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TouchSearchServer` | CanvasRenderer,GraphicsPalette,Image,TouchSwitchRealmDialogView | [0.0, 0.0, 1920.0, 1080.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `ButtonClose` | CanvasRenderer,GraphicsPalette,Image,ClickButtonView | [1746.0, 909.0, 130.0, 120.0] | [90.94, 84.17, 6.77, 11.11] | [130.0, 120.0] |
| 2 | `Bg` | CanvasRenderer,GraphicsPalette,Image | [1769.0, 932.0, 94.0, 94.0] | [92.14, 86.3, 4.9, 8.7] | [94.0, 94.0] |
| 1 | `BgText` | - | [134.0, 500.0, 1882.0, 534.0] | [6.98, 46.3, 98.02, 49.44] | [-38.0, -546.0] |
| 2 | `White` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [145.7, 528.0, 1748.93, 600.0] | [7.59, 48.89, 91.09, 55.56] | [1748.93, 600.0] |
| 2 | `Stroke` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [1200.53, 159.0, 1748.93, 600.0] | [62.53, 14.72, 91.09, 55.56] | [1748.93, 600.0] |
| 1 | `CommonWindowHalfscreen` | - | [-4.0, -4.0, 1928.0, 1088.0] | [-0.21, -0.37, 100.42, 100.74] | [8.0, 8.0] |
| 1 | `Title` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [80.0, 950.0, 650.0, 70.0] | [4.17, 87.96, 33.85, 6.48] | [650.0, 70.0] |
| 1 | `ErrorText` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [790.0, 42.0, 340.0, 38.0] | [41.15, 3.89, 17.71, 3.52] | [340.0, 38.0] |
| 1 | `TouchButtonPrimary` | CanvasRenderer,GraphicsPalette,Image,Button | [710.0, 95.0, 500.0, 70.0] | [36.98, 8.8, 26.04, 6.48] | [500.0, 70.0] |
| 2 | `Root` | - | [710.0, 95.0, 500.0, 70.0] | [36.98, 8.8, 26.04, 6.48] | [0.0, 0.0] |
| 1 | `Content` | - | [80.0, 194.0, 1796.0, 730.0] | [4.17, 17.96, 93.54, 67.59] | [-124.0, -350.0] |
| 2 | `ButtonRefresh` | CanvasRenderer,GraphicsPalette,Image,Button | [80.6, 844.0, 80.0, 80.0] | [4.2, 78.15, 4.17, 7.41] | [80.0, 80.0] |
| 2 | `TouchSearchInput` | CanvasRenderer,InputFieldWithErrorView,LayoutElement | [215.0, 818.0, 658.0, 106.0] | [11.2, 75.74, 34.27, 9.81] | [658.0, 106.0] |
| 2 | `RegionInfo` | CanvasRenderer | [924.0, 844.0, 400.0, 80.0] | [48.12, 78.15, 20.83, 7.41] | [400.0, 80.0] |
| 2 | `HeaderPanel` | CanvasRenderer | [80.0, 780.0, 1782.0, 40.0] | [4.17, 72.22, 92.81, 3.7] | [-14.0, 40.0] |
| 2 | `ServerList` | CanvasRenderer,GraphicsPalette,Image,ScrollRect | [80.0, 194.0, 1796.0, 586.0] | [4.17, 17.96, 93.54, 54.26] | [0.0, -144.0] |
| 2 | `NoResults` | CanvasRenderer,GraphicsPalette,Image,StateGameObject | [80.0, 667.0, 1782.0, 100.0] | [4.17, 61.76, 92.81, 9.26] | [-14.0, 100.0] |
| 2 | `NoServersAvailable` | CanvasRenderer,GraphicsPalette,Image,StateGameObject | [80.0, 667.0, 1782.0, 100.0] | [4.17, 61.76, 92.81, 9.26] | [-14.0, 100.0] |
| 2 | `CreatingRealm` | CanvasRenderer,GraphicsPalette,Image,StateGameObject | [80.0, 667.0, 1782.0, 100.0] | [4.17, 61.76, 92.81, 9.26] | [-14.0, 100.0] |
| 2 | `ButtonSchedule` | CanvasRenderer,GraphicsPalette,Image,Button | [1376.0, 844.0, 80.0, 80.0] | [71.67, 78.15, 4.17, 7.41] | [80.0, 80.0] |
| 2 | `FriendsToggle` | StateGroup | [1476.0, 848.0, 387.0, 76.0] | [76.88, 78.52, 20.16, 7.04] | [387.0, 76.0] |
| 1 | `KeyboardMouseFriendsViewAllTooltip` | SwitchRealmFriendsTooltipView | [-292.0, 1080.0, 272.0, 0.0] | [-15.21, 100.0, 14.17, 0.0] | [272.0, 0.0] |
| 2 | `DescriptionContainer` | LayoutGroupElement | [-292.0, 992.12, 272.0, 87.88] | [-15.21, 91.86, 14.17, 8.14] | [272.0, 87.88] |

### space-mainmenu_assets_all / -（根 `KeyboardMouseServerPanel`）

canvasSize=[1920.0, 72.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `KeyboardMouseServerPanel` | RealmEntryView,CanvasRenderer,GraphicsPalette,Image | [0.0, -576.0, 1920.0, 72.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 72.0] |
| 1 | `Root` | StateGroup | [0.0, -576.0, 1920.0, 72.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `Frame` | CanvasRenderer,Image | [-6.0, -582.0, 1932.0, 84.0] | [-0.31, -8.33, 100.63, 116.67] | [12.0, 12.0] |
| 2 | `Bg` | CanvasRenderer,GraphicsPalette,Image,StateGraphicColor | [0.0, -576.0, 1920.0, 72.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `Decor` | CanvasRenderer,GraphicsPalette,Image,StateGameObject | [0.0, -576.0, 6.0, 72.0] | [0.0, 0.0, 0.31, 100.0] | [6.0, 0.0] |
| 2 | `Content` | CanvasGroup | [0.0, -576.0, 1920.0, 72.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 1 | `Select` | CanvasRenderer,GraphicsPalette,Image,StateGraphicColor | [-6.0, -582.0, 1932.0, 84.0] | [-0.31, -8.33, 100.63, 116.67] | [12.0, 12.0] |

## space-global_scenes_all（`space-global_scenes_all.bundle`，25.8 MB）

- Canvas：2；UI 根树：2；RectTransform 节点：12
- CanvasScaler：`{"CustomizeBackgroundCanvas": {"uiScaleMode": 1, "referenceResolution": {"x": 1920.0, "y": 1080.0}, "screenMatchMode": 0, "matchWidthOrHeight": 0.30000001192092896, "referencePixelsPerUnit": 100.0, "scaleFactor": 1.0}}`
  - Canvas `CustomizeBackgroundCanvas` renderMode=1 sortingOrder=0
  - Canvas `m_head_beard_lods` renderMode=1 sortingOrder=0

### space-global_scenes_all / CustomizeBackgroundCanvas（根 `CustomizeBackgroundCanvas`）

canvasSize=[1920.0, 1080.0] renderMode=1

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `CustomizeBackgroundCanvas` | Canvas,CanvasScaler,GraphicRaycaster,CanvasScalerView | [0.0, 0.0, 0.0, 0.0] | - | [0.0, 0.0] |
| 1 | `Container` | RectMask2D | [0.0, 0.0, 0.0, 0.0] | - | [0.0, 0.0] |
| 2 | `Background` | CanvasRenderer,Image | [0.0, 0.0, 0.0, 0.0] | - | [0.0, 0.0] |
| 2 | `BackgroundStrip` | CanvasRenderer,GraphicsPalette,Image | [-60.01, -0.0, 1350.0, 1416.0] | - | [1350.0, 1416.0] |
| 2 | `Stroke` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [40.0, -540.0, 1748.93, 600.0] | - | [1748.93, 600.0] |
| 2 | `Stroke` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [742.37, -915.0, 1748.93, 600.0] | - | [1748.93, 600.0] |

### space-global_scenes_all / m_head_beard_lods（根 `m_head_beard_lods`）

canvasSize=[1920.0, 1080.0] renderMode=1

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `m_head_beard_lods` | - | [0.0, 0.0, 0.0, 0.0] | - | [0.0, 0.0] |
| 1 | `WeaponSubJoint` | - | [0.0, 0.0, 0.0, 0.0] | - | [0.0, 0.0] |
| 2 | `f_mask01_Lod3` | MeshFilter,MeshRenderer | [0.0, 0.0, 0.0, 0.0] | - | [0.0, 0.0] |
| 2 | `key_light (1)` | Light,UniversalAdditionalLightData | [-60.01, -0.0, 1350.0, 1416.0] | - | [1350.0, 1416.0] |
| 2 | `?` | - | [40.0, -540.0, 1748.93, 600.0] | - | [1748.93, 600.0] |
| 2 | `M_spine_1_jnt` | - | [742.37, -915.0, 1748.93, 600.0] | - | [1748.93, 600.0] |

## inbuild_assets_all（`inbuild_assets_all.bundle`，8.1 MB）

- Canvas：0；UI 根树：6；RectTransform 节点：57

### inbuild_assets_all / -（根 `TouchButtonSecondary`）

canvasSize=[340.0, 80.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TouchButtonSecondary` | CanvasRenderer,GraphicsPalette,Image,Button | [-173.9, -34.8, 340.0, 80.0] | [0.0, 0.0, 100.0, 100.0] | [340.0, 80.0] |
| 1 | `Root` | - | [-173.9, -34.8, 340.0, 80.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `Bg` | CanvasRenderer,GraphicsPalette,Image | [-173.9, -34.8, 340.0, 80.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `Text (TMP)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [-163.9, -24.8, 320.0, 60.0] | [2.94, 12.5, 94.12, 75.0] | [-20.0, -20.0] |
| 2 | `LoadingIcon` | LoadingView,StateGameObject,StateGameObject | [-27.9, -18.8, 48.0, 48.0] | [42.94, 20.0, 14.12, 60.0] | [48.0, 48.0] |
| 2 | `ADD_EffectButtonTutorial` | HighlightAnimationView,Animation,LayoutElementWrap | [-173.9, -34.8, 340.0, 80.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |

### inbuild_assets_all / -（根 `TouchButtonWithTimer`）

canvasSize=[608.0, 80.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TouchButtonWithTimer` | CanvasRenderer,GraphicsPalette,Image,Button | [-304.0, -40.0, 608.0, 80.0] | [0.0, 0.0, 100.0, 100.0] | [608.0, 80.0] |
| 1 | `Root` | - | [-304.0, -40.0, 608.0, 80.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `Bg` | CanvasRenderer,GraphicsPalette,Image | [-304.0, -40.0, 608.0, 80.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `TextWithTimer` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [-109.55, -40.0, 119.11, 80.0] | [31.98, 0.0, 19.59, 100.0] | [-488.89, 0.0] |
| 2 | `Text (TMP)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [-294.0, -30.0, 588.0, 60.0] | [1.64, 12.5, 96.71, 75.0] | [-20.0, -20.0] |
| 2 | `LoadingIcon` | LoadingView,StateGameObject,StateGameObject | [-24.0, -24.0, 48.0, 48.0] | [46.05, 20.0, 7.89, 60.0] | [48.0, 48.0] |
| 2 | `ADD_EffectButtonTutorial` | HighlightAnimationView,Animation,LayoutElementWrap | [-304.0, -40.0, 608.0, 80.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |

### inbuild_assets_all / -（根 `TouchTextField`）

canvasSize=[800.0, 91.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TouchTextField` | CanvasRenderer,InputFieldWithErrorView,LayoutElement | [-400.0, 45.5, 800.0, 91.0] | [0.0, 0.0, 100.0, 100.0] | [800.0, 91.0] |
| 1 | `InputField` | CanvasRenderer,GraphicsPalette,Image,InputFieldView | [-400.0, 71.5, 800.0, 65.0] | [0.0, 28.57, 100.0, 71.43] | [0.0, -26.0] |
| 2 | `Bg` | CanvasRenderer,GraphicsPalette,Image | [-396.5, 71.5, 796.5, 65.0] | [0.44, 28.57, 99.56, 71.43] | [-3.5, 0.0] |
| 2 | `Text Area` | RectMask2D | [-376.0, 71.5, 752.0, 65.0] | [3.0, 28.57, 94.0, 71.43] | [-48.0, 0.0] |
| 2 | `Error` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,StateGameObject | [-400.0, 39.09, 800.0, 32.0] | [0.0, -7.05, 100.0, 35.16] | [0.0, 32.0] |
| 2 | `Decor` | CanvasRenderer,GraphicsPalette,Image,StateGraphicColor | [-404.0, 71.5, 8.0, 65.0] | [-0.5, 28.57, 1.0, 71.43] | [8.0, 0.0] |

### inbuild_assets_all / -（根 `TouchButtonPrimary`）

canvasSize=[340.0, 80.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TouchButtonPrimary` | CanvasRenderer,GraphicsPalette,Image,Button | [0.0, -40.0, 340.0, 80.0] | [0.0, 0.0, 100.0, 100.0] | [340.0, 80.0] |
| 1 | `Root` | - | [0.0, -40.0, 340.0, 80.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `Bg` | CanvasRenderer,GraphicsPalette,Image | [0.0, -40.0, 340.0, 80.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `FakeBg` | CanvasRenderer,GraphicsPalette,Image | [0.0, -40.0, 340.0, 80.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `Progress` | CanvasRenderer,GraphicsPalette,SlicedFilledImage | [0.0, -40.0, 340.0, 80.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `Text (TMP)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [10.0, -30.0, 320.0, 60.0] | [2.94, 12.5, 94.12, 75.0] | [-20.0, -20.0] |
| 2 | `LoadingIcon` | LoadingView,StateGameObject,StateGameObject | [146.0, -24.0, 48.0, 48.0] | [42.94, 20.0, 14.12, 60.0] | [48.0, 48.0] |
| 2 | `EffectButtonPointer` | HighlightAnimationView,Animation,LayoutElementWrap | [0.0, -40.0, 340.0, 80.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `ADD_EffectButtonTutorial` | HighlightAnimationView,Animation,LayoutElementWrap | [0.0, -40.0, 340.0, 80.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |

### inbuild_assets_all / -（根 `LoadingIcon`）

canvasSize=[26.0, 26.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `LoadingIcon` | LoadingView,StateGameObject | [0.0, 0.0, 26.0, 26.0] | [0.0, 0.0, 100.0, 100.0] | [26.0, 26.0] |
| 1 | `Icon` | CanvasRenderer,GraphicsPalette,Image,RotateTweenAnimation | [0.0, 0.0, 26.0, 26.0] | [0.0, 0.0, 100.0, 100.0] | [26.0, 26.0] |

### inbuild_assets_all / -（根 `TouchDescription`）

canvasSize=[800.0, 1080.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `TouchDescription` | ModalDescriptionView,CanvasRenderer,GraphicsPalette,TextMeshProUGUI | [-400.0, 0.0, 800.0, 0.0] | - | [800.0, 0.0] |

## location-prison-data_assets_all（`location-prison-data_assets_all.bundle`，1.5 MB）

- Canvas：2；UI 根树：2；RectTransform 节点：35
- CanvasScaler：`{"IntroCanvas": {"uiScaleMode": 1, "referenceResolution": {"x": 1980.0, "y": 1080.0}, "screenMatchMode": 0, "matchWidthOrHeight": 1.0, "referencePixelsPerUnit": 100.0, "scaleFactor": 1.0}}`
  - Canvas `CinematicBars` renderMode=0 sortingOrder=0
  - Canvas `IntroCanvas` renderMode=0 sortingOrder=1001

### location-prison-data_assets_all / IntroCanvas（根 `IntroCanvas`）

canvasSize=[1920.0, 1080.0] renderMode=0

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `IntroCanvas` | Canvas,CanvasScaler,GraphicRaycaster | [0.0, 0.0, 0.0, 0.0] | - | [0.0, 0.0] |
| 1 | `KeyboardMousePersonnelFile` | StartGamePersonalInformation,Animator | [0.0, 0.0, 0.0, 0.0] | - | [0.0, 0.0] |
| 2 | `BlackScreen` | CanvasRenderer,GraphicsPalette,Image | [0.0, 0.0, 0.0, 0.0] | - | [0.0, 0.0] |
| 2 | `LayoutDescriptionPanel` | LayoutGroupElement | [-249.0, -184.68, 498.0, 369.36] | - | [498.0, 369.36] |
| 1 | `KeyboardMouseLocationsName` | - | [0.0, 0.0, 0.0, 0.0] | - | [0.0, 0.0] |
| 2 | `TextPanelPrison` | HorizontalLayoutGroup,ContentSizeFitter,CanvasRenderer,GraphicsPalette | [0.0, 150.0, 0.0, 40.0] | - | [0.0, 40.0] |
| 2 | `TextPanelPrison-description-1` | HorizontalLayoutGroup,ContentSizeFitter,CanvasRenderer,GraphicsPalette | [-20.0, 150.0, 40.0, 40.0] | - | [40.0, 40.0] |
| 2 | `TextPanelPrison-description-2` | HorizontalLayoutGroup,ContentSizeFitter,CanvasRenderer,GraphicsPalette | [-20.0, 150.0, 40.0, 40.0] | - | [40.0, 40.0] |
| 2 | `TextPanelHub` | HorizontalLayoutGroup,ContentSizeFitter,CanvasRenderer,GraphicsPalette | [0.0, 150.0, 0.0, 40.0] | - | [0.0, 40.0] |

### location-prison-data_assets_all / CinematicBars（根 `CinematicBars`）

canvasSize=[1920.0, 1080.0] renderMode=0

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `CinematicBars` | Canvas,CinematicBarsView | [0.0, 0.0, 0.0, 0.0] | - | [0.0, 0.0] |
| 1 | `Top` | CanvasRenderer,Image | [0.0, 0.0, 0.0, 0.0] | - | [0.0, 0.0] |
| 1 | `Bottom` | CanvasRenderer,Image | [0.0, 0.0, 0.0, 0.0] | - | [0.0, 0.0] |

## location-hub-data_assets_all（`location-hub-data_assets_all.bundle`，21.6 MB）

- Canvas：2；UI 根树：2；RectTransform 节点：13
- CanvasScaler：`{"IntroCanvas": {"uiScaleMode": 1, "referenceResolution": {"x": 1980.0, "y": 1080.0}, "screenMatchMode": 0, "matchWidthOrHeight": 1.0, "referencePixelsPerUnit": 100.0, "scaleFactor": 1.0}}`
  - Canvas `CinematicBars` renderMode=0 sortingOrder=0
  - Canvas `IntroCanvas` renderMode=0 sortingOrder=1001

### location-hub-data_assets_all / IntroCanvas（根 `IntroCanvas`）

canvasSize=[1920.0, 1080.0] renderMode=0

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `IntroCanvas` | Canvas,CanvasScaler,GraphicRaycaster | [0.0, 0.0, 0.0, 0.0] | - | [0.0, 0.0] |
| 1 | `KeyboardMouseLocationsName` | - | [0.0, 0.0, 0.0, 0.0] | - | [0.0, 0.0] |
| 2 | `TextPanelPrison` | HorizontalLayoutGroup,ContentSizeFitter,CanvasRenderer,GraphicsPalette | [-20.0, 150.0, 40.0, 40.0] | - | [40.0, 40.0] |
| 2 | `TextPanelPrison-description-1` | HorizontalLayoutGroup,ContentSizeFitter,CanvasRenderer,GraphicsPalette | [-20.0, 150.0, 40.0, 40.0] | - | [40.0, 40.0] |
| 2 | `TextPanelPrison-description-2` | HorizontalLayoutGroup,ContentSizeFitter,CanvasRenderer,GraphicsPalette | [0.0, 150.0, 0.0, 40.0] | - | [0.0, 40.0] |
| 2 | `TextPanelHub` | HorizontalLayoutGroup,ContentSizeFitter,CanvasRenderer,GraphicsPalette | [0.0, 150.0, 0.0, 40.0] | - | [0.0, 40.0] |

### location-hub-data_assets_all / CinematicBars（根 `CinematicBars`）

canvasSize=[1920.0, 1080.0] renderMode=0

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `CinematicBars` | Canvas,CinematicBarsView | [0.0, 0.0, 0.0, 0.0] | - | [0.0, 0.0] |
| 1 | `Top` | CanvasRenderer,Image | [0.0, 0.0, 0.0, 0.0] | - | [0.0, 0.0] |
| 1 | `Bottom` | CanvasRenderer,Image | [0.0, 0.0, 0.0, 0.0] | - | [0.0, 0.0] |

## location-city-standalone_scenes_city_standalone.unity（`location-city-standalone_scenes_city_standalone.unity.bundle`，525.5 MB）

- Canvas：1；UI 根树：1；RectTransform 节点：9
- CanvasScaler：`{"Canvas": {"uiScaleMode": 0, "referenceResolution": {"x": 800.0, "y": 600.0}, "screenMatchMode": 0, "matchWidthOrHeight": 0.0, "referencePixelsPerUnit": 100.0, "scaleFactor": 1.0}}`
  - Canvas `Canvas` renderMode=2 sortingOrder=3

### location-city-standalone_scenes_city_standalone.unity / Canvas（根 `Canvas`）

canvasSize=[1600.0, 1200.0] renderMode=2

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `Canvas` | Canvas,CanvasScaler,RectMask2D | [-801.47, -599.93, 1600.0, 1200.0] | [0.0, 0.0, 100.0, 100.0] | [1600.0, 1200.0] |
| 1 | `Unlocking` | CanvasGroup | [-801.47, -599.93, 1600.0, 1200.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `Text (TMP) (3)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [-801.47, 370.47, 1600.0, 119.2] | [0.0, 80.87, 100.0, 9.93] | [0.0, 119.2] |
| 2 | `Text (TMP)` | CanvasRenderer,TextMeshProUGUI,LocalizeStringEvent,AnimatedProgressTextView | [-801.47, -489.53, 1600.0, 119.2] | [0.0, 9.2, 100.0, 9.93] | [0.0, 119.2] |
| 2 | `Progress` | CanvasRenderer,Image | [-351.47, -98.43, 700.0, 97.0] | [28.12, 41.79, 43.75, 8.08] | [700.0, 97.0] |
| 2 | `ProgressBar` | CanvasRenderer,Image | [-361.47, -108.43, 720.0, 117.0] | [27.5, 40.96, 45.0, 9.75] | [720.0, 117.0] |
| 1 | `Locked` | - | [-801.47, -599.93, 1600.0, 1200.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `Text (TMP) (2)` | CanvasRenderer,TextMeshProUGUI,LocalizeStringEvent | [-801.47, 370.47, 1600.0, 119.2] | [0.0, 80.87, 100.0, 9.93] | [0.0, 119.2] |
| 2 | `Text (TMP) (1)` | CanvasRenderer,TextMeshProUGUI,LocalizeStringEvent | [-801.47, -489.53, 1600.0, 119.2] | [0.0, 9.2, 100.0, 9.93] | [0.0, 119.2] |

## scriptableobjects_assets_all（`scriptableobjects_assets_all.bundle`，45.6 MB）

- Canvas：0；UI 根树：1；RectTransform 节点：5

### scriptableobjects_assets_all / -（根 `ServerShutdownNotificationView`）

canvasSize=[410.0, 38.0] renderMode=None

| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |
|---:|---|---|---|---|---|
| 0 | `ServerShutdownNotificationView` | ServerShutdownNotificationView,StateGroup,StateRectTransform,TweenGroup | [0.0, 0.0, 410.0, 38.0] | [0.0, 0.0, 100.0, 100.0] | [410.0, 38.0] |
| 1 | `Notification` | CanvasRenderer,CanvasGroup,PositionTweenAnimation,AlphaCanvasGroupTweenAnimation | [0.0, 0.0, 410.0, 38.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `Bg` | CanvasRenderer,GraphicsPalette,Image,StateImage | [0.0, 0.0, 410.0, 38.0] | [0.0, 0.0, 100.0, 100.0] | [0.0, 0.0] |
| 2 | `Text` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [14.0, 6.0, 382.0, 26.0] | [3.41, 15.79, 93.17, 68.42] | [-28.0, -12.0] |
| 2 | `Text (1)` | CanvasRenderer,GraphicsPalette,TextMeshProUGUI,LocalizeStringEvent | [-100.46, 6.0, 610.91, 26.0] | [-24.5, 15.79, 149.0, 68.42] | [200.91, -12.0] |
