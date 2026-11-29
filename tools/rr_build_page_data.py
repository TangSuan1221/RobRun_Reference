"""把 manifest.json + 官方 2D 图标 + 落位槽位知识合成页面数据 data.js，并把图标拷进页面目录。

输出：
  据点实机渲染/icons/*.webp      官方物品图标（来自 robrun.info，见 robrun_美术资源/00_索引.csv）
  据点实机渲染/data.js           window.RR_DATA = {...}

用法: python tools/rr_build_page_data.py
"""
from __future__ import annotations

import csv
import json
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PAGE = os.path.join(ROOT, "据点实机渲染")
MODELS = os.path.join(PAGE, "models")
ICON_SRC = os.path.join(ROOT, "robrun_美术资源")
ICON_DST = os.path.join(PAGE, "icons")

# 资产 id -> 官方图标内容 id（None = 该资产没有独立图标）
ICON_MAP = {
    "Home0": "home_1", "Home1": "home_2", "Home2": "home_3",
    "CompoundWall0": "wall_1", "CompoundWall1": "wall_2",
    "CompoundWall2": "wall_3", "CompoundWall3": "wall_4",
    "CarGarage0": "car_garage_1", "CarGarage1": "car_garage_2", "CarLift": "car_lift_1",
    "CryptoFarm1": "crypto_farm_1", "HelicopterGarage0": "helicopter_garage_1",
    "MethLab1": "meth_lab_1", "NarcoFarm1": "narco_farm_1",
    "Storage1": "storage_building_1", "Workshop1": "workshop_building_1",
    "GardenBed": "cargo_charge_workbench_garden_bed",
    "LabFreezer1": "cargo_charge_workbench_lab_freezer_1",
    "LabFreezer2": "cargo_charge_workbench_lab_freezer_2",
    "LabFreezer3": "cargo_charge_workbench_lab_freezer_3",
    "Workbench1": "cargo_exchange_workbench_1",
    "Workbench2": "cargo_workbench_1",
    "LabTable1": "cargo_workbench_lab_table_1",
    "CargoProductionWorkbench1": "cargo_production_workbench_1",
    "CargoProductionWorkbench2": "cargo_production_workbench_2",
    "CargoProductionWorkbench3": "cargo_production_workbench_3",
    "CollectionTable2": "collection_table",
    "StorageSmall": "storage_1", "StorageMedium": "storage_2", "StorageBig": "storage_3",
    "OpenedStorageSmall": "storage_4", "OpenedStorageMedium": "storage_5", "OpenedStorageBig": "storage_6",
    "ShelvingSmall": "shelving_1", "ShelvingMedium": "shelving_2", "ShelvingBig": "shelving_3",
    "ClosedShelvingSmall": "shelving_4", "ClosedShelvingMedium": "shelving_5",
    "ClosedShelvingBig": "shelving_6",
    "FirstAidCabinet0": "first_aid_cabinet_1",
}

# 落位链：category / 槽位枚举 / 槽数 / 证据
SLOT = {
    "Home0": ("MainBuildingSlot", 1, "PlotSchemeDescription.MainBuildingSlot ×1"),
    "Home1": ("MainBuildingSlot", 1, "PlotSchemeDescription.MainBuildingSlot ×1"),
    "Home2": ("MainBuildingSlot", 1, "PlotSchemeDescription.MainBuildingSlot ×1"),
    "CompoundWall0": ("CompoundWallSlot", 1, "PlotSchemeDescription.CompoundWallSlot ×1"),
    "CompoundWall1": ("CompoundWallSlot", 1, "PlotSchemeDescription.CompoundWallSlot ×1"),
    "CompoundWall2": ("CompoundWallSlot", 1, "PlotSchemeDescription.CompoundWallSlot ×1"),
    "CompoundWall3": ("CompoundWallSlot", 1, "PlotSchemeDescription.CompoundWallSlot ×1"),
    "CarGarage0": ("OutbuildingSlot", 2, "OutbuildingSlotDescriptions = Slot0/Slot1"),
    "CarGarage1": ("OutbuildingSlot", 2, "OutbuildingSlotDescriptions = Slot0/Slot1"),
    "CarLift": ("OutbuildingSlot", 2, "OutbuildingSlotDescriptions = Slot0/Slot1"),
    "CryptoFarm1": ("OutbuildingSlot", 2, "OutbuildingSlotDescriptions = Slot0/Slot1"),
    "HelicopterGarage0": ("OutbuildingSlot", 2, "OutbuildingSlotDescriptions = Slot0/Slot1"),
    "MethLab1": ("OutbuildingSlot", 2, "OutbuildingSlotDescriptions = Slot0/Slot1"),
    "NarcoFarm1": ("OutbuildingSlot", 2, "OutbuildingSlotDescriptions = Slot0/Slot1"),
    "Storage1": ("OutbuildingSlot", 2, "OutbuildingSlotDescriptions = Slot0/Slot1"),
    "Workshop1": ("OutbuildingSlot", 2, "OutbuildingSlotDescriptions = Slot0/Slot1"),
    "GardenBed": ("CargoChargeWorkbenchSlot", 6, "PlotBuildingCargoWorkbenchSlotDescriptions = Slot0–5"),
    "LabFreezer1": ("CargoChargeWorkbenchSlot", 6, "PlotBuildingCargoWorkbenchSlotDescriptions = Slot0–5"),
    "LabFreezer2": ("CargoChargeWorkbenchSlot", 6, "PlotBuildingCargoWorkbenchSlotDescriptions = Slot0–5"),
    "LabFreezer3": ("CargoChargeWorkbenchSlot", 6, "PlotBuildingCargoWorkbenchSlotDescriptions = Slot0–5"),
    "Workbench1": ("CargoWorkbenchSlot", 6, "PlotBuildingCargoWorkbenchSlotDescriptions = Slot0–5"),
    "Workbench2": ("CargoWorkbenchSlot", 6, "PlotBuildingCargoWorkbenchSlotDescriptions = Slot0–5"),
    "LabTable1": ("CargoWorkbenchSlot", 6, "PlotBuildingCargoWorkbenchSlotDescriptions = Slot0–5"),
    "CargoProductionWorkbench1": ("CargoProductionWorkbenchSlot", 6, "OutbuildingDescription.CargoProductionWorkbenchSlotsCollection"),
    "CargoProductionWorkbench2": ("CargoProductionWorkbenchSlot", 6, "OutbuildingDescription.CargoProductionWorkbenchSlotsCollection"),
    "CargoProductionWorkbench3": ("CargoProductionWorkbenchSlot", 6, "OutbuildingDescription.CargoProductionWorkbenchSlotsCollection"),
    "CollectionTable2": ("CollectionTableSlot", 4, "CollectionTableSlotDescriptions = Slot0–3"),
    "StorageSmall": ("StorageSlot", 8, "StorageSlotDescriptions = Slot0–7（主屋内）"),
    "StorageMedium": ("StorageSlot", 8, "StorageSlotDescriptions = Slot0–7（主屋内）"),
    "StorageBig": ("StorageSlot", 8, "StorageSlotDescriptions = Slot0–7（主屋内）"),
    "OpenedStorageSmall": ("StorageSlot", 8, "StorageSlotDescriptions = Slot0–7（主屋内）"),
    "OpenedStorageMedium": ("StorageSlot", 8, "StorageSlotDescriptions = Slot0–7（主屋内）"),
    "OpenedStorageBig": ("StorageSlot", 8, "StorageSlotDescriptions = Slot0–7（主屋内）"),
    "ShelvingSmall": ("ShelvingSlot", 7, "ShelvingSlotDescriptions = Slot0–6"),
    "ShelvingMedium": ("ShelvingSlot", 7, "ShelvingSlotDescriptions = Slot0–6"),
    "ShelvingBig": ("ShelvingSlot", 7, "ShelvingSlotDescriptions = Slot0–6"),
    "ClosedShelvingSmall": ("ShelvingSlot", 7, "ShelvingSlotDescriptions = Slot0–6"),
    "ClosedShelvingMedium": ("ShelvingSlot", 7, "ShelvingSlotDescriptions = Slot0–6"),
    "ClosedShelvingBig": ("ShelvingSlot", 7, "ShelvingSlotDescriptions = Slot0–6"),
    "FirstAidCabinet0": ("FirstAidCabinetSlot", 3, "FirstAidCabinetSlotDescriptions = Slot0–2"),
}

GROUP_ORDER = [
    ("MainBuilding", "主屋 / 地块"),
    ("CompoundWall", "围墙"),
    ("Outbuilding", "附属建筑"),
    ("Workbench", "工作台 / 种植"),
    ("Storage", "储物"),
    ("Shelving", "货架"),
    ("Furniture", "室内设施"),
    ("Plot", "其它"),
]

# 容器容量（来自 CargoWorkbench 描述类的字段）
CAPACITY = {
    "GardenBed": "货位 = CargoInventorySlotsCount（一株一货位）＋ SpeedupUpgrade 槽（UV Lamp/Water Pump/Fan）",
    "LabFreezer1": "货位 = CargoInventorySlotsCount ＋ 蒸发器/制冷剂升级槽",
    "LabFreezer2": "货位 = CargoInventorySlotsCount ＋ 蒸发器/制冷剂升级槽",
    "LabFreezer3": "货位 = CargoInventorySlotsCount ＋ 蒸发器/制冷剂升级槽",
    "Workbench1": "SlotsCount 货位 ＋ AdditionalSlotUpgrade（Tool Box）＋ SpeedupUpgrade（Label Printer）",
    "Workbench2": "SlotsCount 货位 ＋ AdditionalSlotUpgrade（Clamp/Weigher）＋ SpeedupUpgrade（Toolbox/Saw/Plasma）",
    "LabTable1": "SlotsCount 货位 ＋ AdditionalSlotUpgrade（Laboratory Scales）",
    "CargoProductionWorkbench1": "配方槽 ＋ ResultWeights 升级槽（Engine/Thermometer/Converter）",
    "CargoProductionWorkbench2": "配方槽 ＋ ResultWeights 升级槽（Engine/Thermometer/Converter）",
    "CargoProductionWorkbench3": "配方槽 ＋ ResultWeights 升级槽（Engine/Thermometer/Converter）",
}

NOTE = {
    "Home1": "注意：该预制体包含整块地块（主屋＋围墙＋院落），所以包围盒是 ~80×55 m 的地块尺度，不是单栋房子。",
    "Home2": "注意：同上，整块高级地块预制体。",
    "CompoundWall0": "围墙预制体是一整圈（4 段＋3 道门位），不是一个墙段，所以包围盒是地块周长。",
    "CompoundWall1": "围墙预制体是一整圈（4 段＋3 道门位），不是一个墙段，所以包围盒是地块周长。",
    "CompoundWall2": "围墙预制体是一整圈（4 段＋3 道门位），不是一个墙段，所以包围盒是地块周长。",
    "CompoundWall3": "围墙预制体是一整圈（4 段＋3 道门位），不是一个墙段，所以包围盒是地块周长。",
    "NarcoFarm1": "Grow Room 本体是里面那栋；外围是露天种植区与围墙，属于同一个预制体。",
    "Plot": "地块标记物，不是地皮本身（地皮由蓝图 PlotScheme 定义）。",
    "GardenBed": "台面上方悬浮的一排灯具是 Grow Lamp 升级件（SpeedupUpgrade 槽），预制体自带一份用于展示安装态；六个圆孔就是 CargoInventorySlotsCount 个植株货位。",
    "Home0": "Trailer 预制体自带雨棚/露台与院落杂物；蓝色墙板上的白/红/黄条纹来自 Trailer_WallMetal 贴图，不是渲染错误。",
}


def main():
    with open(os.path.join(MODELS, "manifest.json"), "r", encoding="utf-8") as fh:
        man = json.load(fh)
    assets = {a["id"]: a for a in man.get("assets", [])}

    # 官方图标索引
    icons = {}
    csv_path = os.path.join(ICON_SRC, "00_索引.csv")
    if os.path.exists(csv_path):
        with open(csv_path, "r", encoding="utf-8-sig", newline="") as fh:
            for row in csv.DictReader(fh):
                icons[row["内容id"]] = row
    os.makedirs(ICON_DST, exist_ok=True)

    out = []
    for cid, a in assets.items():
        if cid == "Plot":
            continue
        icon_id = ICON_MAP.get(cid)
        icon_rel = None
        icon_cn = icon_en = None
        if icon_id and icon_id in icons:
            row = icons[icon_id]
            src = os.path.join(ICON_SRC, row["分类"], row["文件名"])
            if os.path.exists(src):
                shutil.copyfile(src, os.path.join(ICON_DST, row["文件名"]))
                icon_rel = "icons/" + row["文件名"]
                icon_cn = row["中文名"]
                icon_en = row["英文名"]
        slot, slot_n, slot_ev = SLOT.get(cid, ("?", 1, ""))
        b = a.get("bbox", {})
        size = b.get("size", [0, 0, 0])
        out.append({
            "id": cid,
            "cn": a.get("cn"),
            "en": (icon_en or cid),
            "kind": a.get("kind"),
            "icon": icon_rel,
            "iconCn": icon_cn,
            "file": "models/" + a.get("file", cid + ".glb"),
            "bytes": a.get("bytes"),
            "tris": a.get("tris"),
            "verts": a.get("verts"),
            "meshes": a.get("meshes"),
            "materials": a.get("materials"),
            "textures": a.get("textures"),
            "size": [round(v, 3) for v in size],
            "bbox": b,
            "slot": slot,
            "slotCount": slot_n,
            "slotEvidence": slot_ev,
            "capacity": CAPACITY.get(cid, ""),
            "note": NOTE.get(cid, ""),
        })

    order = {g[0]: i for i, g in enumerate(GROUP_ORDER)}
    out.sort(key=lambda r: (order.get(r["kind"], 99), -(r["size"][0] * r["size"][2])))
    groups = [{"key": k, "label": lbl,
               "items": [r["id"] for r in out if r["kind"] == k]}
              for k, lbl in GROUP_ORDER]
    groups = [g for g in groups if g["items"]]

    data = {
        "generated": man.get("source", ""),
        "stats": {
            "count": len(out),
            "bytes": sum(r["bytes"] or 0 for r in out),
            "tris": sum(r["tris"] or 0 for r in out),
            "textures": man.get("tex_ok"),
        },
        "groups": groups,
        "assets": out,
        "slotChain": [
            {"key": "MainBuildingSlot", "label": "主屋槽", "count": 1, "note": "地块蓝图固定 1 个"},
            {"key": "CompoundWallSlot", "label": "围墙槽", "count": 1, "note": "地块蓝图固定 1 个（含 3 道门位）"},
            {"key": "OutbuildingSlot", "label": "附属建筑槽", "count": 2, "note": "Slot0 / Slot1"},
            {"key": "CargoWorkbenchSlot", "label": "台位槽", "count": 6, "note": "Slot0–5，可放开箱台/走私台/实验台"},
            {"key": "CargoChargeWorkbenchSlot", "label": "催熟台位", "count": 6, "note": "Grow Room 内，游戏内组名 Grow Tables"},
            {"key": "CargoProductionWorkbenchSlot", "label": "合成台位", "count": 6, "note": "工坊类附属建筑内"},
            {"key": "StorageSlot", "label": "储物槽", "count": 8, "note": "主屋内 Slot0–7"},
            {"key": "ShelvingSlot", "label": "货架槽", "count": 7, "note": "Slot0–6"},
            {"key": "CollectionTableSlot", "label": "收藏台槽", "count": 4, "note": "Slot0–3"},
            {"key": "FirstAidCabinetSlot", "label": "急救柜槽", "count": 3, "note": "Slot0–2"},
        ],
    }
    js = "window.RR_DATA = " + json.dumps(data, ensure_ascii=False, indent=1) + ";\n"
    with open(os.path.join(PAGE, "data.js"), "w", encoding="utf-8") as fh:
        fh.write(js)
    print("data.js: %d assets, %.1f MB models, icons %d" %
          (len(out), data["stats"]["bytes"] / 1e6, len(os.listdir(ICON_DST))))


if __name__ == "__main__":
    main()
