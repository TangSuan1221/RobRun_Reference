"""REA: extract all bag / keychain assets, materials, textures, LODs and attach data.

Outputs out/rea_bags.json, out/rea_keychains.json, out/rea_customizer_common.json
"""
import json
import os
import sys

import UnityPy

UnityPy.config.FALLBACK_UNITY_VERSION = "6000.3.18f1"
AA = r"C:\game\steamapps\common\Rob Run\ROB RUN_Data\StreamingAssets\aa\StandaloneWindows64"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "out")
SO_BUNDLE = "scriptableobjects_assets_all.bundle"
KEYCHAIN_BUNDLE = "character-separeted_assets_customizercontent_characterkeychainsviewdescription.bundle"

FORMAT = {
    1: "Alpha8", 2: "ARGB4444", 3: "RGB24", 4: "RGBA32", 5: "ARGB32", 7: "RGB565",
    10: "DXT1/BC1", 12: "DXT5/BC3", 25: "BC5", 27: "BC7", 47: "ASTC_4x4", 48: "ASTC_5x5",
    49: "ASTC_6x6", 50: "ASTC_8x8", 51: "ASTC_10x10", 52: "ASTC_12x12",
}


def r(v, n=5):
    return round(v, n) if isinstance(v, (int, float)) else v


def vec(v):
    return [r(v.get("x", 0)), r(v.get("y", 0)), r(v.get("z", 0))]


def load(bundle):
    return UnityPy.load(os.path.join(AA, bundle))


def obj_name(obj):
    try:
        return obj.read().m_Name
    except Exception:  # noqa: BLE001
        return ""


def mesh_stats(obj):
    t = obj.read_typetree()
    vd = t.get("m_VertexData") or {}
    aabb = t.get("m_LocalAABB") or {}
    ext = aabb.get("m_Extent") or {}
    cen = aabb.get("m_Center") or {}
    subs = t.get("m_SubMeshes") or []
    tris = sum(int(s.get("indexCount", 0)) for s in subs) // 3
    chans = [c for c in (vd.get("m_Channels") or []) if c.get("dimension")]
    return {
        "name": t.get("m_Name"),
        "path_id": obj.path_id,
        "verts": vd.get("m_VertexCount"),
        "tris": tris,
        "submeshes": len(subs),
        "bones": len(t.get("m_BindPose") or []),
        "bounds_size_m": [r(2 * ext.get("x", 0), 4), r(2 * ext.get("y", 0), 4), r(2 * ext.get("z", 0), 4)],
        "bounds_center": [r(cen.get("x", 0), 4), r(cen.get("y", 0), 4), r(cen.get("z", 0), 4)],
        "vertex_channels": len(chans),
        "index_format": t.get("m_IndexFormat"),
        "stream_bytes": (t.get("m_StreamData") or {}).get("size"),
    }


def tex_stats(obj):
    t = obj.read_typetree()
    fmt = t.get("m_TextureFormat")
    return {
        "name": t.get("m_Name"),
        "width": t.get("m_Width"),
        "height": t.get("m_Height"),
        "format": FORMAT.get(fmt, str(fmt)),
        "mips": t.get("m_MipCount"),
        "srgb": t.get("m_ColorSpace") == 1,
        "filter": (t.get("m_TextureSettings") or {}).get("m_FilterMode"),
        "aniso": (t.get("m_TextureSettings") or {}).get("m_Aniso"),
        "wrap": (t.get("m_TextureSettings") or {}).get("m_WrapU"),
        "bytes": t.get("m_CompleteImageSize"),
    }


def mat_stats(obj, env_by_pid):
    t = obj.read_typetree()
    props = t.get("m_SavedProperties") or {}
    texs = {}
    for key, val in (props.get("m_TexEnvs") or []):
        val = val or {}
        holder = val.get("second") if "second" in val else val
        tex = (holder or {}).get("m_Texture") or {}
        pid = tex.get("m_PathID")
        texs[key] = env_by_pid.get(pid) if pid else None
    floats = {k: r(v, 4) for k, v in (props.get("m_Floats") or [])}
    return {
        "name": t.get("m_Name"),
        "shader": (t.get("m_Shader") or {}).get("m_PathID"),
        "keywords": t.get("m_ValidKeywords"),
        "render_queue": t.get("m_CustomRenderQueue"),
        "textures": texs,
        "floats": floats,
    }


def scan_bundle(bundle):
    env = load(bundle)
    meshes, textures, materials, monos = {}, {}, {}, []
    for obj in env.objects:
        kind = obj.type.name
        try:
            if kind == "Mesh":
                meshes[obj.path_id] = mesh_stats(obj)
            elif kind == "Texture2D":
                textures[obj.path_id] = tex_stats(obj)
            elif kind == "Material":
                materials[obj.path_id] = (obj, None)
            elif kind == "MonoBehaviour":
                t = obj.read_typetree()
                monos.append((obj.path_id, t))
        except Exception:  # noqa: BLE001
            continue
    # resolve material texture names
    env_by_pid = {pid: textures[pid]["name"] for pid in textures}
    mats = {pid: mat_stats(obj, env_by_pid) for pid, (obj, _) in materials.items()}
    return {"bundle": bundle, "size": os.path.getsize(os.path.join(AA, bundle)),
            "meshes": meshes, "textures": textures, "materials": mats, "monos": monos}


def resolve_loc(key_id, keymap, loc):
    key = keymap.get(str(key_id))
    if key is None:
        return None, None, None
    return key, loc.get(key), loc.get(key + "_description")


def main():
    keymap = json.load(open(os.path.join(OUT, "loc_keymap.json"), encoding="utf-8"))
    loc = json.load(open(os.path.join(OUT, "loc_en.json"), encoding="utf-8"))

    so = load(SO_BUNDLE)
    bags_raw, keys_raw = [], []
    for obj in so.objects:
        if obj.type.name != "MonoBehaviour":
            continue
        try:
            t = obj.read_typetree()
        except Exception:  # noqa: BLE001
            continue
        name = t.get("m_Name")
        if name == "CharacterBagsViewDescription":
            bags_raw = t.get("<List>k__BackingField") or []
        elif name == "CharacterKeychainsViewDescription":
            keys_raw = t.get("<List>k__BackingField") or []
    print("bags in view list", len(bags_raw), "keychains", len(keys_raw))

    bag_records = []
    for item in bags_raw:
        ident = (item.get("<Identified>k__BackingField") or {}).get("_id")
        if not ident:
            continue
        key, text, desc = resolve_loc(((item.get("<Name>k__BackingField") or {}).get("m_TableEntryReference") or {}).get("m_KeyId"), keymap, loc)
        bag_records.append({
            "id": ident,
            "name": text,
            "loc_key": key,
            "loc_desc": desc,
            "rarity": item.get("<Rare>k__BackingField"),
            "strap_bone_id": item.get("<StrapBoneId>k__BackingField"),
            "bag_position_offset": vec(item.get("<BagPositionOffset>k__BackingField") or {}),
            "bag_euler_angles": vec(item.get("<BagEulerAngles>k__BackingField") or {}),
            "keychain_position_offset": vec(item.get("<KeychainPositionOffset>k__BackingField") or {}),
            "content_guid": (item.get("_content") or {}).get("m_AssetGUID"),
            "icon_male_guid": (item.get("_iconBagMale") or {}).get("m_AssetGUID"),
            "icon_female_guid": (item.get("_iconBagFemale") or {}).get("m_AssetGUID"),
        })

    key_records = []
    for item in keys_raw:
        ident = (item.get("<Identified>k__BackingField") or {}).get("_id")
        if not ident:
            continue
        key, text, desc = resolve_loc(((item.get("<Name>k__BackingField") or {}).get("m_TableEntryReference") or {}).get("m_KeyId"), keymap, loc)
        key_records.append({
            "id": ident,
            "name": text,
            "loc_key": key,
            "loc_desc": desc,
            "rarity": item.get("<Rare>k__BackingField"),
            "empty": bool(item.get("<Empty>k__BackingField")),
            "content_guid": (item.get("_content") or {}).get("m_AssetGUID"),
            "icon_guid": (item.get("_icon") or {}).get("m_AssetGUID"),
        })

    # index all bag bundles
    bag_bundles = sorted(
        b for b in os.listdir(AA)
        if b.startswith("character-separeted_assets") and "characterbagsviewdescription" in b
    )
    print("bag bundles", len(bag_bundles))
    bag_content = {}
    for b in bag_bundles:
        info = scan_bundle(b)
        for pid, t in info["monos"]:
            if "BagMaterial" in t and "Lods" in t:
                content_name = t.get("m_Name")
                lods = []
                for ptr in t.get("Lods") or []:
                    mp = (ptr or {}).get("m_PathID")
                    if mp in info["meshes"]:
                        lods.append(info["meshes"][mp])
                bag_content[content_name] = {
                    "bundle": b,
                    "bundle_size": info["size"],
                    "bag_material": info["materials"].get((t.get("BagMaterial") or {}).get("m_PathID")),
                    "strap_material": info["materials"].get((t.get("StrapMaterial") or {}).get("m_PathID")),
                    "lods": lods,
                    "textures": list(info["textures"].values()),
                }
    print("bag contents", len(bag_content))

    for rec in bag_records:
        rec["content"] = bag_content.get(rec["id"])
        if rec["content"]:
            rec["bundle"] = rec["content"]["bundle"]
            rec["bundle_size"] = rec["content"]["bundle_size"]
    json.dump(bag_records, open(os.path.join(OUT, "rea_bags.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

    # keychains: single bundle
    kinfo = scan_bundle(KEYCHAIN_BUNDLE)
    kcontent, common = {}, None
    for pid, t in kinfo["monos"]:
        if "RingMeshes" in t and "ChainMeshes" in t:
            common = {
                "name": t.get("m_Name"),
                "ring": [kinfo["meshes"].get((p or {}).get("m_PathID")) for p in (t.get("RingMeshes") or [])],
                "chain": [kinfo["meshes"].get((p or {}).get("m_PathID")) for p in (t.get("ChainMeshes") or [])],
            }
        elif "Materials" in t and "Lods" in t and "ChainMaterial" in t:
            lods = []
            for ptr in t.get("Lods") or []:
                mp = (ptr or {}).get("m_PathID")
                if mp in kinfo["meshes"]:
                    lods.append(kinfo["meshes"][mp])
            mats = []
            for ptr in t.get("Materials") or []:
                m = kinfo["materials"].get((ptr or {}).get("m_PathID"))
                if m:
                    mats.append(m)
            kcontent[t.get("m_Name")] = {
                "bundle": KEYCHAIN_BUNDLE,
                "bundle_size": kinfo["size"],
                "materials": mats,
                "chain_material": kinfo["materials"].get((t.get("ChainMaterial") or {}).get("m_PathID")),
                "lods": lods,
            }
    print("keychain contents", len(kcontent), "common", bool(common))
    for rec in key_records:
        rec["content"] = kcontent.get(rec["id"])
        rec["bundle_size"] = kinfo["size"]
    json.dump(key_records, open(os.path.join(OUT, "rea_keychains.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump({"common": common,
               "textures": list(kinfo["textures"].values()),
               "materials": list(kinfo["materials"].values())},
              open(os.path.join(OUT, "rea_customizer_common.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

    # console summary
    for rec in bag_records:
        c = rec["content"]
        print(f"{rec['id']:24s} {str(rec['name'])[:20]:20s} strap={rec['strap_bone_id']} "
              f"off={rec['bag_position_offset']} euler={rec['bag_euler_angles']} "
              f"lods={[ (l['verts'], l['tris']) for l in (c or {}).get('lods', []) ]}")


if __name__ == "__main__":
    main()
