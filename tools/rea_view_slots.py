"""Read PlotMainBuildingView / PlotOutbuildingView serialized slot lists from prefabs."""
import json
import os

import UnityPy

UnityPy.config.FALLBACK_UNITY_VERSION = "6000.3.18f1"
AA = r"C:\game\steamapps\common\Rob Run\ROB RUN_Data\StreamingAssets\aa\StandaloneWindows64"
BUNDLE = os.path.join(AA, "location-settlement-data_assets_all.bundle")

COUNT_STEMS = [
    "StorageRoomIdsBySlotIndex",
    "ShelvingRoomIdsBySlotIndex",
    "FirstAidCabinetRoomIdsBySlotIndex",
    "CargoWorkbenchRoomIdsBySlotIndex",
    "CargoProductionRoomIdsBySlotIndex",
    "CargoChargeRoomIdsBySlotIndex",
    "CollectionTableRoomIdsBySlotIndex",
]
ARRAY_KEYS = ["Doors", "WindowBlinds", "PlotContainersView"]

env = UnityPy.load(BUNDLE)
rows = []
total = 0
for obj in env.objects:
    if obj.type.name != "MonoBehaviour":
        continue
    total += 1
    try:
        tree = obj.read_typetree()
    except Exception:
        continue
    keys = list(tree.keys())
    stems = [s for s in COUNT_STEMS if any(s in k for k in keys)]
    if not stems:
        continue
    try:
        data = obj.read()
        go = data.m_GameObject.read() if data.m_GameObject else None
        gname = go.m_Name if go else "?"
    except Exception:
        gname = "?"
    counts = {}
    for stem in stems:
        for key in keys:
            if stem in key:
                val = tree[key]
                if isinstance(val, list):
                    counts[stem] = len(val)
    arrays = {k: len(tree[k]) for k in ARRAY_KEYS if isinstance(tree.get(k), list)}
    rows.append({"gameobject": gname, "path_id": obj.path_id, "counts": counts, "arrays": arrays})

rows.sort(key=lambda r: r["gameobject"])
print("monobehaviours scanned", total, "hits", len(rows))
for row in rows:
    print(row["gameobject"], row["counts"], row["arrays"])
with open("out/rea_view_slots.json", "w", encoding="utf-8") as fh:
    json.dump(rows, fh, ensure_ascii=False, indent=1)
