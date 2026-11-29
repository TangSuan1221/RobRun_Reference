# -*- coding: utf-8 -*-
"""preview_obj.py — 无依赖 OBJ 预览渲染器（画家算法 + 平面着色 + 贴图取色）。

用法: python -X utf8 tools/preview_obj.py <模型.obj> [输出.png] [尺寸] [--flat]
默认按 mtl 的 map_Kd 在三角形重心处采样贴图颜色，视觉上接近真实材质；
--flat 则只用灰模。

输出 2×2 四视图：前视 / 侧视 / 俯视 / 等轴测。
"""
import os, sys, math
from PIL import Image, ImageDraw


def load_mtl(path):
    """newmtl -> 贴图绝对路径"""
    mats, cur = {}, None
    if not os.path.exists(path):
        return mats
    base = os.path.dirname(path)
    for line in open(path, 'r', encoding='utf-8', errors='replace'):
        t = line.strip()
        if t.startswith('newmtl '):
            cur = t[7:].strip()
            mats[cur] = None
        elif t.startswith('map_Kd ') and cur:
            fn = t.split(None, 1)[1].strip()
            p = fn if os.path.isabs(fn) else os.path.join(base, fn)
            mats[cur] = p
    return mats


def load_obj(path):
    V, VT, F = [], [], []
    cur = None
    with open(path, 'r', encoding='utf-8', errors='replace') as f:
        for line in f:
            if line.startswith('v '):
                p = line.split()
                V.append((float(p[1]), float(p[2]), float(p[3])))
            elif line.startswith('vt '):
                p = line.split()
                VT.append((float(p[1]), float(p[2])))
            elif line.startswith('usemtl '):
                cur = line[7:].strip()
            elif line.startswith('f '):
                idx = []
                for tok in line.split()[1:]:
                    parts = tok.split('/')
                    vi = int(parts[0])
                    ti = int(parts[1]) if len(parts) > 1 and parts[1] else 0
                    idx.append((vi - 1 if vi > 0 else len(V) + vi,
                                ti - 1 if ti > 0 else (len(VT) + ti if ti < 0 else -1)))
                for k in range(1, len(idx) - 1):
                    F.append((idx[0], idx[k], idx[k + 1], cur))
    return V, VT, F


def rot(axis, ang):
    c, s = math.cos(ang), math.sin(ang)
    if axis == 'x':
        return lambda p: (p[0], p[1] * c - p[2] * s, p[1] * s + p[2] * c)
    if axis == 'y':
        return lambda p: (p[0] * c + p[2] * s, p[1], -p[0] * s + p[2] * c)
    return lambda p: (p[0] * c - p[1] * s, p[0] * s + p[1] * c, p[2])


class TexCache:
    def __init__(self, mtl):
        self.mtl = mtl
        self.cache = {}

    def get(self, name):
        if name in self.cache:
            return self.cache[name]
        p = self.mtl.get(name)
        img = None
        if p and os.path.exists(p):
            try:
                im = Image.open(p).convert('RGB')
                if max(im.size) > 128:
                    im = im.resize((128, max(1, int(128 * im.size[1] / im.size[0]))))
                img = im
            except Exception:
                img = None
        self.cache[name] = img
        return img

    def sample(self, name, uv):
        im = self.get(name)
        if im is None:
            return (188, 184, 176)
        try:
            w, h = im.size
            x = int((uv[0] % 1.0) * (w - 1))
            y = int((1.0 - (uv[1] % 1.0)) * (h - 1))
            return im.getpixel((x, y))
        except Exception:
            return (188, 184, 176)


def render(V, VT, F, tex, size=420, mode='front', elev=0.0, azim=0.0, flat=False):
    img = Image.new('RGB', (size, size), (26, 28, 33))
    dr = ImageDraw.Draw(img)
    P = list(V)
    if mode == 'front':
        R = lambda p: (p[0], -p[1])
    elif mode == 'side':
        P = [rot('y', math.pi / 2)(p) for p in P]
        R = lambda p: (p[0], -p[1])
    elif mode == 'top':
        P = [rot('x', -math.pi / 2)(p) for p in P]
        R = lambda p: (p[0], -p[1])
    else:
        P = [rot('x', elev)(p) for p in P]
        P = [rot('y', azim)(p) for p in P]
        R = lambda p: (p[0], -p[1])
    proj = [R(p) for p in P]
    xs = [p[0] for p in proj]
    ys = [p[1] for p in proj]
    minx, maxx, miny, maxy = min(xs), max(xs), min(ys), max(ys)
    span = max(maxx - minx, maxy - miny) or 1.0
    pad = size * 0.05
    sc = (size - 2 * pad) / span
    cx, cy = (minx + maxx) / 2.0, (miny + maxy) / 2.0
    off = (size - 2 * pad) / 2.0
    light = (0.42, -0.70, 0.58)
    ln = math.sqrt(sum(c * c for c in light))
    light = tuple(c / ln for c in light)
    tris = []
    for (a, b, c, mat) in F:
        ia, ib, ic = a[0], b[0], c[0]
        if ia >= len(P) or ib >= len(P) or ic >= len(P):
            continue
        pa, pb, pc = P[ia], P[ib], P[ic]
        ux, uy, uz = pb[0] - pa[0], pb[1] - pa[1], pb[2] - pa[2]
        vx, vy, vz = pc[0] - pa[0], pc[1] - pa[1], pc[2] - pa[2]
        nx, ny, nz = uy * vz - uz * vy, uz * vx - ux * vz, ux * vy - uy * vx
        nl = math.sqrt(nx * nx + ny * ny + nz * nz) or 1.0
        nx, ny, nz = nx / nl, ny / nl, nz / nl
        lam = abs(nx * light[0] + ny * light[1] + nz * light[2])
        sh = 0.30 + 0.70 * lam
        if flat or not tex:
            base = (190, 186, 178)
        else:
            cols, cnt = [0, 0, 0], 0
            for vti in (a[1], b[1], c[1]):
                if 0 <= vti < len(VT):
                    s = tex.sample(mat, VT[vti])
                    cols[0] += s[0]; cols[1] += s[1]; cols[2] += s[2]
                    cnt += 1
            base = (cols[0] // cnt, cols[1] // cnt, cols[2] // cnt) if cnt else (188, 184, 176)
        col = (min(255, int(base[0] * sh)), min(255, int(base[1] * sh)), min(255, int(base[2] * sh)))
        zc = (pa[2] + pb[2] + pc[2]) / 3.0
        tris.append((zc, proj[ia], proj[ib], proj[ic], col))
    tris.sort(key=lambda t: t[0])
    for zc, p1, p2, p3, col in tris:
        dr.polygon([(pad + (p1[0] - cx) * sc + off, pad + (p1[1] - cy) * sc + off),
                    (pad + (p2[0] - cx) * sc + off, pad + (p2[1] - cy) * sc + off),
                    (pad + (p3[0] - cx) * sc + off, pad + (p3[1] - cy) * sc + off)], fill=col)
    return img


def main():
    path = sys.argv[1]
    args = [a for a in sys.argv[2:]]
    flat = '--flat' in args
    args = [a for a in args if not a.startswith('--')]
    out = args[0] if args else os.path.splitext(path)[0] + '_preview.png'
    size = int(args[1]) if len(args) > 1 else 420
    V, VT, F = load_obj(path)
    mtl_path = os.path.splitext(path)[0] + '.mtl'
    mtl = load_mtl(mtl_path)
    tex = None if flat else TexCache(mtl)
    print('verts=%d vt=%d tris=%d mats=%d' % (len(V), len(VT), len(F), len(mtl)))
    if V:
        xs = [p[0] for p in V]; ys = [p[1] for p in V]; zs = [p[2] for p in V]
        print('bbox %.2f x %.2f x %.2f' % (max(xs) - min(xs), max(ys) - min(ys), max(zs) - min(zs)))
    views = [('front', 0, 0), ('side', 0, 0), ('top', 0, 0), ('iso', 0.52, 0.68)]
    imgs = [render(V, VT, F, tex, size, m, e, a, flat) for m, e, a in views]
    sheet = Image.new('RGB', (size * 2, size * 2), (16, 17, 20))
    for i, im in enumerate(imgs):
        sheet.paste(im, ((i % 2) * size, (i // 2) * size))
    dr = ImageDraw.Draw(sheet)
    for i, (m, e, a) in enumerate(views):
        dr.text(((i % 2) * size + 8, (i // 2) * size + 6), m.upper(), fill=(120, 200, 255))
    sheet.save(out)
    print('saved', out)


if __name__ == '__main__':
    main()
