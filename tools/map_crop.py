from PIL import Image
import os

src = r"C:\Users\Lenovo\.dsh\attachments\v1\objects\9d\9d15e55aca15ea0b4c450aad5f955d576c9b8c1132dcf0e57cc6336931208297"
im = Image.open(src)
print("src", im.size)
sx = im.size[0] / 1135.0
sy = im.size[1] / 563.0
out = r"C:\Users\Lenovo\Desktop\robrun\.tmp_mapcrops"
os.makedirs(out, exist_ok=True)
boxes = {
    "a_yuren": (410, 20, 535, 62),
    "b_cigar": (478, 133, 592, 176),
    "c_biscayne": (612, 345, 735, 382),
    "d_left": (8, 160, 125, 220),
    "e_star": (462, 300, 566, 342),
    "f_pelican": (760, 170, 880, 210),
}
for k, (x0, y0, x1, y1) in boxes.items():
    box = (int(x0 * sx), int(y0 * sy), int(x1 * sx), int(y1 * sy))
    c = im.crop(box)
    c = c.resize((c.size[0] * 4, c.size[1] * 4), Image.LANCZOS)
    p = os.path.join(out, k + ".png")
    c.save(p)
    print(k, box, "->", c.size, p)
