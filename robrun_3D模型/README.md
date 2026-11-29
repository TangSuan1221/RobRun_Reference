# ROB RUN 基地 3D 模型资源（客户端原始网格导出）

从已安装客户端 `D:\SteamLibrary\steamapps\common\Rob Run` 的 AssetBundle 静态导出，
**未运行游戏、未修改游戏文件**。共 **42 个模型**，含 **1,064,089 顶点 / 820,605 三角面 / 723 张贴图**，
OBJ 合计约 **139.4 MB**。

与同目录 `基地相关美术资产清单.md` 配套：那份讲"要做什么"，这份是"游戏里实际长什么样"的实物参考。

## 怎么打开

- **Blender**：`File → Import → Wavefront (.obj)`，选中 `<模型名>.obj`，材质与贴图自动挂上（MTL 已指向 `textures/`）。
  导入后若显示发黑，把材质的 Roughness 调到 0.6 左右、Base Color 接 `map_Kd` 即可（原材质是 HDRP Lit，OBJ 只保留近似）。
- **3ds Max / Maya**：直接 Import OBJ，同样会自动读取同名 MTL。
- **只想快速看**：双击各模型目录下的 `preview.png`（前/侧/俯/等轴测四视图），或看根目录 `00_总览预览.png`。
- **Excel 查清单**：`00_模型清单.csv`（UTF-8 BOM，双击即可）。

## 目录结构

```
<模型名>/
  <模型名>.obj       # 网格 + UV + 法线，按节点分成 o/g 组，可单独隔离每件家具
  <模型名>.mtl       # 材质，map_Kd 指向 textures/
  textures/*.png     # 贴图，游戏原始分辨率（256~2048）
  preview.png        # 四视图预览
  model_info.json    # 统计信息与源 prefab 路径
```

## 模型清单

| 分组 | 模型 | 网格 | 顶点 | 三角面 | 贴图 | OBJ(MB) |
|---|---|---|---:|---:|---:|---:|
| 01_主屋 | `home_0_Trailer` | 377 | 123,238 | 105,568 | 107 | 16.88 |
| 01_主屋 | `home_1_SmallHouse` | 870 | 285,081 | 221,131 | 152 | 38.68 |
| 01_主屋 | `home_2_Mansion` | 355 | 180,006 | 126,847 | 78 | 23.53 |
| 02_围墙 | `compound_wall_0_FarmFence` | 85 | 7,108 | 4,234 | 1 | 0.82 |
| 02_围墙 | `compound_wall_1_MeshFence_Grid` | 83 | 32,129 | 27,916 | 9 | 4.32 |
| 02_围墙 | `compound_wall_2_MetalFence` | 70 | 12,264 | 8,245 | 10 | 1.48 |
| 02_围墙 | `compound_wall_3_StoneFence` | 157 | 80,437 | 54,227 | 13 | 10.07 |
| 02_围墙 | `compound_wall_4_FarmFence_variant` | 85 | 7,108 | 4,234 | 1 | 0.82 |
| 03_附属建筑 | `outbuilding_car_garage_0` | 47 | 24,202 | 18,287 | 30 | 3.04 |
| 03_附属建筑 | `outbuilding_car_garage_1` | 60 | 30,331 | 22,339 | 36 | 3.8 |
| 03_附属建筑 | `outbuilding_car_lift` | 27 | 6,823 | 4,829 | 7 | 0.81 |
| 03_附属建筑 | `outbuilding_crypto_farm` | 806 | 51,342 | 30,584 | 20 | 6.12 |
| 03_附属建筑 | `outbuilding_helicopter_garage` | 9 | 5,034 | 4,240 | 13 | 0.62 |
| 03_附属建筑 | `outbuilding_meth_lab` | 42 | 13,114 | 9,779 | 25 | 1.61 |
| 03_附属建筑 | `outbuilding_plantation_growroom` | 131 | 67,794 | 62,146 | 45 | 9.3 |
| 03_附属建筑 | `outbuilding_storage_warehouse` | 34 | 12,890 | 9,188 | 23 | 1.56 |
| 03_附属建筑 | `outbuilding_workshop` | 126 | 37,070 | 32,087 | 41 | 4.92 |
| 04_地块 | `plot_base` | 2 | 3,233 | 2,958 | 8 | 0.41 |
| 05_储物 | `storage_small` | 2 | 408 | 410 | 1 | 0.05 |
| 05_储物 | `storage_medium` | 2 | 426 | 418 | 1 | 0.05 |
| 05_储物 | `storage_big` | 2 | 423 | 416 | 1 | 0.05 |
| 05_储物 | `opened_storage_small` | 2 | 308 | 215 | 1 | 0.03 |
| 05_储物 | `opened_storage_medium` | 2 | 369 | 264 | 1 | 0.04 |
| 05_储物 | `opened_storage_big` | 2 | 372 | 268 | 1 | 0.04 |
| 06_货架 | `shelving_small` | 1 | 896 | 504 | 1 | 0.1 |
| 06_货架 | `shelving_medium` | 1 | 944 | 528 | 1 | 0.1 |
| 06_货架 | `shelving_big` | 1 | 992 | 552 | 1 | 0.11 |
| 06_货架 | `closed_shelving_small` | 2 | 1,585 | 1,022 | 1 | 0.18 |
| 06_货架 | `closed_shelving_medium` | 2 | 1,625 | 1,046 | 1 | 0.18 |
| 06_货架 | `closed_shelving_big` | 2 | 1,665 | 1,070 | 1 | 0.19 |
| 07_工作台 | `cargo_open_workbench_cargo` | 3 | 10,189 | 8,606 | 7 | 1.28 |
| 07_工作台 | `cargo_open_workbench_lab` | 8 | 2,915 | 2,936 | 7 | 0.38 |
| 07_工作台 | `cargo_exchange_workbench` | 19 | 9,186 | 6,995 | 12 | 1.11 |
| 07_工作台 | `cargo_production_workbench_1` | 10 | 6,980 | 6,895 | 11 | 0.92 |
| 07_工作台 | `cargo_production_workbench_2` | 11 | 11,587 | 11,260 | 12 | 1.54 |
| 07_工作台 | `cargo_production_workbench_3` | 12 | 8,221 | 7,056 | 11 | 1.04 |
| 07_工作台 | `cargo_charge_workbench_garden_bed` | 9 | 8,297 | 7,170 | 12 | 1.05 |
| 07_工作台 | `cargo_charge_lab_freezer_small` | 5 | 759 | 534 | 3 | 0.09 |
| 07_工作台 | `cargo_charge_lab_freezer_medium` | 7 | 1,061 | 721 | 3 | 0.12 |
| 07_工作台 | `cargo_charge_lab_freezer_large` | 7 | 1,109 | 745 | 3 | 0.12 |
| 07_工作台 | `collection_table` | 4 | 9,763 | 8,513 | 5 | 1.24 |
| 08_建造预览 | `plot_unlock_builder` | 2 | 4,805 | 3,622 | 6 | 0.58 |

## 策划口径 ↔ 客户端 prefab 对照

| 分组 | 策划/注册表名 | 客户端 prefab |
|---|---|---|
| 主屋 | home_0 Trailer（初始白送） | `playerhousebase_00` |
| 主屋 | home_1 Small House | `playerhousebase_01` |
| 主屋 | home_2 Mansion | `playerhousebase_02` |
| 围墙 | CompoundWall0 Farm Fence（木栏，↔ wall_1） | `compound_wall_0_FarmFence` |
| 围墙 | CompoundWall1 Grid/Mesh Fence（↔ wall_2） | `compound_wall_1_MeshFence_Grid` |
| 围墙 | CompoundWall2 Metal Fence（↔ wall_3） | `compound_wall_2_MetalFence` |
| 围墙 | CompoundWall3 Stone/Concrete Fence（↔ wall_4） | `compound_wall_3_StoneFence` |
| 围墙 | 额外档：Farm Fence 副本（与 wall_0 同模，疑似占位） | `compound_wall_4_FarmFence_variant` |
| 附属建筑 | CarGarage0（↔ car_garage_1） | `outbuilding_car_garage_0` |
| 附属建筑 | CarGarage1 Large（↔ car_garage_2） | `outbuilding_car_garage_1` |
| 附属建筑 | CarLift（↔ car_lift_1） | `outbuilding_car_lift` |
| 附属建筑 | CryptoFarm1 矿场 | `outbuilding_crypto_farm` |
| 附属建筑 | HelicopterGarage0 Helipad | `outbuilding_helicopter_garage` |
| 附属建筑 | MethLab1 Chemical Laboratory | `outbuilding_meth_lab` |
| 附属建筑 | NarcoFarm1 Grow Room 种植房 | `outbuilding_plantation_growroom` |
| 附属建筑 | Storage1 Warehouse | `outbuilding_storage_warehouse` |
| 附属建筑 | Workshop1 工作间 | `outbuilding_workshop` |
| 地块 | Plot 地块本体（含地面/道路/植被） | `plot_base` |
| 储物 | StorageSmall 保险箱 storage_1 | `storage_small` |
| 储物 | StorageMedium 保险箱 storage_2 | `storage_medium` |
| 储物 | StorageBig 保险箱 storage_3 | `storage_big` |
| 储物 | OpenedStorageSmall 床头柜 storage_4 | `opened_storage_small` |
| 储物 | OpenedStorageMedium 床头柜 storage_5 | `opened_storage_medium` |
| 储物 | OpenedStorageBig 床头柜 storage_6 | `opened_storage_big` |
| 货架 | ShelvingSmall shelving_1 | `shelving_small` |
| 货架 | ShelvingMedium shelving_2 | `shelving_medium` |
| 货架 | ShelvingBig shelving_3 | `shelving_big` |
| 货架 | ClosedShelvingSmall 安保柜 shelving_4 | `closed_shelving_small` |
| 货架 | ClosedShelvingMedium 安保柜 shelving_5 | `closed_shelving_medium` |
| 货架 | ClosedShelvingBig 安保柜 shelving_6 | `closed_shelving_big` |
| 工作台 | Cargo Workbench 开箱台（货箱） | `cargo_open_workbench_cargo` |
| 工作台 | Lab Table 开箱台（实验台） | `cargo_open_workbench_lab` |
| 工作台 | Contraband Workbench 走私台 | `cargo_exchange_workbench` |
| 工作台 | Chemical Reactor 1 合成台 | `cargo_production_workbench_1` |
| 工作台 | Chemical Reactor 2 合成台 | `cargo_production_workbench_2` |
| 工作台 | Chemical Reactor 3 合成台 | `cargo_production_workbench_3` |
| 工作台 | Grow Table 蓄能种植床 | `cargo_charge_workbench_garden_bed` |
| 工作台 | Industrial Freezer 1 蓄冷台 | `cargo_charge_lab_freezer_small` |
| 工作台 | Industrial Freezer 2 蓄冷台 | `cargo_charge_lab_freezer_medium` |
| 工作台 | Industrial Freezer 3 蓄冷台 | `cargo_charge_lab_freezer_large` |
| 工作台 | Collection Table 收藏台 | `collection_table` |
| 建造预览 | PlotUnlockBuilder 地块解锁建造器 | `plot_unlock_builder` |

> 注意 0 基/1 基陷阱：注册表属性名是 0 基（`Home0/1/2`），而 Wiki 图标资源名是 1 基（`home_1/2/3`）；
> 客户端 prefab 又是另一套（`playerhousebase_00/01/02`）。三者指同一批资产。

## 来源 bundle

- `location-settlement-data_assets_all.bundle`
- `shared-environment-plot_assets_all.bundle`
- `979ebaa5a17ed2834a47fa1373510580_monoscripts.bundle`
- `979ebaa5a17ed2834a47fa1373510580_unitybuiltinassets.bundle`
- `environment-materiallibrary-legacy_assets_all.bundle`
- `environment-props-legacy_assets_all.bundle`
- `equipement_assets_vfx.bundle`
- `scriptableobjects_assets_all.bundle`
- `shaders_assets_all.bundle`
- `shared-environment-common_assets_all.bundle`
- `shared-environment-desert_assets_all.bundle`
- `shared-environment-props_assets_all.bundle`
- `shared-global_assets_all.bundle`
- `weapon-lmg_assets_all.bundle`
- `wwisedata_scriptableobject_assets_all.bundle`

## 已知限制（重要，交给美术前务必知道）

1. **外观是"整块地块"**：`playerhousebase_*`、`outbuilding_*` 等 prefab 在原游戏里就是**带周边陈设的整体**——
   主屋里含室内家具、灯具、监控、保险箱，地块含棕榈树/柏树/道路/围栏。要拆单件请在 Blender 里按 `o`/`g` 组隔离，
   或按 `model_info.json` 的节点名筛（如 `playerhousebase_02_main_LOD` 是主屋壳，`PalmTree_01_LOD_*` 是树）。
2. **贴图是游戏内分辨率**，不是源工程 PSD。该作环境贴图多为 256–1024，UI 图集才有 4K 档。
3. **无法线贴图的视觉效果**：`map_Bump` 已导出，但 OBJ 不携带切线空间信息，HDRP 的多层材质
   （`_Layer1BaseMap` / `_GrungeMap` / `_MaskMap`）只保留了 `_BaseMap`，其余槽位写在 MTL 注释里。
4. **内置图元**：162 个 `Cube`（玻璃/墙体挡块）在引擎里是 Unity 内置资源，此处按 1×1×1 立方体重建。
5. **无骨骼动画**：这些是静态建筑/道具，`_map` 低模变体未导出。
6. **碰撞体、LOD1+、粒子、着色器**未包含。

## 重新生成

```powershell
$env:PYTHONPATH='tools/pylib'
python -X utf8 tools/export_models_3d.py --out robrun_3D模型
python -X utf8 tools/batch_preview.py robrun_3D模型 300 4
python -X utf8 tools/make_index.py robrun_3D模型
```

脚本清单：
- `tools/export_models_3d.py` — 主导出器（UnityPy 读 bundle → OBJ/MTL/PNG）
- `tools/batch_preview.py` — 批量四视图预览
- `tools/make_index.py` — 本 README / CSV / 总览图
- `tools/preview_obj.py` — 无依赖 OBJ 渲染器（画家算法 + 贴图取色）
- `tools/probe_model_export.py` / `tools/diag_export.py` — 取数探针与缺口诊断
- `tools/pylib/fmod_toolkit.py` / `tools/pylib/astc_encoder.py` — UnityPy 的可选依赖存根（本导出不需要音频/ASTC）
