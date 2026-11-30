import numpy as np
from PIL import Image
SRC = r"C:\Users\Lenovo\Desktop\robrun\.tmp_mapcrops\src_settle_map.png"
A = np.asarray(Image.open(SRC).convert("RGB")).astype(np.int16)
mx = A.max(axis=2); mn = A.min(axis=2)
bright = mx  # 亮度近似
def show(cx, cy, half=55, step=2):
    print(f"--- patch around ({cx},{cy}) char: '#'=mx>=225  '+'=200..225  ':'=180..200  '.'=160..180  ' '=else")
    for y in range(cy - half, cy + half, step):
        line = ""
        for x in range(cx - half, cx + half, step):
            v = bright[y, x]
            line += "#" if v >= 225 else "+" if v >= 200 else ":" if v >= 180 else "." if v >= 160 else " "
        print(line)
for c in [(660, 120), (490, 140), (130, 190)]:
    show(*c)
