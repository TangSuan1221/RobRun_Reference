"""Find LocationPlotSpotView components and their PlotSpot transforms in the settlement scene."""
import json
import os

import UnityPy

UnityPy.config.FALLBACK_UNITY_VERSION = "6000.3.18f1"
AA = r"C:\game\steamapps\common\Rob Run\ROB RUN_Data\StreamingAssets\aa\StandaloneWindows64"
BUNDLE = os.path.join(AA, "location-settlement-data_assets_all.bundle")

env = UnityPy.load(BUNDLE)
hits = []
for obj in env.objects:
    if obj.type.name != "MonoBehaviour":
        continue
    try:
        data = obj.read()
        script = data.m_Script.read() if data.m_Script else None
        cls = getattr(script, "m_ClassName", "") or ""
    except Exception:
        continue
    if cls != "LocationPlotSpotView":
        continue
    try:
        tree = obj.read_typetree()
    except Exception:
        tree = {}
    hits.append({"path_id": obj.path_id, "keys": list(tree.keys()), "tree": tree})

print("hits", len(hits))
for hit in hits[:20]:
    print(json.dumps(hit, ensure_ascii=False)[:1500])
with open("out/rea_plotspots.json", "w", encoding="utf-8") as fh:
    json.dump(hits, fh, ensure_ascii=False, indent=1)
