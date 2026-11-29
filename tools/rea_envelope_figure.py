"""Draw the bag size envelope (existing shipped bags + recommended irregular tiers)."""
import json
import math
import os

from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "out")
FONT = r"C:\Windows\Fonts\msyh.ttc"
FONTB = r"C:\Windows\Fonts\msyhbd.ttc"

BAGS = json.load(open(os.path.join(OUT, "rea_bags.json"), encoding="utf-8"))


def rot_euler(v, e):
    x, y, z = [math.radians(a) for a in e]
    cx, sx = math.cos(x), math.sin(x)
    cy, sy = math.cos(y), math.sin(y)
    cz, sz = math.cos(z), math.sin(z)
    m = [
        [cy * cz + sy * sx * sz, -cy * sz + sy * sx * cz, sy * cx],
        [cx * sz, cx * cz, -sx],
        [-sy * cz + cy * sx * sz, sy * sz + cy * sx * cz, cy * cx],
    ]
    return [sum(m[i][j] * v[j] for j in range(3)) for i in range(3)]


def box_of(rec):
    lod = (rec.get("content") or {}).get("lods") or []
    if not lod:
        return None
    s = lod[0]["size_m"]
    c = lod[0].get("bounds_center") or [0, 0, 0]
    off = rec["bag_position_offset"]
    eul = rec["bag_euler_angles"]
    mn = [1e9] * 3
    mx = [-1e9] * 3
    for sx in (-0.5, 0.5):
        for sy in (-0.5, 0.5):
            for sz in (-0.5, 0.5):
                p = [c[0] + s[0] * sx, c[1] + s[1] * sy, c[2] + s[2] * sz]
                p = rot_euler(p, eul)
                p = [p[i] + off[i] for i in range(3)]
                for i in range(3):
                    mn[i] = min(mn[i], p[i])
                    mx[i] = max(mx[i], p[i])
    return [mn[i] * 100 for i in range(3)] + [mx[i] * 100 for i in range(3)]


def panel(boxes, axes, title, xlim, ylim, tier1, tier2, extra_lines, size=(900, 820)):
    ax, ay = axes
    img = Image.new("RGB", size, (255, 255, 255))
    dr = ImageDraw.Draw(img, "RGBA")
    f = ImageFont.truetype(FONT, 18)
    ft = ImageFont.truetype(FONTB, 24)
    left, right, top, bottom = 70, size[0] - 30, 60, size[1] - 60
    xspan = xlim[1] - xlim[0]
    yspan = ylim[1] - ylim[0]
    scale = min((right - left) / xspan, (bottom - top) / yspan)

    def px(x, y):
        return (left + (x - xlim[0]) * scale, bottom - (y - ylim[0]) * scale)

    gx = math.ceil(xlim[0] / 10) * 10
    while gx <= xlim[1]:
        a = px(gx, ylim[0])
        b = px(gx, ylim[1])
        dr.line([a, b], fill=(238, 241, 245, 255), width=1)
        gx += 10
    gy = math.ceil(ylim[0] / 10) * 10
    while gy <= ylim[1]:
        a = px(xlim[0], gy)
        b = px(xlim[1], gy)
        dr.line([a, b], fill=(238, 241, 245, 255), width=1)
        gy += 10

    for b in boxes:
        p0 = px(b[ax], b[ay])
        p1 = px(b[ax + 3], b[ay + 3])
        dr.rectangle([min(p0[0], p1[0]), min(p0[1], p1[1]), max(p0[0], p1[0]), max(p0[1], p1[1])],
                     fill=(150, 190, 235, 55), outline=(90, 140, 200, 170), width=1)

    for tier, color, width, label, at_bottom in (
            (tier2, (240, 160, 60, 230), 3, "Tier 2 可评审上限", True),
            (tier1, (40, 160, 90, 240), 4, "Tier 1 安全区", False)):
        p0 = px(tier[ax], tier[ay])
        p1 = px(tier[ax + 3], tier[ay + 3])
        dr.rectangle([min(p0[0], p1[0]), min(p0[1], p1[1]), max(p0[0], p1[0]), max(p0[1], p1[1])],
                     outline=color, width=width)
        lx = min(p0[0], p1[0]) + 6
        ly = max(p0[1], p1[1]) - 28 if at_bottom else min(p0[1], p1[1]) + 6
        dr.text((lx, ly), label, font=f, fill=color)

    ox, oy = px(0, 0)
    dr.line([(left, oy), (right, oy)], fill=(200, 60, 60, 220), width=2)
    dr.line([(ox, top), (ox, bottom)], fill=(60, 160, 90, 220), width=2)
    dr.ellipse([ox - 4, oy - 4, ox + 4, oy + 4], fill=(20, 20, 20, 255))

    for val, color, label in extra_lines:
        if val is None:
            continue
        if axes == (0, 1):
            p = px(xlim[0], val)
            dr.line([(left, p[1]), (right, p[1])], fill=color, width=2)
            dr.text((right - 240, p[1] - 24), label, font=f, fill=color)
        else:
            p = px(val, ylim[0])
            dr.line([(p[0], top), (p[0], bottom)], fill=color, width=2)
            dr.text((p[0] + 6, top + 8), label, font=f, fill=color)

    dr.text((left, 18), title, font=ft, fill=(25, 25, 25))
    dr.text((left, bottom + 20), "X (cm)" if ax == 0 else "Z (cm, + 向身体 / - 向身后)", font=f, fill=(80, 80, 80))
    dr.text((left, top - 30), "Y (cm)", font=f, fill=(80, 80, 80))
    return img


def main():
    boxes = [b for b in (box_of(r) for r in BAGS) if b]
    tier1 = [-30, -19, -25, 30, 27, 12]
    tier2 = [-35, -22, -30, 35, 29, 12]
    neck = 29.7
    hip = -26.4
    body_plane = 12.0

    p1 = panel(boxes, (0, 1), "背包占用盒 · 背视图 (X-Y)", (-45, 45), (-32, 40), tier1, tier2,
               [(neck, (200, 80, 80, 220), "颈部 +29.7"), (hip, (200, 80, 80, 220), "髋部 -26.4")])
    p2 = panel(boxes, (2, 1), "背包占用盒 · 侧视图 (Z-Y)", (-40, 22), (-32, 40), tier1, tier2,
               [(body_plane, (200, 60, 60, 230), "躯干背面 +12")])

    gap = 24
    W = p1.width + p2.width + gap * 3
    H = max(p1.height, p2.height) + gap * 2
    fig = Image.new("RGB", (W, H), (250, 250, 250))
    fig.paste(p1, (gap, gap))
    fig.paste(p2, (gap * 2 + p1.width, gap))
    fig.save(os.path.join(OUT, "rea_bag_size_envelope.png"))
    print("saved", fig.size)


if __name__ == "__main__":
    main()
