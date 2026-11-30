import os, json, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont

SRC = r"C:\Users\Lenovo\Desktop\robrun\.tmp_mapcrops\src_settle_map.png"
OUT = r"C:\Users\Lenovo\Desktop\robrun\.tmp_mapcrops"

im = Image.open(SRC).convert("RGB")
A = np.asarray(im).astype(np.int16)
H, W, _ = A.shape
print("size", W, H)

# ---------- 1. masks ----------
R, G, B = A[:, :, 0], A[:, :, 1], A[:, :, 2]
mx = A.max(axis=2); mn = A.min(axis=2)
white = (mx > 198) & ((mx - mn) < 45)
green = (G > 150) & (G - R > 40) & (G - B > 60)
# grey marker plate (filled square) ~ (111,100,86)
grey = (np.abs(R - 112) < 22) & (np.abs(G - 100) < 22) & (np.abs(B - 87) < 22)

print("white px", int(white.sum()), "green px", int(green.sum()), "grey px", int(grey.sum()))

# ---------- 2. connected components (4-neighbour, iterative) ----------
def label(mask, min_px=20):
    h, w = mask.shape
    lab = np.zeros((h, w), dtype=np.int32)
    comps = []
    cur = 0
    ys, xs = np.nonzero(mask)
    visited = np.zeros((h, w), dtype=bool)
    for y0, x0 in zip(ys, xs):
        if visited[y0, x0]:
            continue
        cur += 1
        stack = [(y0, x0)]
        visited[y0, x0] = True
        pts = []
        while stack:
            y, x = stack.pop()
            pts.append((y, x))
            for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                ny, nx = y + dy, x + dx
                if 0 <= ny < h and 0 <= nx < w and mask[ny, nx] and not visited[ny, nx]:
                    visited[ny, nx] = True
                    stack.append((ny, nx))
        if len(pts) < min_px:
            continue
        py = np.array([p[0] for p in pts]); px = np.array([p[1] for p in pts])
        comps.append(dict(
            n=len(pts),
            x0=int(px.min()), x1=int(px.max()), y0=int(py.min()), y1=int(py.max()),
            cx=float(px.mean()), cy=float(py.mean()),
            w=int(px.max() - px.min() + 1), h=int(py.max() - py.min() + 1),
            pts=None,
        ))
        lab[py, px] = cur
    return comps, lab

white_comps, wlab = label(white, 25)
grey_comps, glab = label(grey, 200)
green_comps, _ = label(green, 100)

print("white comps", len(white_comps), "grey comps", len(grey_comps), "green comps", len(green_comps))

# candidate marker bodies: big-ish components (house glyph or plate)
def show(comps, name, cond):
    sel = [c for c in comps if cond(c)]
    print(f"--- {name}: {len(sel)}")
    for c in sorted(sel, key=lambda c: (c["cy"], c["cx"]))[:40]:
        print(f"  n={c['n']:5d} box=({c['x0']},{c['y0']})-({c['x1']},{c['y1']}) size={c['w']}x{c['h']} c=({c['cx']:.0f},{c['cy']:.0f}) fill={c['n']/(c['w']*c['h']):.2f}")
    return sel

big_white = show(white_comps, "white 30<=w<=120", lambda c: 30 <= c["w"] <= 120 and 30 <= c["h"] <= 120)
small_white = show(white_comps, "white small 6..20", lambda c: 6 <= c["w"] <= 22 and 6 <= c["h"] <= 22 and c["n"] >= 25)
big_grey = show(grey_comps, "grey 30..90", lambda c: 28 <= c["w"] <= 95 and 28 <= c["h"] <= 95)
green_sel = show(green_comps, "green", lambda c: c["n"] > 300)

json.dump(dict(white=big_white, small_white=small_white, grey=big_grey, green=green_sel),
          open(os.path.join(OUT, "markers.json"), "w"), indent=1)
print("saved markers.json")
