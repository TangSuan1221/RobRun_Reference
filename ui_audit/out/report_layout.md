# Rob Run UI 布局度量（间距 / 内边距 / 元素尺寸档）

数据源：7 个含 UI 的 Addressables 包中全部 LayoutGroup / LayoutElement / ContentSizeFitter 的序列化字段实测。

## 1. 布局组间距 `m_Spacing`（出现次数）

| 间距 | 次数 |
|---:|---:|
| 0.0 px | 174 |
| 4.0 px | 64 |
| 6.0 px | 58 |
| 10.0 px | 53 |
| 8.0 px | 52 |
| 12.0 px | 35 |
| 20.0 px | 34 |
| 14.0 px | 26 |
| 2.0 px | 19 |
| 16.0 px | 16 |
| 5.0 px | 11 |
| 18.0 px | 5 |
| 24.0 px | 4 |
| -1.0 px | 4 |
| 28.0 px | 4 |
| -6.0 px | 4 |
| 40.0 px | 3 |
| 30.0 px | 3 |
| 26.0 px | 2 |
| 84.0 px | 2 |
| 32.0 px | 2 |
| 27.0 px | 2 |
| -4.0 px | 2 |
| 50.0 px | 2 |

## 2. 布局组内边距 `m_Padding`（左/右/上/下）

| L,R,T,B | 次数 | 主要组件 |
|---|---:|---|
| [16.0, 16.0, 4.0, 4.0] | 30 | HorizontalLayoutGroup:30 |
| [4.0, 4.0, 0.0, 0.0] | 30 | HorizontalLayoutGroup:30 |
| [8.0, 8.0, 2.0, 2.0] | 21 | HorizontalLayoutGroup:21 |
| [16.0, 16.0, 0.0, 0.0] | 17 | HorizontalLayoutGroup:17 |
| [0.0, 6.0, 0.0, 0.0] | 16 | HorizontalLayoutGroup:16 |
| [20.0, 20.0, 0.0, 0.0] | 12 | HorizontalLayoutGroup:12 |
| [0.0, 0.0, 76.0, 28.0] | 12 | GridLayoutGroup:12 |
| [0.0, 0.0, 48.0, 10.0] | 12 | GridLayoutGroup:12 |
| [0.0, 0.0, 0.0, 9.0] | 11 | HorizontalLayoutGroup:11 |
| [40.0, 12.0, 5.0, 5.0] | 10 | HorizontalLayoutGroup:10 |
| [0.0, 0.0, 42.0, 4.0] | 9 | GridLayoutGroup:9 |
| [0.0, 0.0, 0.0, 8.0] | 9 | HorizontalLayoutGroup:9 |
| [80.0, 80.0, 0.0, 0.0] | 8 | HorizontalLayoutGroup:8 |
| [-3.0, 0.0, 0.0, 0.0] | 8 | GridLayoutGroup:8 |
| [8.0, 8.0, 0.0, 8.0] | 6 | VerticalLayoutGroup:6 |
| [10.0, 10.0, 10.0, 10.0] | 5 | VerticalLayoutGroup:5 |
| [0.0, 0.0, 0.0, 10.0] | 5 | HorizontalLayoutGroup:5 |
| [0.0, 0.0, 28.0, 2.0] | 5 | GridLayoutGroup:5 |
| [0.0, 10.0, 0.0, 0.0] | 4 | HorizontalLayoutGroup:4 |
| [0.0, 0.0, 35.0, 2.0] | 4 | GridLayoutGroup:4 |

## 3. GridLayoutGroup 单元格尺寸

| cellSize | 次数 |
|---|---:|
| 100.0x100.0 | 26 |
| 178.0x178.0 | 9 |
| 146.0x146.0 | 9 |
| 113.0x113.0 | 8 |
| 26.0x26.0 | 6 |
| 150.0x150.0 | 4 |
| 182.0x182.0 | 2 |
| 16.0x16.0 | 2 |
| 196.0x212.0 | 2 |
| 110.0x120.0 | 1 |
| 100.0x72.0 | 1 |
| 8.0x8.0 | 1 |

## LayoutElement 最小宽 `m_MinWidth`

| 值 | 次数 |
|---:|---:|
| 200.0 px | 669 |
| 154.0 px | 17 |
| 150.0 px | 16 |
| 500.0 px | 15 |
| 160.0 px | 14 |
| 174.0 px | 14 |
| 600.0 px | 13 |
| 180.0 px | 10 |
| 4.0 px | 10 |
| 48.0 px | 10 |
| 20.0 px | 8 |
| 100.0 px | 7 |
| 358.0 px | 6 |
| 300.0 px | 6 |
| 40.0 px | 6 |
| 112.0 px | 4 |
| 14.0 px | 4 |
| 123.0 px | 3 |

## LayoutElement 首选宽 `m_PreferredWidth`

| 值 | 次数 |
|---:|---:|
| 16.0 px | 299 |
| 17.0 px | 292 |
| 1360.0 px | 81 |
| 1920.0 px | 72 |
| 32.0 px | 70 |
| 458.0 px | 56 |
| 54.0 px | 54 |
| 856.0 px | 51 |
| 2.0 px | 43 |
| 244.0 px | 40 |
| 562.0 px | 38 |
| 600.0 px | 35 |
| 3.0 px | 31 |
| 100.0 px | 30 |
| 284.0 px | 28 |
| 320.0 px | 27 |
| 180.0 px | 22 |
| 186.0 px | 20 |

## LayoutElement 最小高 `m_MinHeight`

| 值 | 次数 |
|---:|---:|
| 42.0 px | 19 |
| 34.0 px | 10 |
| 74.0 px | 10 |
| 30.0 px | 10 |
| 48.0 px | 9 |
| 20.0 px | 8 |
| 24.0 px | 6 |
| 32.0 px | 6 |
| 50.0 px | 6 |
| 40.0 px | 5 |
| 14.0 px | 4 |
| 184.0 px | 4 |
| 80.0 px | 4 |
| 56.0 px | 3 |
| 90.0 px | 2 |
| 44.0 px | 2 |
| 18.0 px | 2 |
| 22.0 px | 2 |

## LayoutElement 首选高 `m_PreferredHeight`

| 值 | 次数 |
|---:|---:|
| 50.0 px | 596 |
| 16.0 px | 313 |
| 17.0 px | 293 |
| 80.0 px | 185 |
| 42.0 px | 160 |
| 90.0 px | 158 |
| 32.0 px | 85 |
| 74.0 px | 71 |
| 54.0 px | 67 |
| 72.0 px | 37 |
| 40.0 px | 34 |
| 60.0 px | 31 |
| 18.0 px | 30 |
| 30.0 px | 21 |
| 68.0 px | 21 |
| 20.0 px | 20 |
| 56.0 px | 18 |
| 26.0 px | 18 |

## 4. ContentSizeFitter 模式

| 模式 | 次数 |
|---|---:|
| ContentSizeFitter fitH=2 fitV=0 | 485 |
| ContentSizeFitterWrap fitH=3 fitV=0 | 169 |
| ContentSizeFitterWrap fitH=2 fitV=0 | 134 |
| ContentSizeFitter fitH=0 fitV=2 | 104 |
| ContentSizeFitterWrap fitH=0 fitV=2 | 36 |
| ContentSizeFitter fitH=2 fitV=2 | 24 |
| ContentSizeFitterWrap fitH=4 fitV=2 | 8 |
| ContentSizeFitterWrap fitH=3 fitV=2 | 6 |
| ContentSizeFitterWrap fitH=0 fitV=1 | 4 |
| ContentSizeFitterWrap fitH=2 fitV=2 | 4 |
| ContentSizeFitter fitH=1 fitV=0 | 3 |
| ContentSizeFitter fitH=1 fitV=1 | 2 |
