"""REA: find named MonoBehaviour assets inside a bundle and dump typetree."""
import json
import os
import sys

import UnityPy

UnityPy.config.FALLBACK_UNITY_VERSION = "6000.3.18f1"

AA = r"C:\game\steamapps\common\Rob Run\ROB RUN_Data\StreamingAssets\aa\StandaloneWindows64"


def main():
    bundle = sys.argv[1]
    needles = [s.lower() for s in sys.argv[2:]]
    path = bundle if os.path.isabs(bundle) else os.path.join(AA, bundle)
    env = UnityPy.load(path)
    for obj in env.objects:
        if obj.type.name != "MonoBehaviour":
            continue
        try:
            data = obj.read()
        except Exception:  # noqa: BLE001
            continue
        name = getattr(data, "m_Name", "") or ""
        if needles and not any(n in name.lower() for n in needles):
            continue
        print("===", obj.path_id, name)
        try:
            tree = obj.read_typetree()
        except Exception as exc:  # noqa: BLE001
            print("tree error:", exc)
            continue
        text = json.dumps(tree, ensure_ascii=False, indent=1)
        print(text[:60000])


if __name__ == "__main__":
    main()
