"""REA: compute the occupied envelope of shipped bags relative to bag_jnt and body clearance."""
import json
import math
import os

import UnityPy

UnityPy.config.FALLBACK_UNITY_VERSION = "6000.3.18f1"
AA = r"C:\game\steamapps\common\Rob Run\ROB RUN_Data\StreamingAssets\aa\StandaloneWindows64"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "out")

BAGS = json.load(open(os.path.join(OUT, "rea_bags.json"), encoding="utf-8"))


def rot_euler(v, e):
    # Unity ZXY? use simple XYZ for small angles; approximate
    x, y, z = [math.radians(a) for a in e]
    cx, sx = math.cos(x), math.sin(x)
    cy, sy = math.cos(y), math.sin(y)
    cz, sz = math.cos(z), math.sin(z)
    # R = Ry * Rx * Rz (Unity-ish)
    m = [
        [cy * cz + sy * sx * sz, -cy * sz + sy * sx * cz, sy * cx],
        [cx * sz, cx * cz, -sx],
        [-sy * cz + cy * sx * sz, sy * sz + cy * sx * cz, cy * cx],
    ]
    return [sum(m[i][j] * v[j] for j in range(3)) for i in range(3)]


def main():
    env = UnityPy.load(os.path.join(AA, "character_assets_.bundle"))
    objs = {o.path_id: o for o in env.objects}
    smr = objs[-4922648795003358752].read_typetree()
    aabb = smr.get("m_AABB") or {}
    print("body SMR AABB center", aabb.get("m_Center"), "extent", aabb.get("m_Extent"))

    union = [[1e9, -1e9], [1e9, -1e9], [1e9, -1e9]]
    rows = []
    for r in BAGS:
        lods = (r.get("content") or {}).get("lods") or []
        if not lods:
            continue
        s = lods[0]["size_m"]
        c = lods[0].get("bounds_center") or [0, 0, 0]
        off = r["bag_position_offset"]
        eul = r["bag_euler_angles"]
        mn = [1e9, 1e9, 1e9]; mx = [-1e9, -1e9, -1e9]
        for sx in (-0.5, 0.5):
            for sy in (-0.5, 0.5):
                for sz in (-0.5, 0.5):
                    p = [c[0] + s[0] * sx, c[1] + s[1] * sy, c[2] + s[2] * sz]
                    p = rot_euler(p, eul)
                    p = [p[i] + off[i] for i in range(3)]
                    for i in range(3):
                        mn[i] = min(mn[i], p[i]); mx[i] = max(mx[i], p[i])
        for i in range(3):
            union[i][0] = min(union[i][0], mn[i]); union[i][1] = max(union[i][1], mx[i])
        rows.append((r["id"], [round(v * 100, 1) for v in mn], [round(v * 100, 1) for v in mx]))

    print("\nper bag occupied box relative bag_jnt (cm):")
    for row in rows:
        print(row)
    print("\nunion box relative bag_jnt (cm):")
    print([[round(v * 100, 1) for v in axis] for axis in union])
    print("union size cm", [round((union[i][1] - union[i][0]) * 100, 1) for i in range(3)])

    data = {
        "bags": [{"id": r[0], "min_cm": r[1], "max_cm": r[2]} for r in rows],
        "union_min_cm": [round(v * 100, 1) for v in (union[0][0], union[1][0], union[2][0])],
        "union_max_cm": [round(v * 100, 1) for v in (union[0][1], union[1][1], union[2][1])],
        "union_size_cm": [round((union[i][1] - union[i][0]) * 100, 1) for i in range(3)],
        "tier1": {"min_cm": [-30, -19, -25], "max_cm": [30, 27, 12], "size_cm": [60, 46, 37]},
        "tier2": {"min_cm": [-35, -22, -30], "max_cm": [35, 29, 12], "size_cm": [70, 51, 42]},
    }
    json.dump(data, open(os.path.join(OUT, "rea_bag_envelopes.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
