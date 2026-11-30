import numpy as np, os
from PIL import Image

SRC = r"C:\Users\Lenovo\Desktop\robrun\.tmp_mapcrops\src_settle_map.png"
OUT = r"C:\Users\Lenovo\Desktop\robrun\.tmp_mapcrops"
im = Image.open(SRC).convert("RGB")
A = np.asarray(im).astype(np.float32)
H, W, _ = A.shape
BODY = A[:890]

centers = {
    "open_light": (198, 151, 96),   # 亮沙盆地 / 可建平沙
    "sand_base":  (175, 136, 90),   # 基底沙地
    "dune_mid":   (166, 130, 87),   # 沙丘过渡
    "dune_dark":  (160, 124, 82),   # 沙丘阴影 / 植被斑
    "deep_dark":  (124, 96, 65),    # 道路 / 脊线 / 深影
    "plate_grey": (134, 106, 71),   # 灰色地块板
    "white_ui":   (228, 222, 210),  # UI 白描边 / 图标
    "green_ui":   (150, 220, 60),   # 玩家箭头
}
names = list(centers)
C = np.array([centers[k] for k in names], dtype=np.float32)

flat = BODY.reshape(-1, 3)
d = np.linalg.norm(flat[:, None, :] - C[None, :, :], axis=2)
idx = d.argmin(axis=1)
mind = d.min(axis=1)
# "other" for far-from-palette (text anti-aliasing, blends)
idx = np.where(mind > 26, len(names), idx)
lab = idx.reshape(BODY.shape[:2])

print("--- 像素分类占比（y<890 地图主体, 共 %d px）---" % BODY.shape[0] * BODY.shape[1])
tot = lab.size
for i, nm in enumerate(names + ["other"]):
    pct = (lab == i).mean() * 100
    print(f"  {nm:11s} {pct:5.1f}%")

# 分组：空地 = open_light；地形 = dune_mid+dune_dark+deep_dark；道路
groups = {
    "空地(亮沙盆地)": ["open_light"],
    "基底沙地": ["sand_base"],
    "起伏地形(沙丘斑)": ["dune_mid", "dune_dark"],
    "深色(道路/脊/深影)": ["deep_dark"],
    "地块板(灰)": ["plate_grey"],
    "UI 白/绿": ["white_ui", "green_ui"],
}
print("\n--- 分组 ---")
for g, ks in groups.items():
    m = np.zeros_like(lab, dtype=bool)
    for k in ks:
        m |= (lab == names.index(k))
    print(f"  {g:18s} {m.mean()*100:5.1f}%")

# false colour
palette = {
    "open_light": (255, 230, 140),
    "sand_base": (205, 175, 130),
    "dune_mid": (150, 120, 85),
    "dune_dark": (95, 70, 45),
    "deep_dark": (30, 30, 40),
    "plate_grey": (255, 0, 255),
    "white_ui": (255, 255, 255),
    "green_ui": (0, 255, 0),
}
out = np.zeros((*lab.shape, 3), dtype=np.uint8)
for i, nm in enumerate(names):
    out[lab == i] = palette[nm]
out[lab == len(names)] = (120, 60, 60)
Image.fromarray(out).save(os.path.join(OUT, "class_falsecolor.png"))

# open_light mask alone (2x for readability)
om = (lab == names.index("open_light")).astype(np.uint8) * 255
Image.fromarray(om).resize((W * 1, 890), Image.NEAREST).save(os.path.join(OUT, "mask_open.png"))
dm = ((lab == names.index("dune_dark")) | (lab == names.index("dune_mid"))).astype(np.uint8) * 255
Image.fromarray(dm).save(os.path.join(OUT, "mask_dune.png"))
print("\nsaved class_falsecolor.png / mask_open.png / mask_dune.png")
