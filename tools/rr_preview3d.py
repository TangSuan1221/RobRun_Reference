"""GLB -> PNG 软件渲染预览（无 GPU 依赖，纯 PIL painter's algorithm）。

用途：不打开浏览器就能肉眼核验提取出来的几何与贴图是否正确；
同时为资产清单页生成缩略图。

渲染策略：两遍。第一遍收齐顶点求包围盒 → 定正交相机与缩放；
第二遍按「屏幕空间面积」对大三角形做重心细分再取贴图色（否则一面墙只有一个颜色）。

用法:
  python tools/rr_preview3d.py --dir out/3d --out out/3d/preview --size 480x360
  python tools/rr_preview3d.py --dir out/3d --only GardenBed,Home0
"""
from __future__ import annotations

import argparse
import io
import json
import math
import os
import re
import struct
import time

from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)


# ------------------------------------------------------------------ GLB reader
def read_glb(path):
    with open(path, "rb") as fh:
        data = fh.read()
    magic, ver, total = struct.unpack_from("<III", data, 0)
    assert magic == 0x46546C67, "not a GLB"
    off, js, binchunk = 12, None, b""
    while off < total:
        clen, ctype = struct.unpack_from("<II", data, off)
        payload = data[off + 8: off + 8 + clen]
        if ctype == 0x4E4F534A:
            js = json.loads(payload.decode("utf-8"))
        elif ctype == 0x004E4942:
            binchunk = payload
        off += 8 + clen
    return js, binchunk


COMP = {5120: ("b", 1), 5121: ("B", 1), 5122: ("h", 2), 5123: ("H", 2), 5125: ("I", 4), 5126: ("f", 4)}
NCOMP = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4}


def read_accessor(js, binchunk, idx):
    a = js["accessors"][idx]
    bv = js["bufferViews"][a["bufferView"]]
    fmt, size = COMP[a["componentType"]]
    n = NCOMP[a["type"]]
    start = bv.get("byteOffset", 0) + a.get("byteOffset", 0)
    stride = bv.get("byteStride") or (size * n)
    unpack = struct.Struct("<" + fmt * n).unpack_from
    if stride == size * n:
        return [unpack(binchunk, start + i * stride) if n > 1 else unpack(binchunk, start + i * stride)[0]
                for i in range(a["count"])]
    return [unpack(binchunk, start + i * stride) for i in range(a["count"])]


def load_images(js, binchunk):
    imgs = []
    for im in js.get("images", []):
        bv = js["bufferViews"][im["bufferView"]]
        off = bv.get("byteOffset", 0)
        raw = binchunk[off: off + bv["byteLength"]]
        try:
            imgs.append(Image.open(io.BytesIO(raw)).convert("RGBA"))
        except Exception:
            imgs.append(None)
    return imgs


# ------------------------------------------------------------------ math
def norm(v):
    l = math.sqrt(v[0] * v[0] + v[1] * v[1] + v[2] * v[2]) or 1.0
    return (v[0] / l, v[1] / l, v[2] / l)


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def render(path, W=480, H=360, yaw=38.0, pitch=27.0, bg=(22, 24, 28, 255), ground=True):
    js, binchunk = read_glb(path)
    imgs = load_images(js, binchunk)
    mats = js.get("materials", [])
    prims = js["meshes"][0]["primitives"]

    ya, pa = math.radians(yaw), math.radians(pitch)
    fwd = norm((-math.sin(ya) * math.cos(pa), -math.sin(pa), -math.cos(ya) * math.cos(pa)))
    right = norm(cross(fwd, (0.0, 1.0, 0.0)))   # 右手系：right = fwd × up
    up = norm(cross(right, fwd))
    light = norm((0.42, 0.84, 0.36))

    # ---- pass 1: bbox
    gx0 = gy0 = gz0 = 1e30
    gx1 = gy1 = gz1 = -1e30
    for prim in prims:
        for p in read_accessor(js, binchunk, prim["attributes"]["POSITION"]):
            if p[0] < gx0: gx0 = p[0]
            if p[1] < gy0: gy0 = p[1]
            if p[2] < gz0: gz0 = p[2]
            if p[0] > gx1: gx1 = p[0]
            if p[1] > gy1: gy1 = p[1]
            if p[2] > gz1: gz1 = p[2]
    if gx0 > gx1:
        return None
    center = ((gx0 + gx1) / 2, (gy0 + gy1) / 2, (gz0 + gz1) / 2)
    corners = [(x, y, z) for x in (gx0, gx1) for y in (gy0, gy1) for z in (gz0, gz1)]
    rx = [dot(right, (c[0] - center[0], c[1] - center[1], c[2] - center[2])) for c in corners]
    ry = [dot(up, (c[0] - center[0], c[1] - center[1], c[2] - center[2])) for c in corners]
    span = max(max(rx) - min(rx), (max(ry) - min(ry)) * W / H) or 1.0
    scale = span * 1.10
    mx = (max(rx) + min(rx)) / 2
    my = (max(ry) + min(ry)) / 2
    px_per_unit = W / scale

    def project(p):
        d = (p[0] - center[0], p[1] - center[1], p[2] - center[2])
        return (dot(right, d) - mx) * px_per_unit + W / 2, -(dot(up, d) - my) * px_per_unit + H / 2

    tris = []

    def emit(p0, p1, p2, uv0, uv1, uv2, lam, base, tex, cutoff=None):
        s0, s1, s2 = project(p0), project(p1), project(p2)
        cx = (p0[0] + p1[0] + p2[0]) / 3.0
        cy = (p0[1] + p1[1] + p2[1]) / 3.0
        cz = (p0[2] + p1[2] + p2[2]) / 3.0
        depth = dot(fwd, (cx, cy, cz))
        col = [base[0], base[1], base[2]]
        if tex is not None and uv0 is not None:
            try:
                u = (uv0[0] + uv1[0] + uv2[0]) / 3.0
                v = (uv0[1] + uv1[1] + uv2[1]) / 3.0
                tw, th = tex.size
                px = int((u % 1.0) * (tw - 1))
                py = int((1.0 - (v % 1.0)) * (th - 1))
                tc = tex.getpixel((max(0, min(tw - 1, px)), max(0, min(th - 1, py))))
                if cutoff is not None and len(tc) > 3 and tc[3] / 255.0 < cutoff:
                    return      # Alpha 裁剪：与实机一致地丢弃
                col = [ti / 255.0 for ti in tc[:3]]
            except Exception:
                pass
        tris.append((depth, (s0, s1, s2), (int(min(255, col[0] * lam * 255)),
                                            int(min(255, col[1] * lam * 255)),
                                            int(min(255, col[2] * lam * 255)), 255)))

    def area2(s0, s1, s2):
        return abs((s1[0] - s0[0]) * (s2[1] - s0[1]) - (s2[0] - s0[0]) * (s1[1] - s0[1])) * 0.5

    def subdiv(p0, p1, p2, uv0, uv1, uv2, lam, base, tex, cutoff=None, depth=0):
        if depth >= 4 or area2(project(p0), project(p1), project(p2)) < 120:
            emit(p0, p1, p2, uv0, uv1, uv2, lam, base, tex, cutoff)
            return
        m01 = ((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2, (p0[2] + p1[2]) / 2)
        m12 = ((p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2, (p1[2] + p2[2]) / 2)
        m20 = ((p2[0] + p0[0]) / 2, (p2[1] + p0[1]) / 2, (p2[2] + p0[2]) / 2)
        u01 = ((uv0[0] + uv1[0]) / 2, (uv0[1] + uv1[1]) / 2) if uv0 else None
        u12 = ((uv1[0] + uv2[0]) / 2, (uv1[1] + uv2[1]) / 2) if uv0 else None
        u20 = ((uv2[0] + uv0[0]) / 2, (uv2[1] + uv0[1]) / 2) if uv0 else None
        subdiv(p0, m01, m20, uv0, u01, u20, lam, base, tex, cutoff, depth + 1)
        subdiv(m01, p1, m12, u01, uv1, u12, lam, base, tex, cutoff, depth + 1)
        subdiv(m20, m12, p2, u20, u12, uv2, lam, base, tex, cutoff, depth + 1)
        subdiv(m01, m12, m20, u01, u12, u20, lam, base, tex, cutoff, depth + 1)

    # ---- pass 2
    RE_VFX = re.compile(r"(^|[_\s])vfx|lightcone|light_?volume|volumetric|_proxy|decal|terrain_?blend", re.I)
    RE_TRANS = re.compile(r"transparent|_glass|window|reflectivefoil", re.I)
    for prim in prims:
        pos = read_accessor(js, binchunk, prim["attributes"]["POSITION"])
        uvs = read_accessor(js, binchunk, prim["attributes"]["TEXCOORD_0"]) if "TEXCOORD_0" in prim["attributes"] else None
        idx = read_accessor(js, binchunk, prim["indices"])
        m = mats[prim.get("material", 0)] if mats else {}
        mname = m.get("name", "") or ""
        if RE_VFX.search(mname):
            continue          # 与页面一致：VFX/体积网格不参与渲染
        cutoff = m.get("alphaCutoff", 0.5) if m.get("alphaMode") == "MASK" else None
        pbr = m.get("pbrMetallicRoughness", {})
        base = pbr.get("baseColorFactor", [1, 1, 1, 1])
        tex = None
        if "baseColorTexture" in pbr:
            ti = pbr["baseColorTexture"].get("index", 0)
            src = js["textures"][ti]["source"]
            tex = imgs[src] if src < len(imgs) else None
        for k in range(0, len(idx), 3):
            i0, i1, i2 = idx[k], idx[k + 1], idx[k + 2]
            p0, p1, p2 = pos[i0], pos[i1], pos[i2]
            n = norm(cross((p1[0] - p0[0], p1[1] - p0[1], p1[2] - p0[2]),
                           (p2[0] - p0[0], p2[1] - p0[1], p2[2] - p0[2])))
            if dot(n, fwd) > -0.02:
                continue
            lam = 0.36 + 0.64 * max(0.0, dot(n, light))
            if dot(n, light) < 0:
                lam = 0.36 + 0.20 * max(0.0, dot((-n[0], -n[1], -n[2]), light))
            subdiv(p0, p1, p2,
                   uvs[i0] if uvs else None, uvs[i1] if uvs else None, uvs[i2] if uvs else None,
                   lam, base, tex, cutoff)

    img = Image.new("RGBA", (W, H), bg)
    d = ImageDraw.Draw(img)
    if ground:
        gy = project((center[0], gy0, center[2]))[1]
        d.rectangle([0, gy, W, H], fill=(30, 30, 34, 255))
    tris.sort(key=lambda t: -t[0])
    for depth, pts, c in tris:
        d.polygon([pts[0], pts[1], pts[2]], fill=c)
    return img


def contact_sheet(images, out, cols=4, cell=(240, 180)):
    if not images:
        return
    rows = (len(images) + cols - 1) // cols
    sheet = Image.new("RGBA", (cols * cell[0], rows * cell[1]), (18, 20, 24, 255))
    for i, im in enumerate(images):
        if im is None:
            continue
        t = im.copy()
        t.thumbnail(cell, Image.LANCZOS)
        sheet.paste(t, ((i % cols) * cell[0] + (cell[0] - t.width) // 2,
                        (i // cols) * cell[1] + (cell[1] - t.height) // 2))
    sheet.save(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", default="out/3d")
    ap.add_argument("--out", default="out/3d/preview")
    ap.add_argument("--size", default="480x360")
    ap.add_argument("--only", default="")
    ap.add_argument("--yaw", type=float, default=38.0)
    ap.add_argument("--pitch", type=float, default=27.0)
    ap.add_argument("--sheet", default="")
    args = ap.parse_args()

    d = args.dir if os.path.isabs(args.dir) else os.path.join(ROOT, args.dir)
    od = args.out if os.path.isabs(args.out) else os.path.join(ROOT, args.out)
    os.makedirs(od, exist_ok=True)
    W, H = (int(x) for x in args.size.lower().split("x"))
    only = {s.strip() for s in args.only.split(",") if s.strip()}

    mp = os.path.join(d, "manifest.json")
    assets = []
    if os.path.exists(mp):
        with open(mp, "r", encoding="utf-8") as fh:
            assets = json.load(fh).get("assets", [])
    if not assets:
        assets = [{"id": os.path.splitext(f)[0], "file": f} for f in sorted(os.listdir(d)) if f.endswith(".glb")]

    thumbs = []
    for a in assets:
        cid = a["id"]
        if only and cid not in only:
            continue
        gp = os.path.join(d, a.get("file") or (cid + ".glb"))
        if not os.path.exists(gp):
            continue
        t0 = time.time()
        try:
            img = render(gp, W, H, args.yaw, args.pitch)
        except Exception as e:
            print("  %-30s FAIL %s" % (cid, e))
            continue
        if img is None:
            print("  %-30s empty" % cid)
            continue
        img.save(os.path.join(od, cid + ".png"))
        thumbs.append(img)
        print("  %-30s -> %s.png  %4.1fs" % (cid, cid, time.time() - t0))
    if args.sheet:
        sp = args.sheet if os.path.isabs(args.sheet) else os.path.join(ROOT, args.sheet)
        contact_sheet(thumbs, sp)
        print("sheet ->", sp)


if __name__ == "__main__":
    main()
