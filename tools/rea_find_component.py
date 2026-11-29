"""REA: find prefab components by typetree key signature and dump them."""
import json
import os
import sys

import UnityPy

UnityPy.config.FALLBACK_UNITY_VERSION = "6000.3.18f1"
AA = r"C:\game\steamapps\common\Rob Run\ROB RUN_Data\StreamingAssets\aa\StandaloneWindows64"


def main():
    bundle = sys.argv[1]
    keys = sys.argv[2].split(",")
    path = bundle if os.path.isabs(bundle) else os.path.join(AA, bundle)
    env = UnityPy.load(path)
    print("loaded", path, "objects:", len(env.objects))
    for obj in env.objects:
        if obj.type.name != "MonoBehaviour":
            continue
        try:
            tree = obj.read_typetree()
        except Exception:  # noqa: BLE001
            continue
        if all(k in tree for k in keys):
            print("=== match path_id", obj.path_id, "keys", len(tree))
            print(json.dumps(tree, ensure_ascii=False, indent=1)[:120000])


if __name__ == "__main__":
    main()
