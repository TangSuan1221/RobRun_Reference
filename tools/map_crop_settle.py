import os
from PIL import Image

SRC = r"C:\Users\Lenovo\Desktop\robrun\.tmp_mapcrops\src_settle_map.png"
OUT = r"C:\Users\Lenovo\Desktop\robrun\.tmp_mapcrops\crops"
os.makedirs(OUT, exist_ok=True)

im = Image.open(SRC).convert("RGB")
W, H = im.size
print("size", W, H)

regions = {
    "r1_nw_dunes":   (0.00, 0.00, 0.40, 0.35),
    "r2_ne_plateau": (0.38, 0.00, 1.00, 0.40),
    "r3_center":     (0.22, 0.28, 0.80, 0.62),
    "r4_south_jct":  (0.28, 0.50, 0.85, 0.80),
    "r5_sw_plain":   (0.00, 0.55, 0.50, 0.90),
    "r6_se_upland":  (0.55, 0.62, 1.00, 1.00),
    "r7_bottomleft": (0.30, 0.62, 0.62, 0.85),
    "r8_leftedge":   (0.00, 0.10, 0.15, 0.95),
    "r9_top_road":   (0.15, 0.00, 0.75, 0.25),
}

for name, (fx0, fy0, fx1, fy1) in regions.items():
    box = (int(fx0 * W), int(fy0 * H), int(fx1 * W), int(fy1 * H))
    crop = im.crop(box)
    scale = 3 if crop.width < 420 else 2
    crop = crop.resize((crop.width * scale, crop.height * scale), Image.LANCZOS)
    p = os.path.join(OUT, name + ".png")
    crop.save(p)
    print(name, box, crop.size)

q = im.quantize(colors=12, method=Image.MEDIANCUT)
pal = q.getpalette()[: 12 * 3]
counts = sorted(q.getcolors(), reverse=True)
print("\n--- palette (count, rgb, pct) ---")
for cnt, idx in counts:
    r, g, b = pal[idx * 3: idx * 3 + 3]
    print(f"{cnt:8d}  #{r:02X}{g:02X}{b:02X}  rgb({r},{g},{b})  {cnt / (W * H) * 100:.1f}%")
