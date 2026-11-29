"""List container paths for player house prefabs and prefab roots."""
import os

import UnityPy

UnityPy.config.FALLBACK_UNITY_VERSION = "6000.3.18f1"
AA = r"C:\game\steamapps\common\Rob Run\ROB RUN_Data\StreamingAssets\aa\StandaloneWindows64"
BUNDLE = os.path.join(AA, "location-settlement-data_assets_all.bundle")

env = UnityPy.load(BUNDLE)
print("container", len(env.container))
for path, ptr in env.container.items():
    if "playerhousebase" in path.lower() or "house" in path.lower():
        print(path, ptr.path_id)
