"""REA: mansion colliders + interaction anchors.

Outputs:
  out/rea_mansion_colliders.tsv  depth  path  name  comp  wx wy wz  sx sy sz  yaw
  out/rea_mansion_anchors.tsv    kind  path  name  wx wy wz  yaw  parent2
"""
import csv
import math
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


def yaw_deg(q):
    x, y, z, w = q
    return round(math.degrees(math.atan2(2 * (w * y + x * z), 1 - 2 * (y * y + x * x))), 1)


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

    colliders = []
    anchors = []
    interesting = ("InteractPosition", "HintPosition", "MarkerParent", "MarkerRoot", "HidingObject", "CameraObstacle")

    def walk(tr, parent, path, depth):
        if tr is None or depth > 32:
            return
        lp, lq, ls = tr.m_LocalPosition, tr.m_LocalRotation, tr.m_LocalScale
        world = compose(parent, ((lp.x, lp.y, lp.z), (lq.x, lq.y, lq.z, lq.w), (ls.x, ls.y, ls.z)))
        go = get(tr.m_GameObject) if tr.m_GameObject else None
        gname = go.m_Name if go else "?"
        full = (path + "/" + gname) if path else gname
        parts = full.split("/")
        cat = parts[1] if len(parts) > 1 else ""
        cat2 = parts[2] if len(parts) > 2 else ""

        if gname in interesting:
            anchors.append([cat2 or cat, full, gname, round(world[0][0], 3), round(world[0][1], 3), round(world[0][2], 3), yaw_deg(world[1]), cat2])

        if go is not None:
            for comp in go.m_Component:
                p = comp.component if hasattr(comp, "component") else comp
                c = get(p)
                if c is None:
                    continue
                cn = c.__class__.__name__
                if cn in ("BoxCollider", "CapsuleCollider", "SphereCollider"):
                    try:
                        ctr = c.m_Center
                        sz = c.m_Size if hasattr(c, "m_Size") else c.m_Radius
                        if hasattr(sz, "x") and hasattr(sz, "y") and hasattr(sz, "z"):
                            size = (sz.x, sz.y, sz.z)
                        else:
                            r = float(sz)
                            size = (2 * r, 2 * r, 2 * r)
                        cw = compose(
                            world,
                            ((ctr.x, ctr.y, ctr.z), (0.0, 0.0, 0.0, 1.0), (1, 1, 1)),
                        )
                        wsize = (size[0] * world[2][0], size[1] * world[2][1], size[2] * world[2][2])
                        colliders.append(
                            [
                                depth,
                                cat2 or cat,
                                full,
                                gname,
                                cn,
                                round(cw[0][0], 3),
                                round(cw[0][1], 3),
                                round(cw[0][2], 3),
                                round(wsize[0], 3),
                                round(wsize[1], 3),
                                round(wsize[2], 3),
                                yaw_deg(world[1]),
                            ]
                        )
                    except Exception:
                        pass

        for ch in getattr(tr, "m_Children", []) or []:
            c2 = get(ch)
            if c2 is not None:
                walk(c2, world, full, depth + 1)

    walk(root_tr, ((0, 0, 0), (0.0, 0.0, 0.0, 1.0), (1, 1, 1)), "", 0)

    with open("out/rea_mansion_colliders.tsv", "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh, delimiter="\t")
        w.writerow(["depth", "group", "path", "name", "comp", "wx", "wy", "wz", "sx", "sy", "sz", "yaw"])
        w.writerows(colliders)
    with open("out/rea_mansion_anchors.tsv", "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh, delimiter="\t")
        w.writerow(["group", "path", "name", "wx", "wy", "wz", "yaw", "group2"])
        w.writerows(anchors)
    print("colliders", len(colliders), "anchors", len(anchors))


if __name__ == "__main__":
    main()
