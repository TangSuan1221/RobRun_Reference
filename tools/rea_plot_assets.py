"""REA: inspect plot/building view ScriptableObjects and local prefab bounds."""
import json
import os
import sys

import UnityPy

UnityPy.config.FALLBACK_UNITY_VERSION = "6000.3.18f1"

AA = r"C:\game\steamapps\common\Rob Run\ROB RUN_Data\StreamingAssets\aa\StandaloneWindows64"


def find_mb(bundle, name_substr):
    env = UnityPy.load(bundle)
    out = []
    for obj in env.objects:
        if obj.type.name != "MonoBehaviour":
            continue
        try:
            data = obj.read()
        except Exception:
            continue
        name = getattr(data, "m_Name", "") or ""
        if name_substr.lower() in name.lower():
            try:
                tree = obj.read_typetree()
            except Exception as exc:  # noqa: BLE001
                tree = {"__error": str(exc)}
            out.append({"path_id": obj.path_id, "name": name, "tree": tree})
    return out


def main():
    mode = sys.argv[1]
    if mode == "so":
        hits = find_mb(os.path.join(AA, "scriptableobjects_assets_all.bundle"), sys.argv[2])
        for hit in hits:
            print("===", hit["path_id"], hit["name"])
            print(json.dumps(hit["tree"], ensure_ascii=False, indent=1)[:20000])


if __name__ == "__main__":
    main()
