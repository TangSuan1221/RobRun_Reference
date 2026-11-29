"""Render orthographic silhouettes of bag/keychain meshes with pivot + dimensions."""
import os
import struct

from PIL import Image, ImageDraw, ImageFont

import UnityPy

UnityPy.config.FALLBACK_UNITY_VERSION = "6000.3.18f1"
AA = r"C:\game\steamapps\common\Rob Run\ROB RUN_Data\StreamingAssets\aa\StandaloneWindows64"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "out")


def decode(obj, env):
    t = obj.read_typetree()
    vd = t["m_VertexData"]
    vcount = vd["m_VertexCount"]
    sd = t["m_StreamData"]
    cab = sd["path"].split("/")[1]  # archive:/CAB-xxx/CAB-xxx.resS
    blob = env.file.files[cab + ".resS"].read() if hasattr(env.file.files[cab + ".resS"], "read") else env.file.files[cab + ".resS"]
    blob = bytes(blob)
    stride = sd["size"] // vcount
    base = sd["offset"]
    verts = [struct.unpack_from("<fff", blob, base + i * stride) for i in range(vcount)]
    ib = bytes(t["m_IndexBuffer"])
    fmt = "<H" if t.get("m_IndexFormat") == 0 else "<I"
    isize = 2 if t.get("m_IndexFormat") == 0 else 4
    idx = [struct.unpack_from(fmt, ib, i * isize)[0] for i in range(len(ib) // isize)]
    sub = t["m_SubMeshes"][0]
    start = sub["firstByte"] // isize
    tris = [(idx[i], idx[i + 1], idx[i + 2]) for i in range(start, start + sub["indexCount"], 3)]
    return t["m_Name"], verts, tris


def render(verts, tris, axes, path, size=900, title="", color=(120, 170, 220)):
    ax, ay = axes  # indices into xyz
    pts2 = [(v[ax], v[ay]) for v in verts]
    min_u = min(p[0] for p in pts2); max_u = max(p[0] for p in pts2)
    min_v = min(p[1] for p in pts2); max_v = max(p[1] for p in pts2)
    pad = 0.12 * max(max_u - min_u, max_v - min_v)
    min_u -= pad; max_u += pad; min_v -= pad; max_v += pad
    span = max(max_u - min_u, max_v - min_v)
    scale = (size - 80) / span
    cx = (min_u + max_u) / 2; cy = (min_v + max_v) / 2

    def to_px(p):
        return (size / 2 + (p[0] - cx) * scale, size / 2 - (p[1] - cy) * scale)

    img = Image.new("RGB", (size, size), (255, 255, 255))
    dr = ImageDraw.Draw(img)
    # grid 10 cm
    step = 0.1
    u = min_u - (min_u % step)
    while u <= max_u:
        x, _ = to_px((u, 0)); dr.line([(x, 40), (x, size - 40)], fill=(235, 238, 242))
        u += step
    v = min_v - (min_v % step)
    while v <= max_v:
        _, y = to_px((0, v)); dr.line([(40, y), (size - 40, y)], fill=(235, 238, 242))
        v += step
    # depth sort by third axis
    order = sorted(range(len(tris)), key=lambda i: sum(verts[j][2] for j in tris[i]) / 3)
    # light direction for simple shading
    for i in order:
        a, b, c = tris[i]
        P = [to_px(pts2[j]) for j in (a, b, c)]
        va = verts[a]; vb = verts[b]; vc = verts[c]
        n = ((vb[1] - va[1]) * (vc[2] - va[2]) - (vb[2] - va[2]) * (vc[1] - va[1]),
             (vb[2] - va[2]) * (vc[0] - va[0]) - (vb[0] - va[0]) * (vc[2] - va[2]),
             (vb[0] - va[0]) * (vc[1] - va[1]) - (vb[1] - va[1]) * (vc[0] - va[0]))
        ln = (n[0] ** 2 + n[1] ** 2 + n[2] ** 2) ** 0.5 or 1
        shade = 0.55 + 0.45 * abs(n[2] / ln)
        col = tuple(min(255, int(c * shade)) for c in color)
        dr.polygon(P, fill=col)
    # axes through origin
    ox, oy = to_px((0, 0))
    dr.line([(40, oy), (size - 40, oy)], fill=(200, 60, 60), width=1)
    dr.line([(ox, 40), (ox, size - 40)], fill=(60, 160, 60), width=1)
    dr.ellipse([ox - 4, oy - 4, ox + 4, oy + 4], fill=(20, 20, 20))
    dr.text((50, 12), title, fill=(30, 30, 30))
    img.save(path)


def main():
    items = [
        ("bag12_lod0", "character-separeted_assets_assets_scriptableobjects_skincenter_customizercontent_characterbagsviewdescription_bag_12_type_1_paint_1.asset.bundle", "bag12_lod0"),
        ("BagCharm49_lod0", "character-separeted_assets_customizercontent_characterkeychainsviewdescription.bundle", "BagCharm49_lod0"),
    ]
    for out_name, bundle, mesh_name in items:
        env = UnityPy.load(os.path.join(AA, bundle))
        for o in env.objects:
            if o.type.name == "Mesh" and o.read().m_Name == mesh_name:
                name, verts, tris = decode(o, env)
                print(name, len(verts), len(tris))
                render(verts, tris, (0, 1), os.path.join(OUT, out_name + "_XY.png"), title=f"{name}  X-Y (width x height)")
                render(verts, tris, (2, 1), os.path.join(OUT, out_name + "_ZY.png"), title=f"{name}  Z-Y (depth x height)")
                break


if __name__ == "__main__":
    main()

