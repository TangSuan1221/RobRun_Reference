"""REA: dump mesh/material/texture/sprite details for one bundle (compact)."""
import json
import os
import struct
import sys

import UnityPy

UnityPy.config.FALLBACK_UNITY_VERSION = "6000.3.18f1"
AA = r"C:\game\steamapps\common\Rob Run\ROB RUN_Data\StreamingAssets\aa\StandaloneWindows64"


def short(v, n=400):
    s = json.dumps(v, ensure_ascii=False)
    return s if len(s) <= n else s[:n] + "..."


def mesh_info(obj):
    t = obj.read_typetree()
    out = {"name": t.get("m_Name"), "keys": list(t.keys())}
    vd = t.get("m_VertexData") or {}
    out["vertexCount"] = vd.get("m_VertexCount")
    out["channels"] = [(c.get("stream"), c.get("offset"), c.get("format"), c.get("dimension")) for c in (vd.get("m_Channels") or [])]
    comp = t.get("m_CompressedMesh") or {}
    out["compressed"] = {k: (v if not isinstance(v, dict) else {kk: vv for kk, vv in v.items() if kk != "m_Data"}) for k, v in comp.items()}
    out["aabb"] = t.get("m_LocalAABB")
    out["compression"] = t.get("m_MeshCompression")
    out["submeshes"] = t.get("m_SubMeshes")
    out["bones"] = t.get("m_BoneNames")
    out["bindpose_count"] = len(t.get("m_BindPose") or [])
    out["indexBufferBytes"] = len(t.get("m_IndexBuffer") or [])
    out["stream"] = t.get("m_StreamData")
    out["isReadable"] = t.get("m_IsReadable")
    return out


def material_info(obj):
    t = obj.read_typetree()
    out = {"name": t.get("m_Name"), "shader": t.get("m_Shader"), "keywords": t.get("m_ValidKeywords"), "invalid": t.get("m_InvalidKeywords"), "queue": t.get("m_CustomRenderQueue")}
    saved = t.get("m_SavedProperties") or {}
    texs = []
    for k, v in (saved.get("m_TexEnvs") or []):
        texs.append([k, (v.get("second") or {}).get("m_Texture"), (v.get("second") or {}).get("m_Scale"), (v.get("second") or {}).get("m_Offset")])
    out["texEnvs"] = texs
    out["floats"] = [[k, v] for k, v in (saved.get("m_Floats") or [])]
    out["colors"] = [[k, v] for k, v in (saved.get("m_Colors") or [])]
    out["ints"] = [[k, v] for k, v in (saved.get("m_Ints") or [])]
    return out


def tex_info(obj):
    t = obj.read_typetree()
    return {k: t.get(k) for k in ("m_Name", "m_Width", "m_Height", "m_CompleteImageSize", "m_MipCount", "m_TextureFormat", "m_IsReadable", "m_ColorSpace", "m_StreamData", "m_MipMap", "m_IsAlphaChannelOptional", "m_TextureSettings")}


def main():
    bundle = sys.argv[1]
    path = bundle if os.path.isabs(bundle) else os.path.join(AA, bundle)
    env = UnityPy.load(path)
    for obj in env.objects:
        kind = obj.type.name
        if kind not in ("Mesh", "Material", "Texture2D", "Sprite", "MonoBehaviour"):
            continue
        data = None
        try:
            data = obj.read()
            name = getattr(data, "m_Name", "")
        except Exception:  # noqa: BLE001
            name = ""
        print(f"\n### {kind} {obj.path_id} {name}")
        try:
            if kind == "Mesh":
                print(short(mesh_info(obj), 2500))
            elif kind == "Material":
                print(short(material_info(obj), 2500))
            elif kind == "Texture2D":
                print(short(tex_info(obj), 1200))
            elif kind == "Sprite":
                print(short(tex_info(obj), 1200))
        except Exception as exc:  # noqa: BLE001
            print("ERR", exc)


if __name__ == "__main__":
    main()
