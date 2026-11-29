"""REA: dump LODGroup, bag strap StateGroup, strap bones and BagCharmController from character prefab."""
import json
import os

import UnityPy

UnityPy.config.FALLBACK_UNITY_VERSION = "6000.3.18f1"
AA = r"C:\game\steamapps\common\Rob Run\ROB RUN_Data\StreamingAssets\aa\StandaloneWindows64"
BUNDLE = "character_assets_.bundle"


def vec(v):
    if not isinstance(v, dict):
        return v
    return {k: round(v[k], 6) for k in v if isinstance(v[k], (int, float))}


def main():
    env = UnityPy.load(os.path.join(AA, BUNDLE))
    objs = {obj.path_id: obj for obj in env.objects}

    def tree(pid):
        return objs[pid].read_typetree()

    def go_name(ptr):
        if not isinstance(ptr, dict) or not ptr.get("m_PathID"):
            return None
        pid = ptr["m_PathID"]
        if pid not in objs:
            return f"<ext {pid}>"
        try:
            return tree(pid).get("m_Name")
        except Exception:  # noqa: BLE001
            return f"<{pid}>"

    # LODGroup
    print("### LODGroup 4200857499168207328")
    lg = tree(4200857499168207328)
    print("keys", list(lg.keys()))
    for i, lod in enumerate(lg.get("m_LODs") or []):
        print(i, json.dumps({"h": lod.get("screenRelativeTransitionHeight"), "fade": lod.get("fadeTransitionWidth")}, ensure_ascii=False),
              [go_name(r) for r in (lod.get("renderers") or [])][:12], "n=", len(lod.get("renderers") or []))
    print("size", lg.get("m_Size"), "localRef", lg.get("m_LocalReferencePoint"))

    # StateGroup
    sg_pid = 6091803580689543648
    print("\n### StateGroup", sg_pid)
    sg = tree(sg_pid)
    print(json.dumps(sg, ensure_ascii=False, indent=1)[:40000])

    # strap SMR lod0
    print("\n### Strap SMR lod0")
    smr = tree(7184564274356220384)
    print("keys", list(smr.keys()))
    print("mesh", go_name(smr.get("m_Mesh")) or smr.get("m_Mesh"))
    print("bones", [go_name(b) for b in (smr.get("m_Bones") or [])])
    print("rootBone", go_name(smr.get("m_RootBone")))
    print("materials", smr.get("m_Materials"))
    print("aabb", smr.get("m_AABB"))

    # find BagCharmController
    print("\n### BagCharmController search")
    for obj in env.objects:
        if obj.type.name != "MonoBehaviour":
            continue
        try:
            t = obj.read_typetree()
        except Exception:  # noqa: BLE001
            continue
        if "charmPlaceholder" in t and "firstBone" in t:
            print("pid", obj.path_id)
            print(json.dumps(t, ensure_ascii=False, indent=1)[:20000])
            for key in ("charmPlaceholder", "rootBone", "firstBone", "firstBoneBind", "secondBone"):
                ptr = t.get(key) or {}
                pid = ptr.get("m_PathID")
                if pid in objs:
                    tr = tree(pid)
                    print(key, go_name(tr.get("m_GameObject")), vec(tr.get("m_LocalPosition")), vec(tr.get("m_LocalRotation")))


if __name__ == "__main__":
    main()
