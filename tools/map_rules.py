import numpy as np, json, os
from PIL import Image, ImageDraw
from collections import deque

SRC = r"C:\Users\Lenovo\Desktop\robrun\.tmp_mapcrops\src_settle_map.png"
OUT = r"C:\Users\Lenovo\Desktop\robrun\.tmp_mapcrops"
A = np.asarray(Image.open(SRC).convert("RGB")).astype(np.float32)[:890]
H, W, _ = A.shape

# 用「最近色心」分类，避免逐通道容差把基底沙误并入沙丘（基底 #AF885A 与沙丘 #A68257 只差 ~11）
C = np.array([
    (198, 151, 96),   # 0 open_light 亮沙盆地
    (175, 136, 90),   # 1 sand_base  基底沙地
    (166, 130, 87),   # 2 dune_mid   沙丘过渡
    (160, 124, 82),   # 3 dune_dark  沙丘阴影
    (124, 96, 65),    # 4 deep       道路/脊/深影
    (134, 106, 71),   # 5 plate      灰地块板
    (228, 222, 210),  # 6 white UI
], dtype=np.float32)
flat = A.reshape(-1, 3)
d = np.linalg.norm(flat[:, None, :] - C[None, :, :], axis=2)
lab = d.argmin(axis=1).reshape(H, W)
deep_mask = np.where(d.min(axis=1).reshape(H, W) > 26, 9, lab)  # 其它杂色

open_light = lab == 0
base = lab == 1
dune = (lab == 2) | (lab == 3)
road = (lab == 4) & (deep_mask != 9)

print(f"open {open_light.mean()*100:.1f}%  base {base.mean()*100:.1f}%  "
      f"dune {dune.mean()*100:.1f}%  road/deep {road.mean()*100:.1f}%")

P = [("P01",130,190,"white"),("P02",472,155,"white"),("P03",655,118,"white"),("P04",684,246,"white"),
     ("P05",609,228,"grey"),("P06",815,513,"grey"),("P07",914,546,"white"),("P08",233,643,"white"),
     ("P09",367,685,"grey"),("P10",736,828,"white")]

def frac(mask, cx, cy, r):
    return mask[max(0,cy-r):cy+r, max(0,cx-r):cx+r].mean() * 100

def nd(mask, cx, cy):
    ys, xs = np.nonzero(mask)
    if len(ys) == 0: return float('nan')
    return float(np.hypot(xs - cx, ys - cy).min())

CX, CY = 548, 422   # 中央亮沙盆地质心
print(f"\n{'id':4s} {'st':5s} {'x':>4s} {'y':>4s} {'平地%(r=55)':>11s} {'亮沙%(r=55)':>11s} {'沙丘%(r=55)':>11s} "
      f"{'到路':>5s} {'到沙丘':>6s} {'到亮沙':>6s} {'到盆心':>6s} {'邻点':>6s}")
rows = []
for pid, x, y, st in P:
    r = 55
    fbase, fopen, fdune = frac(base, x, y, r), frac(open_light, x, y, r), frac(dune, x, y, r)
    droad, ddune, dopen = nd(road, x, y), nd(dune, x, y), nd(open_light, x, y)
    dcen = float(np.hypot(x - CX, y - CY))
    nb = min(np.hypot(q[1]-x, q[2]-y) for q in P if q[0] != pid)
    print(f"{pid:4s} {st:5s} {x:4d} {y:4d} {fbase:10.1f}% {fopen:10.1f}% {fdune:10.1f}% "
          f"{droad:5.0f} {ddune:6.0f} {dopen:6.0f} {dcen:6.0f} {nb:6.0f}")
    rows.append(dict(id=pid, state=st, x=x, y=y, base55=round(fbase,1), open55=round(fopen,1),
                     dune55=round(fdune,1), d_road=round(droad,1), d_dune=round(ddune,1),
                     d_open=round(dopen,1), d_center=round(dcen,1), d_plot=round(float(nb),1)))

# 沙丘斑块：数量 / 面积分布 / 长宽比 / 到地块最近距离
seen = dune.copy(); blobs = []
for sy, sx in zip(*np.nonzero(dune)):
    if not seen[sy, sx]: continue
    q = deque([(sy, sx)]); seen[sy, sx] = False
    n = 0; y0 = y1 = sy; x0 = x1 = sx
    while q:
        cy, cx = q.popleft(); n += 1
        y0, y1, x0, x1 = min(y0,cy), max(y1,cy), min(x0,cx), max(x1,cx)
        for dy, dx in ((1,0),(-1,0),(0,1),(0,-1)):
            ny, nx = cy+dy, cx+dx
            if 0 <= ny < H and 0 <= nx < W and seen[ny, nx]:
                seen[ny, nx] = False; q.append((ny, nx))
    if n >= 120:
        blobs.append((n, x1-x0+1, y1-y0+1, (x0+x1)//2, (y0+y1)//2))
blobs.sort(reverse=True)
print(f"\n沙丘/高程斑块（>=120px）共 {len(blobs)} 块；最大 6 块 (面积 px, 宽, 高):")
for b in blobs[:6]: print("   ", b[:3])
a = np.array([b[0] for b in blobs])
ar = np.array([b[1]/max(1,b[2]) for b in blobs])
print(f"   中位面积 {np.median(a):.0f} px  均值 {a.mean():.0f} px  长宽比中位 {np.median(ar):.2f}")
big = [b for b in blobs if b[0] >= 3000]
print(f"   面积>=3000px 的大斑 {len(big)} 块，占沙丘总面积 {100*sum(b[0] for b in big)/dune.sum():.0f}%")

# 亮沙盆地（连通域）
seen2 = open_light.copy(); basins = []
for sy, sx in zip(*np.nonzero(open_light)):
    if not seen2[sy, sx]: continue
    q = deque([(sy, sx)]); seen2[sy, sx] = False
    n = 0; y0=y1=sy; x0=x1=sx
    while q:
        cy, cx = q.popleft(); n += 1
        y0, y1, x0, x1 = min(y0,cy), max(y1,cy), min(x0,cx), max(x1,cx)
        for dy, dx in ((1,0),(-1,0),(0,1),(0,-1)):
            ny, nx = cy+dy, cx+dx
            if 0 <= ny < H and 0 <= nx < W and seen2[ny, nx]:
                seen2[ny, nx] = False; q.append((ny, nx))
    if n >= 300: basins.append((n, x1-x0+1, y1-y0+1, (x0+x1)//2, (y0+y1)//2))
basins.sort(reverse=True)
print(f"\n亮沙盆地（>=300px）共 {len(basins)} 块；前 5 块 (面积, 宽, 高, 中心):")
for b in basins[:5]: print("   ", b)

json.dump(dict(points=rows, basins=basins[:8], dune_blobs=len(blobs)), 
          open(os.path.join(OUT, "plots_rules.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# 标注图
im = Image.open(SRC).convert("RGB"); dr = ImageDraw.Draw(im)
ov = np.asarray(im).astype(np.uint8).copy()
ov[dune] = (ov[dune] * 0.45 + np.array([120, 70, 20]) * 0.55).astype(np.uint8)
ov[open_light] = (ov[open_light] * 0.5 + np.array([255, 240, 120]) * 0.5).astype(np.uint8)
im2 = Image.fromarray(ov); dr = ImageDraw.Draw(im2)
for pid, x, y, st in P:
    col = (255, 40, 40) if st == "grey" else (30, 90, 255)
    dr.ellipse([x-5, y-5, x+5, y+5], outline=col, width=2)
    dr.text((x+8, y-16), pid, fill=col)
im2.save(os.path.join(OUT, "map_annotated.png"))
print("\nsaved plots_rules.json + map_annotated.png")
