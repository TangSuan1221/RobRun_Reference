"""Decode raw vertex/index data from Unity Mesh typetree (non-readable meshes)."""
import os
import struct

import UnityPy

UnityPy.config.FALLBACK_UNITY_VERSION = "6000.3.18f1"
AA = r"C:\game\steamapps\common\Rob Run\ROB RUN_Data\StreamingAssets\aa\StandaloneWindows64"


def decode(obj):
    t = obj.read_typetree()
    vd = t["m_VertexData"]
    vcount = vd["m_VertexCount"]
    data = bytes(vd["m_Data"])
    stride = len(data) // vcount
    verts = [struct.unpack_from("<fff", data, i * stride) for i in range(vcount)]
    ib = bytes(t["m_IndexBuffer"])
    fmt = "<H" if t.get("m_IndexFormat") == 0 else "<I"
    isize = 2 if t.get("m_IndexFormat") == 0 else 4
    idx = [struct.unpack_from(fmt, ib, i * isize)[0] for i in range(len(ib) // isize)]
    sub = t["m_SubMeshes"][0]
    tris = []
    start = sub["firstByte"] // isize
    for i in range(start, start + sub["indexCount"], 3):
        tris.append((idx[i], idx[i + 1], idx[i + 2]))
    return {"name": t["m_Name"], "verts": verts, "tris": tris, "stride": stride, "sub": sub}


if __name__ == "__main__":
    p = os.path.join(AA, "character-separeted_assets_assets_scriptableobjects_skincenter_customizercontent_characterbagsviewdescription_bag_12_type_1_paint_1.asset.bundle")
    env = UnityPy.load(p)
    for o in env.objects:
        if o.type.name == "Mesh" and o.read().m_Name == "bag12_lod2":
            d = decode(o)
            xs = [v[0] for v in d["verts"]]; ys = [v[1] for v in d["verts"]]; zs = [v[2] for v in d["verts"]]
            print(d["name"], "v", len(d["verts"]), "t", len(d["tris"]), "stride", d["stride"])
            print("x", min(xs), max(xs), "y", min(ys), max(ys), "z", min(zs), max(zs))
            print("first verts", d["verts"][:3])
            break
