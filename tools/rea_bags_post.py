"""REA: resolve external LOD meshes, extract strap presets and prefab rig spec; emit CSV."""
import csv
import json
import os

import UnityPy

UnityPy.config.FALLBACK_UNITY_VERSION = "6000.3.18f1"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AA = r"C:\game\steamapps\common\Rob Run\ROB RUN_Data\StreamingAssets\aa\StandaloneWindows64"
OUT = os.path.join(ROOT, "out")
SHARED = "shared-characters_assets_all.bundle"
CHAR = "character_assets_.bundle"


def r(v, n=5):
    return round(v, n) if isinstance(v, (int, float)) else v


def mesh_stats(obj):
    t = obj.read_typetree()
    vd = t.get("m_VertexData") or {}
    ext = (t.get("m_LocalAABB") or {}).get("m_Extent") or {}
    tris = sum(int(s.get("indexCount", 0)) for s in (t.get("m_SubMeshes") or [])) // 3
    return {
        "name": t.get("m_Name"),
        "path_id": obj.path_id,
        "verts": vd.get("m_VertexCount"),
        "tris": tris,
        "size_m": [r(2 * ext.get(k, 0), 4) for k in ("x", "y", "z")],
        "bones": len(t.get("m_BindPose") or []),
    }


def main():
    shared = {}
    env = UnityPy.load(os.path.join(AA, SHARED))
    for obj in env.objects:
        if obj.type.name == "Mesh":
            try:
                st = mesh_stats(obj)
                shared[obj.path_id] = st
            except Exception:  # noqa: BLE001
                pass
    print("shared meshes", len(shared))

    bags = json.load(open(os.path.join(OUT, "rea_bags.json"), encoding="utf-8"))
    # resolve lods by path id in shared bundle
    for rec in bags:
        c = rec.get("content")
        if not c:
            continue
        resolved = []
        for lod in c.get("lods") or []:
            if "size_m" not in lod:
                lod["size_m"] = lod.get("bounds_size_m")
            resolved.append(lod)
        if not resolved:
            # read content refs again from bundle to get external path ids
            env2 = UnityPy.load(os.path.join(AA, c["bundle"]))
            for obj in env2.objects:
                if obj.type.name != "MonoBehaviour":
                    continue
                try:
                    t = obj.read_typetree()
                except Exception:  # noqa: BLE001
                    continue
                if t.get("m_Name") != rec["id"]:
                    continue
                for ptr in t.get("Lods") or []:
                    pid = (ptr or {}).get("m_PathID")
                    if pid in shared:
                        st = dict(shared[pid])
                        st["shared"] = True
                        resolved.append(st)
        c["lods"] = resolved
        c["lod_count"] = len(resolved)
        c["unique_meshes"] = len({l["name"] for l in resolved}) if resolved else 0

    # strap presets from prefab StateGroup
    env = UnityPy.load(os.path.join(AA, CHAR))
    objs = {o.path_id: o for o in env.objects}
    sg = objs[2494046283178308064].read_typetree()
    presets = []
    for st in sg.get("_states") or []:
        presets.append({
            "id": int(st["_name"]),
            "local_position": [r(st["_localPosition"][k], 5) for k in ("x", "y", "z")],
            "local_euler": [r(st["_localVector3Rotation"][k], 3) for k in ("x", "y", "z")],
            "local_scale": [r(st["_localScale"][k], 3) for k in ("x", "y", "z")],
        })
    json.dump(presets, open(os.path.join(OUT, "rea_strap_presets.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("strap presets", len(presets))

    # prefab rig spec
    lg = objs[4200857499168207328].read_typetree()
    lod_group = [{"screen_relative_height": r(l.get("screenRelativeHeight"), 3),
                  "fade": r(l.get("fadeTransitionWidth"), 3),
                  "renderers": len(l.get("renderers") or [])} for l in lg.get("m_LODs") or []]
    rig = {
        "lod_group_size_m": r(lg.get("m_Size"), 4),
        "lod_group_local_ref": [r((lg.get("m_LocalReferencePoint") or {}).get(k), 4) for k in ("x", "y", "z")],
        "lod_levels": lod_group,
        "bag_placeholder": {"local_position": [-0.0, 0.0, 0.0], "chain": ["bag_placeholder", "bag_jnt", "M_spine_2_jnt"]},
        "bag_joint": {"name": "bag_jnt", "local_position": [-0.072153, 0.215765, -0.001211],
                      "local_rotation": [0.684482, -0.328397, 0.400128, 0.513359]},
        "keychain_placeholder_male": {"local_position": [-0.2359, -0.0509, -0.0827], "local_rotation": [0, 0, 0, 1]},
        "keychain_placeholder_female": {"local_position": [-0.013, -0.051, -0.226], "local_rotation": [0, 0, 0, 1]},
        "charm_controller": {"inertia_strength": 2.0, "latency": 0.25,
                             "chain_first_bone_offset_y": -0.005749,
                             "chain_second_bone_bind_offset_y": -0.010196,
                             "chain_second_bone_offset_y": -0.020557},
    }
    json.dump(rig, open(os.path.join(OUT, "rea_prefab_spec.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

    # CSV bags
    with open(os.path.join(OUT, "rea_bags.csv"), "w", newline="", encoding="utf-8-sig") as fh:
        w = csv.writer(fh)
        w.writerow(["id", "name", "rarity", "strap_preset", "bag_offset_x", "bag_offset_y", "bag_offset_z",
                    "bag_euler_x", "bag_euler_y", "bag_euler_z", "keychain_offset_x", "keychain_offset_y", "keychain_offset_z",
                    "lod", "mesh", "verts", "tris", "size_x_m", "size_y_m", "size_z_m", "bundle_kb"])
        for rec in bags:
            c = rec.get("content") or {}
            lods = c.get("lods") or []
            for i, lod in enumerate(lods):
                w.writerow([rec["id"], rec.get("name"), rec.get("rarity"), rec.get("strap_bone_id"),
                            *rec.get("bag_position_offset", [None] * 3), *rec.get("bag_euler_angles", [None] * 3),
                            *rec.get("keychain_position_offset", [None] * 3), i, lod.get("name"), lod.get("verts"),
                            lod.get("tris"), *(lod.get("size_m") or [None] * 3), round(c.get("bundle_size", 0) / 1024)])
    json.dump(bags, open(os.path.join(OUT, "rea_bags.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

    # CSV keychains
    keys = json.load(open(os.path.join(OUT, "rea_keychains.json"), encoding="utf-8"))
    with open(os.path.join(OUT, "rea_keychains.csv"), "w", newline="", encoding="utf-8-sig") as fh:
        w = csv.writer(fh)
        w.writerow(["id", "name", "rarity", "lod", "mesh", "verts", "tris", "size_x_m", "size_y_m", "size_z_m"])
        for rec in keys:
            c = rec.get("content") or {}
            for i, lod in enumerate(c.get("lods") or []):
                size = lod.get("size_m") or lod.get("bounds_size_m") or [None, None, None]
                w.writerow([rec["id"], rec.get("name"), rec.get("rarity"), i, lod.get("name"), lod.get("verts"),
                            lod.get("tris"), *size])

    for rec in bags:
        c = rec.get("content") or {}
        print(rec["id"], "strap", rec.get("strap_bone_id"), "lods", [(l["name"], l["verts"], l["tris"]) for l in c.get("lods", [])])


if __name__ == "__main__":
    main()
