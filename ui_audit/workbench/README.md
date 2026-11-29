# ROB RUN · UI 工作台

Figma 式的 UI 复刻工作台：左侧页面/图层树、中间可缩放平移的 1920×1080 画板、右侧属性检查器、底部组件库抽屉。数据源是 `../out/ui_tree.json`（39,509 个 RectTransform，408 个 UI 根，616 类组件），全部离线，纯前端。

## 启动

```powershell
cd C:\Users\Lenovo\Desktop\robrun\ui_audit\workbench
npm install
npm run dev        # 首次自动 split；打开 http://localhost:5173 即见 KeyboardMouseBattleUi
```

| 命令 | 作用 |
|---|---|
| `npm run split` | `../out/ui_tree.json` → `public/data/index.json` + `stats.json` + `trees/<id>.json` ×408 |
| `npm run verify` | 无头校验：`data OK: 408 trees, 39509 nodes` + 逐节点布局偏差 + 规格断言 + 页面流可达数 |
| `npm run build` | `tsc -b` + vite build |

URL 参数 `?page=<rootName>` 可直接打开某页。

## 操作

- **画布**：滚轮缩放（以光标为中心，0.05×–4×）· 空格拖拽 / 中键拖拽 / 左键拖空白处平移 · `Ctrl+0` 适应窗口
- **选择**：悬停显示 `名称 · W×H · 屏幕% · @(x,y)`；点击选中（最小可见节点优先）；右键：跳到所在页面 / 复制选择器路径 / 显隐 / 导出
- **键盘**：`Ctrl+F` 搜索 · `↑↓` 遍历图层 · `←→` 父/子 · `Esc` 关弹窗/取消选择 · `I` 交互预览 · `H` 显示隐藏层 · `Backspace` 返回上一页
- **顶栏**：页面选择器（46 个页面级）· KM/Touch 设备切换 · 画布 / 页面地图 / 令牌 · 真实色 / 色+框 / 结构框 · 交互预览 · 1:1 校验 · 导出（PNG / JSON / React）

## 目录

```
scripts/split-trees.mjs   数据拆分（pathID 预先转字符串）
scripts/verify.mjs        无头校验（与画布共用 src/core/render.ts 定位逻辑）
scripts/lib/aggregate.mjs 组件类/字号/色彩聚合（照抄 preview/app.js buildComp）
mock/flow-rules.json      §4.4 页面流启发式，可人工修正（保存即热更新）
src/core/                 coords · treeOps · kinds · flowRules · render · hitTest · scroll · alignCheck · exporters
src/components/           TopBar · PageList · LayerTree · Canvas · NodeBox · Inspector · StateSwitch · LibraryDrawer · AlignReport · PageMap · TokensView · Rulers
src/components/interactions/  Button(含长按) · Toggle · Slider · TextField · Dropdown · ScrollArea · Modal(遮罩/通知条/暗角) · Marker
```

数据缺口与兜底见 [KNOWN_GAPS.md](KNOWN_GAPS.md)。
