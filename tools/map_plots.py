import numpy as np, json, os
from PIL import Image
from collections import deque

SRC = r"C:\Users\Lenovo\Desktop\robrun\.tmp_mapcrops\src_settle_map.png"
OUT = r"C:\Users\Lenovo\Desktop\robrun\.tmp_mapcrops"
A = np.asarray(Image.open(SRC).convert("RGB")).astype(np.int16)
H, W, _ = A.shape
Y0, Y1 = 0, 890
A = A[Y0:Y1]
H = A.shape[0]
R, G, B = A[..., 0], A[..., 1], A[..., 2]
mx = A.max(axis=2); mn = A.min(axis=2)

def near(c, tol=13):
    return (abs(R - c[0]) <= tol) & (abs(G - c[1]) <= tol) & (abs(B - c[2]) <= tol)

open_light = near((198, 151, 96), 10)          # 可建平沙盆
dune = near((166, 130, 87), 9) | near((160, 124, 82), 9)   # 起伏沙丘斑
deep = (mx <= 145) & (mx >= 95)                # 深色：道路/脊/阴影
plate_grey = near((134, 106, 71), 10)
white = (mn >= 150) & (mx >= 180) & ((mx - mn) <= 50)

def comps(mask, minpx=20, maxpx=10**9):
    lab = np.zeros(mask.shape, dtype=np.int32)
    out = []
    ys, xs = np.nonzero(mask)
    cur = 0
    seen = mask.copy()
    for y, x in zip(ys, xs):
        if not seen[y, x]:
            continue
        cur += 1
        q = deque([(y, x)]); seen[y, x] = False
        pts = []
        while q:
            cy, cx = q.popleft(); pts.append((cy, cx))
            for dy in (-1, 0, 1):
                for dx in (-1, 0, 1):
                    ny, nx = cy + dy, cx + dx
                    if 0 <= ny < mask.shape[0] and 0 <= nx < mask.shape[1] and seen[ny, nx]:
                        seen[ny, nx] = False; q.append((ny, nx))
        if minpx <= len(pts) <= maxpx:
            p = np.array(pts)
            y0, y1 = p[:, 0].min(), p[:, 0].max()
            x0, x1 = p[:, 1].min(), p[:, 1].max()
            out.append(dict(n=len(pts), bbox=(int(x0), int(y0), int(x1), int(y1)),
                            w=int(x1 - x0 + 1), h=int(y1 - y0 + 1),
                            cx=float(p[:, 1].mean()), cy=float(p[:, 0].mean()),
                            pts=p))
    return out

plates = comps(plate_grey, 400, 4000)
print("=== 灰色实心板（已占地块）===")
for p in plates:
    print(f"  center=({p['cx']:.0f},{p['cy']:.0f}) bbox={p['bbox']} {p['w']}x{p['h']} n={p['n']}")

# 白色描边：先膨胀 1 像素把断开的描边连起来
wm = white.copy()
dil = wm.copy()
for dy in (-1, 0, 1):
    for dx in (-1, 0, 1):
        dil |= np.roll(np.roll(wm, dy, axis=0), dx, axis=1)
white_c = comps(dil, 60, 20000)
print(f"\n=== 白色连通域 {len(white_c)} 个（w,h,n, 填充率）===")
plots, squares, texts, misc = [], [], [], []
for c in white_c:
    fill = c['n'] / (c['w'] * c['h'])
    tag = 'text' if (c['w'] >= 28 and c['h'] <= 22) else (
        'square' if (c['w'] <= 20 and c['h'] <= 20) else (
            'rect' if (22 <= c['w'] <= 110 and 18 <= c['h'] <= 110 and fill < 0.62) else 'misc'))
    rec = dict(tag=tag, cx=round(c['cx']), cy=round(c['cy']), w=c['w'], h=c['h'], n=c['n'], fill=round(fill, 2))
    {'plot': plots, 'square': squares, 'text': texts}.get(tag, misc).append(rec)

# corner-line / crosshair etc
for t, lst in (('RECT(候选地皮)', plots), ('SQUARE(槽位小方块)', squares), ('MISC', misc)):
    print(f"-- {t}: {len(lst)}")
    for r in sorted(lst, key=lambda d: (d['cy'], d['cx'])):
        print(f"   ({r['cx']:4d},{r['cy']:3d}) {r['w']:3d}x{r['h']:3d} n={r['n']:5d} fill={r['fill']}")

allplots = [dict(cx=p['cx'], cy=p['cy'], w=p['w'], h=p['h'], kind='grey') for p in plates]
allplots += [dict(cx=p['cx'], cy=p['cy'], w=p['w'], h=p['h'], kind='white') for p in plots]

# 对每个地块候选：朝向、周边空地率、到最近道路距离、到最近地块距离
dy_idx, dx_idx = np.mgrid[-45:46, -45:46]
road_pts = np.column_stack(np.nonzero(deep))
road_xy = np.column_stack([road_pts[:, 1], road_pts[:, 0]])
print(f"\n=== 地块候选环境量测（道路像素 {len(road_xy)} 个）===")
print(f"{'kind':6s} {'cx':>4s} {'cy':>4s} {'w':>3s} {'h':>3s} {'角度°':>6s} {'空地率':>6s} {'到路px':>6s} {'最近地块px':>8s} {'邻<160px':>7s}")
rows = []
for i, p in enumerate(allplots):
    cx, cy = int(p['cx']), int(p['cy'])
    ys = np.clip(cy + dy_idx, 0, H - 1); xs = np.clip(cx + dx_idx, 0, W - 1)
    patch_open = open_light[ys, xs]
    open_rate = patch_open.mean()
    d = np.hypot(road_xy[:, 0] - cx, road_xy[:, 1] - cy).min()
    nb = [(np.hypot(q['cx'] - cx, q['cy'] - cy)) for j, q in enumerate(allplots) if j != i]
    nb_min = min(nb); nb_cnt = sum(1 for v in nb if v < 160)
    # 朝向用 bbox 内的白/灰像素 PCA
    src = white if p['kind'] == 'white' else plate_grey
    sub = src[max(0, cy - 60):cy + 60, max(0, cx - 60):cx + 60]
    yy, xx = np.nonzero(sub)
    if len(xx) > 5:
        ang = 0.5 * np.degrees(np.arctan2(2 * np.cov(xx, yy)[0, 1], np.cov(xx, yy)[0, 0] - np.cov(xx, yy)[1, 1]))
    else:
        ang = float('nan')
    print(f"{p['kind']:6s} {cx:4d} {cy:4d} {p['w']:3d} {p['h']:3d} {ang:6.1f} {open_rate*100:5.1f}% {d:6.0f} {nb_min:8.0f} {nb_cnt:7d}")
    rows.append(dict(kind=p['kind'], cx=cx, cy=cy, w=int(p['w']), h=int(p['h']), angle=round(ang, 1),
                     open_rate=round(float(open_rate), 3), dist_road=round(float(d), 1),
                     nearest_plot=round(float(nb_min), 1), neighbors_160=int(nb_cnt)))

json.dump(dict(plates=[[round(p['cx']), round(p['cy']), p['w'], p['h']] for p in plates], rows=rows),
          open(os.path.join(OUT, "plots_metrics.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("\nsaved plots_metrics.json")
