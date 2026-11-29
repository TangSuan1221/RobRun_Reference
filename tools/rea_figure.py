"""Compose annotated spec figure: bag front/side + keychain front."""
import os
import struct

from PIL import Image, ImageDraw, ImageFont

import UnityPy

UnityPy.config.FALLBACK_UNITY_VERSION = "6000.3.18f1"
AA = r"C:\game\steamapps\common\Rob Run\ROB RUN_Data\StreamingAssets\aa\StandaloneWindows64"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "out")
FONT = r"C:\Windows\Fonts\msyh.ttc"
FONTB = r"C:\Windows\Fonts\msyhbd.ttc"

BAG_BUNDLE = ("character-separeted_assets_assets_scriptableobjects_skincenter_customizercontent_"
              "characterbagsviewdescription_bag_12_type_1_paint_1.asset.bundle")
KEY_BUNDLE = "character-separeted_assets_customizercontent_characterkeychainsviewdescription.bundle"


def decode(obj, env):
    t = obj.read_typetree()
    vd = t["m_VertexData"]
    vcount = vd["m_VertexCount"]
    sd = t["m_StreamData"]
    cab = sd["path"].split("/")[1]
    blob = env.file.files[cab + ".resS"]
    blob = bytes(blob.read() if hasattr(blob, "read") else blob)
    stride = sd["size"] // vcount
    base = sd["offset"]
    verts = [struct.unpack_from("<fff", blob, base + i * stride) for i in range(vcount)]
    ib = bytes(t["m_IndexBuffer"])
    is16 = t.get("m_IndexFormat") == 0
    fmt = "<H" if is16 else "<I"
    isize = 2 if is16 else 4
    idx = [struct.unpack_from(fmt, ib, i * isize)[0] for i in range(len(ib) // isize)]
    sub = t["m_SubMeshes"][0]
    start = sub["firstByte"] // isize
    tris = [(idx[i], idx[i + 1], idx[i + 2]) for i in range(start, start + sub["indexCount"], 3)]
    return vcount, verts, tris


def panel(vcount, verts, tris, axes, title, color, dims, pivot, size=1000):
    ax, ay = axes
    pts = [(v[ax], v[ay]) for v in verts]
    tmin_u = min(p[0] for p in pts); tmax_u = max(p[0] for p in pts)
    tmin_v = min(p[1] for p in pts); tmax_v = max(p[1] for p in pts)
    min_u, max_u, min_v, max_v = tmin_u, tmax_u, tmin_v, tmax_v
    pad = 0.16 * max(max_u - min_u, max_v - min_v)
    min_u -= pad; max_u += pad; min_v -= pad; max_v += pad
    span = max(max_u - min_u, max_v - min_v)
    scale = (size - 160) / span
    cx = (min_u + max_u) / 2; cy = (min_v + max_v) / 2

    def to_px(p):
        return (size / 2 + (p[0] - cx) * scale, size / 2 - (p[1] - cy) * scale)

    img = Image.new("RGB", (size, size), (255, 255, 255))
    dr = ImageDraw.Draw(img)
    f_small = ImageFont.truetype(FONT, 24)
    f_title = ImageFont.truetype(FONTB, 30)

    u = min_u - (min_u % 0.1)
    while u <= max_u:
        x, _ = to_px((u, 0))
        dr.line([(x, 150), (x, size - 60)], fill=(238, 241, 245))
        u += 0.1
    v = min_v - (min_v % 0.1)
    while v <= max_v:
        _, y = to_px((0, v))
        dr.line([(60, y), (size - 50, y)], fill=(238, 241, 245))
        v += 0.1

    order = sorted(range(len(tris)), key=lambda i: sum(verts[j][2] for j in tris[i]) / 3)
    for i in order:
        a, b, c = tris[i]
        P = [to_px(pts[j]) for j in (a, b, c)]
        va, vb, vc = verts[a], verts[b], verts[c]
        n = ((vb[1] - va[1]) * (vc[2] - va[2]) - (vb[2] - va[2]) * (vc[1] - va[1]),
             (vb[2] - va[2]) * (vc[0] - va[0]) - (vb[0] - va[0]) * (vc[2] - va[2]),
             (vb[0] - va[0]) * (vc[1] - va[1]) - (vb[1] - va[1]) * (vc[0] - va[0]))
        ln = (n[0] ** 2 + n[1] ** 2 + n[2] ** 2) ** 0.5 or 1
        shade = 0.5 + 0.5 * abs(n[2] / ln)
        dr.polygon(P, fill=tuple(min(255, int(c * shade)) for c in color))

    ox, oy = to_px((0, 0))
    dr.line([(50, oy), (size - 40, oy)], fill=(210, 80, 80), width=1)
    dr.line([(ox, 140), (ox, size - 50)], fill=(70, 165, 90), width=1)
    dr.ellipse([ox - 7, oy - 7, ox + 7, oy + 7], outline=(20, 20, 20), width=3)
    dr.text((ox + 14, oy + 2), pivot, font=f_small, fill=(20, 20, 20))

    x0, y0 = to_px((min_u + pad * 0.35, max_v - pad * 0.35))
    x1, y1 = to_px((max_u - pad * 0.35, min_v + pad * 0.35))
    dr.rectangle([x0, y0, x1, y1], outline=(150, 150, 150))
    w_cm = (tmax_u - tmin_u) * 100
    h_cm = (tmax_v - tmin_v) * 100
    dr.text((40, 34), title, font=f_title, fill=(25, 25, 25))
    dr.text((40, 74), "{} verts / {} tris".format(vcount, len(tris)), font=f_small, fill=(110, 110, 110))
    dr.text((40, 106), dims[0].format(w_cm), font=f_small, fill=(60, 60, 60))
    dr.text((40, 136), dims[1].format(h_cm), font=f_small, fill=(60, 60, 60))
    return img


def main():
    items = [
        (BAG_BUNDLE, "bag12_lod0", "背包 bag12_lod0 · 正面 (X-Y)", (0, 1), (120, 170, 220),
         ("宽 {:.1f} cm", "高 {:.1f} cm"), "挂点/原点"),
        (BAG_BUNDLE, "bag12_lod0", "背包 bag12_lod0 · 侧面 (Z-Y)", (2, 1), (130, 165, 205),
         ("厚 {:.1f} cm", "高 {:.1f} cm"), "挂点/原点"),
        (KEY_BUNDLE, "BagCharm49_lod0", "挂饰 keychain_49 (Whistle) · 正面", (0, 1), (235, 175, 95),
         ("宽 {:.1f} cm", "高 {:.1f} cm"), "吊环顶点=原点"),
    ]
    panels = []
    for bundle, mesh_name, title, axes, color, dims, pivot in items:
        env = UnityPy.load(os.path.join(AA, bundle))
        for o in env.objects:
            if o.type.name == "Mesh" and o.read().m_Name == mesh_name:
                vcount, verts, tris = decode(o, env)
                panels.append(panel(vcount, verts, tris, axes, title, color, dims, pivot))
                break
    gap = 24
    W = sum(p.width for p in panels) + gap * (len(panels) + 1)
    H = max(p.height for p in panels) + gap * 2
    fig = Image.new("RGB", (W, H), (250, 250, 250))
    x = gap
    for p in panels:
        fig.paste(p, (x, gap))
        x += p.width + gap
    fig.save(os.path.join(OUT, "rea_bag_keychain_spec.png"))
    print("saved", fig.size)


if __name__ == "__main__":
    main()
