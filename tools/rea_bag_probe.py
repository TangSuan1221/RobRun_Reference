"""REA probe: enumerate objects in a bundle, optionally dump typetrees."""
import json
import os
import sys

import UnityPy

UnityPy.config.FALLBACK_UNITY_VERSION = "6000.3.18f1"

AA = r"C:\game\steamapps\common\Rob Run\ROB RUN_Data\StreamingAssets\aa\StandaloneWindows64"


def main():
    bundle = sys.argv[1]
    path = bundle if os.path.isabs(bundle) else os.path.join(AA, bundle)
    env = UnityPy.load(path)
    print("file:", path)
    for obj in env.objects:
        info = {"path_id": obj.path_id, "type": obj.type.name}
        try:
            data = obj.read()
            info["name"] = getattr(data, "m_Name", "")
        except Exception as exc:  # noqa: BLE001
            info["name"] = f"<read error: {exc}>"
        print(json.dumps(info, ensure_ascii=False))
        if len(sys.argv) > 2 and sys.argv[2] == "tree" and obj.type.name == "MonoBehaviour":
            try:
                tree = obj.read_typetree()
                print(json.dumps(tree, ensure_ascii=False, indent=1)[:8000])
            except Exception as exc:  # noqa: BLE001
                print("  tree error:", exc)


if __name__ == "__main__":
    main()
