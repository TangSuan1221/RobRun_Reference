"""Probe the settlement bundle for player house prefabs."""
import json
import os

import UnityPy

UnityPy.config.FALLBACK_UNITY_VERSION = "6000.3.18f1"
AA = r"C:\game\steamapps\common\Rob Run\ROB RUN_Data\StreamingAssets\aa\StandaloneWindows64"
BUNDLE = os.path.join(AA, "location-settlement-data_assets_all.bundle")

env = UnityPy.load(BUNDLE)
print("objects", len(env.objects))
for obj in env.objects:
    try:
        name = obj.peek_name()
    except Exception:
        name = None
    if name and "playerhousebase" in name.lower():
        print("HIT", obj.type.name, obj.path_id, name)
        data = obj.read()
        print("  attrs", [a for a in dir(data) if not a.startswith("_")][:60])
        if obj.type.name == "GameObject":
            print("  components", len(getattr(data, "m_Component", [])))
            for comp in getattr(data, "m_Component", [])[:20]:
                p = comp.component if hasattr(comp, "component") else comp
                try:
                    c = p.read()
                    print("   ", c.__class__.__name__, getattr(c, "m_Name", ""))
                except Exception as exc:
                    print("    err", exc)
