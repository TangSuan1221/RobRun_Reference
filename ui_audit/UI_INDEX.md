# ROB RUN · UI 全量审计 → 组件库 / 尺寸规范 / 屏幕显示规范

> 任务：读取游戏中全部 UI 组件的层级与尺寸、给出它们在 WEB 页面中的范围，产出一套可**批量制作风格化视觉 UI 并替换**的组件库 + 尺寸规范 + 屏幕显示规范。
>
> 状态：**已完成**。真源 = 游戏 Unity UI（RectTransform 层级/锚点/像素尺寸），WEB 页面 = 呈现与替换载体。

---

## 一、先看结论（6 条）

1. **UI 全部藏在 4 个包里**：`space-battle_assets_all`(39,013 UI 对象) / `space-global_assets_all`(28,232) / `space-realm_assets_all`(4,974) / `space-mainmenu_assets_all`(2,171)。**不存在独立的 ui-prefabs bundle**；100+ 个 `ui-spriteatlas*` / `ui-skincenter-icons*` 只有图，没有结构。
2. **解出 39,509 个 RectTransform 节点、616 种组件类**，锚点全部解算为绝对矩形（含屏幕百分比）。
3. **自研控件类名 100% 可解析**：MonoScript 的 pathID 是类名的确定性哈希，从 `monoscripts.bundle`（1,451 个 MonoScript）建全表后，战斗包 52,699 个 MonoBehaviour **全部命中（52699/52699）**。
4. **换肤主入口不是 Sprite，是调色板**：`GraphicsPalette` 有 **24,904** 个实例，是全项目第一高频组件 —— 颜色不写死在 Image 上，改调色板 = 全量换色。
5. **参考分辨率 1920×1080**，按钮标准盒 **161×50**，主字号 **28px（16.8%）**，主强调色 **#c5fb31**（荧光绿）。
6. **补上了逆向文档的三处「未解」**：`TargetHint` 实测 **33×33**（T11§10 原标记未解）；`HealthBarView` 实测 **284×12**（带 238–372/8–20）；`ProceduralFrame` 实例 `ScanFrame` 实测 **62×62**。

## 二、交付物

### 规范（可执行）
| 文件 | 内容 |
|---|---|
| `ui_audit/spec/01-组件库.md` | 四层结构 + 616 类组件分类 + 每类实测尺寸 + 动效钩子 |
| `ui_audit/spec/02-尺寸规范.md` | 基准/栅格/间距阶/字号阶/控件高度带/图标阶/条状件/面板尺寸/圆角建议/验收口径 |
| `ui_audit/spec/03-屏幕显示规范.md` | 画布与缩放、9 个实测屏幕分区带、安全区、双输入体系、层级排序、命中区、热图结论、适配清单 |
| `ui_audit/spec/04-批量替换作业手册.md` | 三条替换通道（调色板/精灵/字体）+ 素材规格 + 流水线 + 5 条验收硬门 |

### WEB 页面（呈现「在屏幕中的范围」）
| 文件 | 用途 |
|---|---|
| `ui_audit/preview/index.html` | **交互式范围浏览器**：5 个视图（范围叠层 / 占用热图 / 组件库 / 视觉令牌 / 规范）|
| `ui_audit/preview/style.css` · `app.js` | 页面实现（用游戏实测色板渲染自身）|
| `ui_audit/preview/smoke_test.js` | 无浏览器冒烟测试（DOM 桩），已验证 5 个视图全部无异常 |
| `ui_audit/kit/index.html` | **组件库画廊**：色板/字号阶/按钮/输入/条状件/图标/面板/HUD 总装 |
| `ui_audit/kit/rr-tokens.css` | 设计令牌（换风格只改这个文件）|
| `ui_audit/kit/rr-components.css` | 组件骨架类，尺寸严格对齐实测值 |

### 原始数据
| 文件 | 体量 | 内容 |
|---|---|---|
| `ui_audit/out/ui_tree.json` | 14.5 MB | 39,509 节点完整树（层级/锚点/sizeDelta/解算矩形/屏幕%/组件/颜色/字号/文本）|
| `ui_audit/out/ui_data.js` | 14.5 MB | 同上，`window.RR_UI = {...}`，供 WEB 页面直接加载 |
| `ui_audit/out/report_components.md` | 87 KB | 616 类组件表 |
| `ui_audit/out/report_geometry.md` | 350 KB | 每个 UI 根的层级表 + 屏幕百分比 |
| `ui_audit/out/report_tokens.md` | 37 KB | 75 档字号 + 62 色板 + CanvasScaler |
| `ui_audit/out/report_layout.md` + `layout_metrics.json` | — | 间距/内边距/元素尺寸档实测 |
| `ui_audit/out/report_sprites.md` + `sprite_manifest.json` | — | 570 个 UI 精灵的原生规格 |
| `ui_audit/CENSUS.md` | — | 367 个 bundle 的全量 UI 普查表 |

### 工具（可重跑）
| 脚本 | 作用 |
|---|---|
| `ui_audit/census_bundles.py` | 全量普查：369 个 bundle 的 UI 对象类型统计 |
| `ui_audit/extract_ui.py` | 主提取：层级 + 锚点解算 + 组件类名 + 颜色/字号 |
| `ui_audit/extract_metrics.py` | 布局度量 + 570 个 UI 精灵清单 |
| `ui_audit/probe_scriptmap.py` | 验证 MonoScript pathID 跨包命中率（100%）|

## 三、怎么打开

```
双击  ui_audit\启动预览.cmd
```
或直接打开 `ui_audit\preview\index.html`（范围浏览器）与 `ui_audit\kit\index.html`（组件库画廊）。

**范围浏览器的用法**
1. 左列选任意 UI 根（408 个，按包分组）→ 中间 1920×1080 画布上按真实矩形画出全部组件框。
2. 悬停看该组件的实时范围（px + 屏幕百分比）；点击锁定，右栏出完整数据（锚点/sizeDelta/屏幕范围/组件/文本/颜色/层级路径）。
3. `深度 1–6` 控制展开层数；`网格 8px` 对齐检查；`安全区` 看 3.5% 边距；滚轮缩放、拖拽平移。
4. `占用热图`：把同包 191 个 UI 根的组件矩形叠到屏幕上，看出哪条带被占满。
5. `组件库`：616 类的实时聚合（实例数/尺寸中位/5–95% 带/主导锚点）。
6. `视觉令牌`：75 档字号 + 62 色的实测分布。
7. `规范`：把 02/03 号规范的关键表内联在页面里。

## 四、做批量风格化替换时的最短路径

```
① 改调色板（覆盖约 75% 的视觉量）
   ui_audit/kit/rr-tokens.css  →  --rr-accent / --rr-accent-2 / --rr-bone / --rr-ink
   生产环境同步改游戏内 GraphicsPalette 的同色条目

② 出图（按 report_sprites.md 的原生规格）
   图标 256×256（占 39%）、宽图 512×239、卡片 512×384、面板底 512×256 九宫格 border 16/4
   三档 qhd / hd / 4k 同改或明确选档

③ 配对交付
   每个 KeyboardMouse* 原件必须配一个同名 Touch* 件

④ 回灌 + 验收
   5 条硬门见 spec/04 第 5 节（布局差 ≤2px、文本宽度 ≤1.05×、状态齐全、双端一致、分辨率安全）
```

## 五、边界与已知缺口

| 项 | 状态 |
|---|---|
| 39,509 个节点的层级/尺寸/锚点/屏幕范围 | ✅ 确定（实测解算） |
| 616 类组件名与实例数 | ✅ 确定（MonoScript 全表 100% 命中） |
| 字号/色板/间距/内边距 | ✅ 确定（序列化字段实测） |
| 570 个 UI 精灵原生尺寸 | ✅ 确定；但 `_hd` / `_qhd` 包只含 Texture2D（Sprite 资产集中在 `_4k`） |
| 组件的实际渲染网格（`OnPopulateMesh`） | ❌ 无 IL，无法还原（与逆向文档 322 §12 一致） |
| CanvasScaler 精确缩放参数 | ⚠️ 仅少数 Canvas 解析出 `renderMode=2`；缩放模式由画布尺寸恒定 1920×1080 反推 |
| 圆角/描边实际值 | ⚠️ 序列化无此字段，`spec/02 §8` 给的是**建议值**（已标注） |
| 32 种长按进程的时长、提示优先级 | ❌ 运行时逻辑，资产层不含（与 T11 §10 一致） |
| 沙箱限制 | ⚠️ 任何 python/pwsh 对工作区的**写入都被拒绝**（`PermissionError 13` / `Access denied`）；只有 write 工具能落盘 ⇒ 三个提取脚本需以 `danger-full-access` 重跑才能重新生成 out/ |
