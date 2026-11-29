"""REA: dump CharacterCustomizationView prefab component with resolved transforms."""
import json
import os
import sys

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

    def go_name(go_ptr):
        if not go_ptr or not go_ptr.get("m_PathID"):
            return None
        go = tree(go_ptr["m_PathID"])
        return go.get("m_Name")

    def transform_of(go_name_target):
        for pid, obj in objs.items():
            if obj.type.name != "Transform":
                continue
            t = obj.read_typetree()
            try:
                name = go_name(t.get("m_GameObject"))
            except Exception:  # noqa: BLE001
                continue
            if name == go_name_target:
                return pid, t
        return None, None

    def transform_chain(pid, depth=0):
        if not pid or depth > 12:
            return []
        t = tree(pid)
        name = go_name(t.get("m_GameObject"))
        chain = [{
            "pid": pid,
            "name": name,
            "localPosition": vec(t.get("m_LocalPosition")),
            "localRotation": vec(t.get("m_LocalRotation")),
            "localScale": vec(t.get("m_LocalScale")),
        }]
        chain += transform_chain((t.get("m_Father") or {}).get("m_PathID"), depth + 1)
        return chain

    def resolve_ptr(ptr):
        if not ptr or not ptr.get("m_PathID"):
            return None
        pid = ptr["m_PathID"]
        obj = objs.get(pid)
        if obj is None:
            return {"pid": pid, "note": "external"}
        kind = obj.type.name
        out = {"pid": pid, "type": kind}
        try:
            t = obj.read_typetree()
        except Exception:  # noqa: BLE001
            return out
        if kind in ("MeshRenderer", "SkinnedMeshRenderer", "MeshFilter", "LODGroup"):
            out["gameObject"] = go_name(t.get("m_GameObject"))
            if "m_Mesh" in t:
                mp = (t.get("m_Mesh") or {}).get("m_PathID")
                out["mesh"] = objs[mp].read().m_Name if mp in objs else mp
            if "m_Materials" in t:
                mats = []
                for m in t["m_Materials"]:
                    mpid = (m or {}).get("m_PathID")
                    if mpid in objs:
                        mats.append(objs[mpid].read().m_Name)
                    else:
                        mats.append(mpid)
                out["materials"] = mats
        return out

    target = None
    for obj in env.objects:
        if obj.type.name != "MonoBehaviour":
            continue
        try:
            t = obj.read_typetree()
        except Exception:  # noqa: BLE001
            continue
        if "_bagPlaceholder" in t and "_keychainPlaceholder" in t:
            target = (obj.path_id, t)
            break
    if not target:
        print("not found")
        return
    pid, t = target
    print("component pid", pid, "keys", list(t.keys()))
    print("lod count", len(t.get("_lods") or []))
    with open("out/character_customization_view.json", "w", encoding="utf-8") as fh:
        json.dump(t, fh, ensure_ascii=False, indent=1)

    for lod_i, lod in enumerate(t.get("_lods") or []):
        print(f"\n--- LOD {lod_i}")
        for k, v in lod.items():
            print(" ", k, json.dumps(resolve_ptr(v), ensure_ascii=False))

    print("\n--- placeholders")
    for k in ("_bagPlaceholder", "_keychainPlaceholder", "_maskPlaceholder"):
        ptr = t.get(k)
        pid2 = (ptr or {}).get("m_PathID")
        print(k, pid2, json.dumps(transform_chain(pid2), ensure_ascii=False))

    print("\n--- lod group")
    print(json.dumps(resolve_ptr(t.get("_lodGroup")), ensure_ascii=False))

    print("\n--- bag strap rig control")
    rig_ptr = t.get("_bagStrapRigControlView") or {}
    rig_pid = rig_ptr.get("m_PathID")
    if rig_pid in objs:
        rig = tree(rig_pid)
        print(json.dumps(rig, ensure_ascii=False, indent=1)[:30000])


if __name__ == "__main__":
    main()
