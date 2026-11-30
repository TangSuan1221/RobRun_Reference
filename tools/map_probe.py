import numpy as np, os
from PIL import Image, ImageDraw

SRC = r"C:\Users\Lenovo\Desktop\robrun\.tmp_mapcrops\src_settle_map.png"
OUT = r"C:\Users\Lenovo\Desktop\robrun\.tmp_mapcrops"
im = Image.open(SRC).convert("RGB")
A = np.asarray(im)
H, W, _ = A.shape

def patch(cx, cy, half=45, tag="p"):
    x0, x1 = max(0, cx - half), min(W, cx + half)
    y0, y1 = max(0, cy - half), min(H, cy + half)
    sub = A[y0:y1, x0:x1]
    cols, counts = np.unique(sub.reshape(-1, 3), axis=0, return_counts=True)
    order = np.argsort(-counts)
    print(f"--- patch {tag} around ({cx},{cy}) box=({x0},{y0})")
    for i in order[:14]:
        c = cols[i]
        print(f"   #{c[0]:02X}{c[1]:02X}{c[2]:02X}  rgb{tuple(int(v) for v in c)}  n={counts[i]}")
    out = im.crop((x0, y0, x1, y1)).resize(((x1 - x0) * 6, (y1 - y0) * 6), Image.NEAREST)
    out.save(os.path.join(OUT, f"probe_{tag}.png"))

patch(222, 646, 45, "windy_plot")
patch(816, 510, 30, "grey_plate")
patch(547, 495, 40, "poi_diamond")
# overall brightness histogram of the map body (exclude bottom bar)
body = A[:890]
mxv = body.max(axis=2)
for thr in (150, 170, 190, 200, 210, 225, 240):
    pass
print("\n--- brightness thresholds (map body, y<890) ---")
for thr in (150, 175, 190, 200, 215, 230, 245):
    print(f"  max>={thr}: {(mxv>=thr).mean()*100:.2f}%")
