# -*- coding: utf-8 -*-
"""make_index.py — 为 3D 模型导出目录生成清单 CSV、总览预览图与 README。

用法: python -X utf8 tools/make_index.py <导出根目录>
"""
import os, sys, json, csv, math
from PIL import Image, ImageDraw

# 策划口径（注册表）↔ 客户端 prefab 名 对照
MAPPING = [
    ('主屋', 'home_0 Trailer（初始白送）', 'playerhousebase_00'),
    ('主屋', 'home_1 Small House', 'playerhousebase_01'),
    ('主屋', 'home_2 Mansion', 'playerhousebase_02'),
    ('围墙', 'CompoundWall0 Farm Fence（木栏，↔ wall_1）', 'compound_wall_0_FarmFence'),
    ('围墙', 'CompoundWall1 Grid/Mesh Fence（↔ wall_2）', 'compound_wall_1_MeshFence_Grid'),
    ('围墙', 'CompoundWall2 Metal Fence（↔ wall_3）', 'compound_wall_2_MetalFence'),
    ('围墙', 'CompoundWall3 Stone/Concrete Fence（↔ wall_4）', 'compound_wall_3_StoneFence'),
    ('围墙', '额外档：Farm Fence 副本（与 wall_0 同模，疑似占位）', 'compound_wall_4_FarmFence_variant'),
    ('附属建筑', 'CarGarage0（↔ car_garage_1）', 'outbuilding_car_garage_0'),
    ('附属建筑', 'CarGarage1 Large（↔ car_garage_2）', 'outbuilding_car_garage_1'),
    ('附属建筑', 'CarLift（↔ car_lift_1）', 'outbuilding_car_lift'),
    ('附属建筑', 'CryptoFarm1 矿场', 'outbuilding_crypto_farm'),
    ('附属建筑', 'HelicopterGarage0 Helipad', 'outbuilding_helicopter_garage'),
    ('附属建筑', 'MethLab1 Chemical Laboratory', 'outbuilding_meth_lab'),
    ('附属建筑', 'NarcoFarm1 Grow Room 种植房', 'outbuilding_plantation_growroom'),
    ('附属建筑', 'Storage1 Warehouse', 'outbuilding_storage_warehouse'),
    ('附属建筑', 'Workshop1 工作间', 'outbuilding_workshop'),
    ('地块', 'Plot 地块本体（含地面/道路/植被）', 'plot_base'),
    ('储物', 'StorageSmall 保险箱 storage_1', 'storage_small'),
    ('储物', 'StorageMedium 保险箱 storage_2', 'storage_medium'),
    ('储物', 'StorageBig 保险箱 storage_3', 'storage_big'),
    ('储物', 'OpenedStorageSmall 床头柜 storage_4', 'opened_storage_small'),
    ('储物', 'OpenedStorageMedium 床头柜 storage_5', 'opened_storage_medium'),
    ('储物', 'OpenedStorageBig 床头柜 storage_6', 'opened_storage_big'),
    ('货架', 'ShelvingSmall shelving_1', 'shelving_small'),
    ('货架', 'ShelvingMedium shelving_2', 'shelving_medium'),
    ('货架', 'ShelvingBig shelving_3', 'shelving_big'),
    ('货架', 'ClosedShelvingSmall 安保柜 shelving_4', 'closed_shelving_small'),
    ('货架', 'ClosedShelvingMedium 安保柜 shelving_5', 'closed_shelving_medium'),
    ('货架', 'ClosedShelvingBig 安保柜 shelving_6', 'closed_shelving_big'),
    ('工作台', 'Cargo Workbench 开箱台（货箱）', 'cargo_open_workbench_cargo'),
    ('工作台', 'Lab Table 开箱台（实验台）', 'cargo_open_workbench_lab'),
    ('工作台', 'Contraband Workbench 走私台', 'cargo_exchange_workbench'),
    ('工作台', 'Chemical Reactor 1 合成台', 'cargo_production_workbench_1'),
    ('工作台', 'Chemical Reactor 2 合成台', 'cargo_production_workbench_2'),
    ('工作台', 'Chemical Reactor 3 合成台', 'cargo_production_workbench_3'),
    ('工作台', 'Grow Table 蓄能种植床', 'cargo_charge_workbench_garden_bed'),
    ('工作台', 'Industrial Freezer 1 蓄冷台', 'cargo_charge_lab_freezer_small'),
    ('工作台', 'Industrial Freezer 2 蓄冷台', 'cargo_charge_lab_freezer_medium'),
    ('工作台', 'Industrial Freezer 3 蓄冷台', 'cargo_charge_lab_freezer_large'),
    ('工作台', 'Collection Table 收藏台', 'collection_table'),
    ('建造预览', 'PlotUnlockBuilder 地块解锁建造器', 'plot_unlock_builder'),
]


def main():
    root = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else '.')
    res = {}
    rp = os.path.join(root, '_export_result.json')
    if os.path.exists(rp):
        res = json.load(open(rp, encoding='utf-8'))
    models = res.get('models', [])
    rows = []
    for m in models:
        d = os.path.join(root, m['group'], m['name'])
        prev = os.path.join(d, 'preview.png')
        rows.append({
            'group': m['group'], 'name': m['name'],
            'prefab': m['prefab'].split('/')[-1],
            'meshes': m['meshes'], 'verts': m['vertices'], 'tris': m['triangles'],
            'mats': m.get('materials', 0), 'tex': m.get('textures', 0),
            'obj_mb': round(m['obj_bytes'] / 1e6, 2),
            'has_preview': os.path.exists(prev),
        })
    # ---- CSV
    csv_p = os.path.join(root, '00_模型清单.csv')
    with open(csv_p, 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.writer(f)
        w.writerow(['分组', '模型名', '源 prefab', '网格数', '顶点数', '三角面', '材质数',
                    '贴图数', 'OBJ大小(MB)', '有预览图', '文件路径'])
        for r in rows:
            w.writerow([r['group'], r['name'], r['prefab'], r['meshes'], r['verts'], r['tris'],
                        r['mats'], r['tex'], r['obj_mb'], '是' if r['has_preview'] else '否',
                        '%s/%s/%s.obj' % (r['group'], r['name'], r['name'])])
    print('csv ->', csv_p, len(rows), 'rows')
    # ---- 总览预览
    prevs = [(r['group'], r['name'], os.path.join(root, r['group'], r['name'], 'preview.png'))
             for r in rows if r['has_preview']]
    if prevs:
        cell = 240
        cols = 5
        rowsn = math.ceil(len(prevs) / cols)
        sheet = Image.new('RGB', (cell * cols, cell * rowsn + 40), (14, 15, 18))
        for i, (g, n, p) in enumerate(prevs):
            try:
                im = Image.open(p).convert('RGB')
                im.thumbnail((cell - 8, cell - 8))
                x, y = (i % cols) * cell, (i // cols) * cell
                sheet.paste(im, (x + (cell - im.size[0]) // 2, y + (cell - im.size[1]) // 2))
                ImageDraw.Draw(sheet).text((x + 4, y + cell - 14), n[:30], fill=(210, 210, 120))
            except Exception:
                pass
        out = os.path.join(root, '00_总览预览.png')
        sheet.save(out)
        print('sheet ->', out, len(prevs), 'models')
    # ---- README
    total_v = sum(r['verts'] for r in rows)
    total_t = sum(r['tris'] for r in rows)
    total_tex = sum(r['tex'] for r in rows)
    total_mb = sum(r['obj_mb'] for r in rows)
    mp = '\n'.join('| %s | %s | `%s` |' % (a, b, c) for a, b, c in MAPPING)
    tbl = '\n'.join('| %s | `%s` | %s | %s | %s | %s | %s |' % (
        r['group'], r['name'], r['meshes'], f"{r['verts']:,}", f"{r['tris']:,}",
        r['tex'], f"{r['obj_mb']}") for r in rows)
    bund = res.get('bundles', [])
    readme = f"""# ROB RUN 基地 3D 模型资源（客户端原始网格导出）

从已安装客户端 `D:\\SteamLibrary\\steamapps\\common\\Rob Run` 的 AssetBundle 静态导出，
**未运行游戏、未修改游戏文件**。共 **{len(rows)} 个模型**，含 **{total_v:,} 顶点 / {total_t:,} 三角面 / {total_tex} 张贴图**，
OBJ 合计约 **{total_mb:.1f} MB**。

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
{tbl}

## 策划口径 ↔ 客户端 prefab 对照

| 分组 | 策划/注册表名 | 客户端 prefab |
|---|---|---|
{mp}

> 注意 0 基/1 基陷阱：注册表属性名是 0 基（`Home0/1/2`），而 Wiki 图标资源名是 1 基（`home_1/2/3`）；
> 客户端 prefab 又是另一套（`playerhousebase_00/01/02`）。三者指同一批资产。

## 来源 bundle

{chr(10).join('- `' + b + '`' for b in bund)}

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
"""
    open(os.path.join(root, 'README.md'), 'w', encoding='utf-8').write(readme)
    print('readme ok')


if __name__ == '__main__':
    main()
