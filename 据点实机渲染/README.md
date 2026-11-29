# 据点建造成果 · 实机渲染观察台

把 ROB RUN 客户端里**真实的建筑 3D 资源**（主屋 / 围墙 / 附属建筑 / 工作台 / 种植床 / 储物 / 货架）
从 Addressables bundle 里解出来，用 glTF + three.js 在浏览器里按实机材质渲染，并把「落位槽位」规则一并显示。

## 怎么打开

双击 **`启动预览.cmd`**（起本地静态服务并自动打开浏览器）。

> 必须走 HTTP：`file://` 下浏览器会以模块 CORS 拦掉 `app.js` 与 `.glb` 的读取。
> 手动等价命令：在本目录执行 `python -m http.server 8787`，然后访问 http://127.0.0.1:8787/index.html

## 页面上有什么

- **左栏**：42 个建筑资产，按「主屋 / 围墙 / 附属建筑 / 工作台 / 储物 / 货架 / 室内设施」分组；
  每行带官方 2D 图标、中英名、**实测占地（米）**、三角面数、所属槽位。支持搜索。
- **中间**：three.js 实时渲染（真实网格 + 真实贴图 + 阴影 + ACES 色调映射）。
  1 米网格帮你直接读占地；可切线框、自转、重置视角、导出 PNG；`←/→` 换资产。
  「地块组装」模式把围墙圈 + 主屋 + 当前资产摆在一起看尺度关系（位置按包围盒推算，**不是原作坐标**）。
- **右栏**：实测三向尺寸、落位槽位链（主屋槽 / 围墙槽 / 附属建筑槽 Slot0–1 / 台位 Slot0–5 / …）、
  容器与升级槽说明、以及软件渲染的离线核验图。

## 数据是怎么来的（可复核）

| 环节 | 做法 | 产物 |
|---|---|---|
| 定位资源 | Addressables 包在 `D:\SteamLibrary\steamapps\common\Rob Run\ROB RUN_Data\StreamingAssets\aa\StandaloneWindows64`，`location-settlement-data_assets_all.bundle` 含全部地块建筑预制体 | — |
| 解依赖 | `tools/rr_locate_cabs.py` 扫全部 369 个 bundle，定位 13 个外链 CAB → 加载贴图依赖包 | `out/3d/cab_map.json` |
| 导模型 | `tools/rr_export3d.py`：UnityPy 递归 Transform 求世界矩阵 → 合并网格 → 按材质分 primitive → 自写 GLB 打包（贴图内嵌 JPEG/PNG） | `models/*.glb` + `models/manifest.json` |
| 自检 | `tools/rr_preview3d.py`：纯 PIL painter's algorithm 软件渲染 GLB → PNG，肉眼核对几何与贴图 | `thumbs/*.png` |
| 页面数据 | `tools/rr_build_page_data.py`：manifest + 官方图标索引 + 槽位知识 → `data.js` | `data.js`、`icons/` |

重新生成全部产物（需 Python 3.11 + 已装依赖见 `tools/pylib`）：

```bat
python tools\rr_locate_cabs.py
python tools\rr_export3d.py --out 据点实机渲染\models --ext all --max-tex 512
python tools\rr_preview3d.py --dir 据点实机渲染\models --out 据点实机渲染\thumbs --size 640x480
python tools\rr_build_page_data.py
```

## 口径与诚实声明

1. **几何与贴图是原作真实资源**，未做任何重拓扑或美化；贴图 512px 上限、无 alpha 的转 JPEG 压缩，
   渲染做了 金属度≤0.25 / 粗糙度≥0.55 的收敛（原作是 HDRP 分层材质，含 `_Layer1BaseMap`/`_GrungeMap`/顶点色，
   glTF 只承载了 `_BaseMap × _BaseColor` 这一层）。
2. **背面剔除与 Alpha 裁剪按 Unity 参数还原**：`_CullMode == 0` 才双面；`_AlphaClip == 1` 或底面贴图带
   alpha 通道 → `alphaMode: MASK`（否则植被/网片会变成一整块白面）。
3. **渲染时按材质名过滤了两类东西**（右上角会显示隐藏数量）：
   `Vfx_*` / 体积光锥 / `SettlementTerrainBlend_*` 之类的地形融合面——它们在原作里由 VFX 与 HDRP 地形
   着色器负责，glTF 无法表达，硬画出来就是一坨白色外壳。半透明的 `*_Transparent` / `*_Glass` 按 32% 透明度混合。
4. **槽位枚举与数量是代码实证**：`PlotBuildingCargoWorkbenchSlotDescriptions = Slot0–5`、
   `OutbuildingSlotDescription = Slot0/Slot1`、`StorageSlotDescriptions = Slot0–7` 等均出自 `out/il2cpp/dump.cs`。
5. **布局/坐标不是原作数据**：建造槽只有 `Position + Orientation`，其数值未从服务器下发数据中取到；
   页面的「地块组装」只按包围盒摆放，仅用于看尺度。
6. **尺寸是包围盒实测值**，含预制体内全部子对象——所以 `Home1/Home2` 量出来是整块地块（约 80×55 m），
   `CompoundWall*` 量出来的是一整圈围墙周长，`NarcoFarm1` 含露天种植区。右侧详情有对应提示。
7. **地面污渍/草地/痕迹**这类内容在客户端是 HDRP Decal 投影器与地形层，不属于网格，所以解不出来；
   页面用一张纯色地平面 + 1 m 网格代替。

## 许可

资源版权归 Kefir 所有，本目录仅作逆向研究与内部设计参照，不要对外分发模型文件。
