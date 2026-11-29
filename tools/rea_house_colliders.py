"""List BoxCollider footprints inside player house prefabs."""
import json
import os

import UnityPy

UnityPy.config.FALLBACK_UNITY_VERSION = "6000.3.18f1"
AA = r"C:\game\steamapps\common\Rob Run\ROB RUN_Data\StreamingAssets\aa\StandaloneWindows64"
BUNDLE = os.path.join(AA, "location-settlement-data_assets_all.bundle")
TARGETS = [
    "Assets/Content/Generated/Plots/playerhousebase_00/playerhousebase_00_Runtime.prefab",
    "Assets/Content/Generated/Plots/playerhousebase_01/playerhousebase_01_Runtime.prefab",
    "Assets/Content/Generated/Plots/playerhousebase_02/playerhousebase_02_Runtime.prefab",
]


def qrot(q, v):
    x, y, z, w = q
    ix = w * v[0] + y * v[2] - z * v[1]
    iy = w * v[1] + z * v[0] - x * v[2]
    iz = w * v[2] + x * v[1] - y * v[0]
    iw = -x * v[0] - y * v[1] - z * v[2]
    return (
        ix * w + iw * -x + iy * -z - iz * -y,
        iy * w + iw * -y + iz * -x - ix * -z,
        iz * w + iw * -z + ix * -y - iy * -x,
    )


def compose(parent, local):
    pp, pq, ps = parent
    lp, lq, ls = local
    sp = (ps[0] * lp[0], ps[1] * lp[1], ps[2] * lp[2])
    rotated = qrot(pq, sp)
    pos = (pp[0] + rotated[0], pp[1] + rotated[1], pp[2] + rotated[2])
    quat = (
        pq[3] * lq[0] + pq[0] * lq[3] + pq[1] * lq[2] - pq[2] * lq[1],
        pq[3] * lq[1] + pq[1] * lq[3] + pq[2] * lq[0] - pq[0] * lq[2],
        pq[3] * lq[2] + pq[2] * lq[3] + pq[0] * lq[1] - pq[1] * lq[0],
        pq[3] * lq[3] - pq[0] * lq[0] - pq[1] * lq[1] - pq[2] * lq[2],
    )
    scale = (ps[0] * ls[0], ps[1] * ls[1], ps[2] * ls[2])
    return pos, quat, scale


def main():
    env = UnityPy.load(BUNDLE)
    out = []

    def get(obj):
        return obj.read()

    for path in TARGETS:
        ptr = env.container.container_dict.get(path)
        if ptr is None:
            continue
        root = get(ptr)
        root_tr = get(root.m_Transform)
        identity = ((0, 0, 0), (0.0, 0.0, 0.0, 1.0), (1, 1, 1))
        lp, lq, ls = root_tr.m_LocalPosition, root_tr.m_LocalRotation, root_tr.m_LocalScale
        root_world = compose(identity, ((lp.x, lp.y, lp.z), (lq.x, lq.y, lq.z, lq.w), (ls.x, ls.y, ls.z)))
        colliders = []
        stack = [(root_tr, root_world, root.m_Name)]
        while stack:
            tr, world, pathname = stack.pop()
            go = get(tr.m_GameObject) if tr.m_GameObject else None
            gname = go.m_Name if go else pathname
            if go:
                for comp in go.m_Component:
                    p = comp.component if hasattr(comp, "component") else comp
                    try:
                        c = get(p)
                    except Exception:
                        continue
                    if c.__class__.__name__ != "BoxCollider":
                        continue
                    sz = c.m_Size
                    ctr = c.m_Center
                    lo = [1e9] * 3
                    hi = [-1e9] * 3
                    for sx in (-1, 1):
                        for sy in (-1, 1):
                            for sz2 in (-1, 1):
                                local = (
                                    (ctr.x + sx * sz.x / 2) * world[2][0],
                                    (ctr.y + sy * sz.y / 2) * world[2][1],
                                    (ctr.z + sz2 * sz.z / 2) * world[2][2],
                                )
                                r = qrot(world[1], local)
                                pt = (world[0][0] + r[0], world[0][1] + r[1], world[0][2] + r[2])
                                for i in range(3):
                                    lo[i] = min(lo[i], pt[i])
                                    hi[i] = max(hi[i], pt[i])
                    size = [round(hi[i] - lo[i], 2) for i in range(3)]
                    colliders.append(
                        {
                            "name": gname,
                            "size": size,
                            "center": [round((hi[i] + lo[i]) / 2, 2) for i in range(3)],
                            "volume": round(size[0] * size[1] * size[2], 2),
                            "trigger": bool(getattr(c, "m_IsTrigger", 0)),
                        }
                    )
            for ch in getattr(tr, "m_Children", []):
                try:
                    stack.append((get(ch), world, gname))
                except Exception:
                    pass
        colliders.sort(key=lambda c: -c["volume"])
        out.append({"prefab": path, "colliders": colliders[:30]})
        print("done", path, "colliders", len(colliders))

    with open("out/rea_house_colliders.json", "w", encoding="utf-8") as fh:
        json.dump(out, fh, ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
