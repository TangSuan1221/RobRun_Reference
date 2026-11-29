"""REA: inspect StateGroup elements and LODGroup raw structure."""
import json
import os

import UnityPy

UnityPy.config.FALLBACK_UNITY_VERSION = "6000.3.18f1"
AA = r"C:\game\steamapps\common\Rob Run\ROB RUN_Data\StreamingAssets\aa\StandaloneWindows64"
BUNDLE = "character_assets_.bundle"


def main():
    env = UnityPy.load(os.path.join(AA, BUNDLE))
    objs = {obj.path_id: obj for obj in env.objects}

    def tree(pid):
        return objs[pid].read_typetree()

    for pid in (2494046283178308064, -6840856622919650848):
        print("=== StateElement", pid)
        print(json.dumps(tree(pid), ensure_ascii=False, indent=1)[:6000])

    lg = tree(4200857499168207328)
    print("\n=== LODGroup raw first lod")
    print(json.dumps(lg.get("m_LODs")[0], ensure_ascii=False, indent=1)[:3000])

    smr = tree(7184564274356220384)
    print("\n=== strap bones raw first 5")
    print(json.dumps((smr.get("m_Bones") or [])[:5], ensure_ascii=False, indent=1))
    print("bone count", len(smr.get("m_Bones") or []))
    print("rootBone raw", json.dumps(smr.get("m_RootBone"), ensure_ascii=False))


if __name__ == "__main__":
    main()
