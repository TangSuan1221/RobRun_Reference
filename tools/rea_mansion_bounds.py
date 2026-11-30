"""REA: compute mesh-based world AABB for every direct child of Interactive / Root in the mansion prefab."""
import json
import os

import UnityPy

UnityPy.config.FALLBACK_UNITY_VERSION = "6000.3.18f1"
AA = r"D:\SteamLibrary\steamapps\common\Rob Run\ROB RUN_Data\StreamingAssets\aa\StandaloneWindows64"
BUNDLE = os.path.join(AA, "location-settlement-data_assets_all.bundle")
TARGET = "Assets/Content/Generated/Plots/playerhousebase_02/playerhousebase_02_Runtime.prefab"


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
    r = qrot(pq, sp)
    pos = (pp[0] + r[0], pp[1] + r[1], pp[2] + r[2])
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

    def get(o):
        if o is None:
            return None
        try:
            return o.read()
        except Exception:
            return None

    root = get(env.container.container_dict.get(TARGET))
    root_tr = get(root.m_Transform)
    identity = ((0, 0, 0), (0.0, 0.0, 0.0, 1.0), (1, 1, 1))

    def acc_meshes(tr, parent, acc, depth=0):
        if tr is None or depth > 32:
            return
        lp, lq, ls = tr.m_LocalPosition, tr.m_LocalRotation, tr.m_LocalScale
        world = compose(parent, ((lp.x, lp.y, lp.z), (lq.x, lq.y, lq.z, lq.w), (ls.x, ls.y, ls.z)))
        go = get(tr.m_GameObject) if tr.m_GameObject else None
        if go is not None:
            for comp in go.m_Component:
                p = comp.component if hasattr(comp, "component") else comp
                c = get(p)
                if c is None:
                    continue
                if c.__class__.__name__ == "MeshFilter" and getattr(c, "m_Mesh", None):
                    try:
                        aabb = get(c.m_Mesh).m_LocalAABB
                        ctr = aabb.m_Center if hasattr(aabb, "m_Center") else aabb["m_Center"]
                        ext = aabb.m_Extent if hasattr(aabb, "m_Extent") else aabb["m_Extent"]
                        for sx in (-1, 1):
                            for sy in (-1, 1):
                                for sz in (-1, 1):
                                    local = (
                                        (ctr.x + sx * ext.x) * world[2][0],
                                        (ctr.y + sy * ext.y) * world[2][1],
                                        (ctr.z + sz * ext.z) * world[2][2],
                                    )
                                    r = qrot(world[1], local)
                                    pt = (world[0][0] + r[0], world[0][1] + r[1], world[0][2] + r[2])
                                    for i in range(3):
                                        acc[0][i] = min(acc[0][i], pt[i])
                                        acc[1][i] = max(acc[1][i], pt[i])
                    except Exception:
                        pass
        for ch in getattr(tr, "m_Children", []) or []:
            c2 = get(ch)
            if c2 is not None:
                acc_meshes(c2, world, acc, depth + 1)

    groups = []
    for top in getattr(root_tr, "m_Children", []) or []:
        t = get(top)
        tgo = get(t.m_GameObject)
        top_world = compose(
            identity,
            (
                (t.m_LocalPosition.x, t.m_LocalPosition.y, t.m_LocalPosition.z),
                (t.m_LocalRotation.x, t.m_LocalRotation.y, t.m_LocalRotation.z, t.m_LocalRotation.w),
                (t.m_LocalScale.x, t.m_LocalScale.y, t.m_LocalScale.z),
            ),
        )
        if tgo.m_Name not in ("Interactive", "Root", "Obbs", "Water", "RootColliders"):
            continue
        for ch in getattr(t, "m_Children", []) or []:
            c = get(ch)
            if c is None:
                continue
            cgo = get(c.m_GameObject)
            cw = compose(
                top_world,
                (
                    (c.m_LocalPosition.x, c.m_LocalPosition.y, c.m_LocalPosition.z),
                    (c.m_LocalRotation.x, c.m_LocalRotation.y, c.m_LocalRotation.z, c.m_LocalRotation.w),
                    (c.m_LocalScale.x, c.m_LocalScale.y, c.m_LocalScale.z),
                ),
            )
            acc = [[1e9] * 3, [-1e9] * 3]
            acc_meshes(c, cw, acc)
            if acc[0][0] > 1e8:
                continue
            groups.append(
                {
                    "group": tgo.m_Name,
                    "name": cgo.m_Name,
                    "origin": [round(v, 3) for v in cw[0]],
                    "min": [round(v, 3) for v in acc[0]],
                    "max": [round(v, 3) for v in acc[1]],
                    "size": [round(acc[1][i] - acc[0][i], 3) for i in range(3)],
                }
            )
    groups.sort(key=lambda g: (g["group"], -g["size"][0]))
    with open("out/rea_mansion_bounds.json", "w", encoding="utf-8") as fh:
        json.dump(groups, fh, ensure_ascii=False, indent=1)
    print("groups", len(groups))
    for g in groups:
        print("%-10s %-52s size=%s origin=%s" % (g["group"], g["name"][:52], g["size"], g["origin"]))


if __name__ == "__main__":
    main()
