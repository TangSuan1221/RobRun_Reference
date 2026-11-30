"""REA: dump full hierarchy + world transforms + components of playerhousebase_02_Runtime (Mansion)."""
import json
import os
import sys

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
    import math
    return round(math.degrees(math.atan2(2 * (w * y + x * z), 1 - 2 * (y * y + x * x))), 1)


def main():
    env = UnityPy.load(BUNDLE)
    print("bundle loaded")

    def get(obj):
        if obj is None:
            return None
        try:
            return obj.read()
        except Exception:
            return None

    ptr = env.container.container_dict.get(TARGET)
    if ptr is None:
        print("TARGET NOT FOUND; listing matching containers")
        for k in env.container.container_dict.keys():
            if "playerhouse" in k:
                print("  ", k)
        return
    root = get(ptr)
    print("root", root.m_Name)

    nodes = []

    def walk(tr, parent, path, depth):
        if tr is None or depth > 24:
            return
        lp, lq, ls = tr.m_LocalPosition, tr.m_LocalRotation, tr.m_LocalScale
        world = compose(
            parent,
            ((lp.x, lp.y, lp.z), (lq.x, lq.y, lq.z, lq.w), (ls.x, ls.y, ls.z)),
        )
        go = get(tr.m_GameObject) if tr.m_GameObject else None
        gname = go.m_Name if go else "?"
        comps = []
        if go is not None:
            for comp in go.m_Component:
                p = comp.component if hasattr(comp, "component") else comp
                c = get(p)
                if c is None:
                    continue
                cn = c.__class__.__name__
                comps.append(cn)
        full = path + "/" + gname if path else gname
        active = getattr(go, "m_IsActive", None) if go is not None else None
        nodes.append(
            {
                "path": full,
                "name": gname,
                "depth": depth,
                "active": active,
                "local": [round(v, 4) for v in (lp.x, lp.y, lp.z)],
                "world": [round(v, 4) for v in world[0]],
                "yaw": yaw_deg(world[1]),
                "scale": [round(v, 4) for v in world[2]],
                "comps": comps,
            }
        )
        for ch in getattr(tr, "m_Children", []) or []:
            walk(get(ch), world, full, depth + 1)

    identity = ((0, 0, 0), (0.0, 0.0, 0.0, 1.0), (1, 1, 1))
    root_tr = get(root.m_Transform)
    walk(root_tr, identity, "", 0)
    print("nodes", len(nodes))

    # also dump PlotMainBuildingView typetree if attached to root or any node
    view_dump = {}
    if root_tr is not None:
        stack = [root_tr]
        while stack:
            tr = stack.pop()
            go = get(tr.m_GameObject) if tr.m_GameObject else None
            if go is not None:
                for comp in go.m_Component:
                    p = comp.component if hasattr(comp, "component") else comp
                    try:
                        tt = p.read_typetree()
                    except Exception:
                        continue
                    script = tt.get("m_Script")
                    if script is None:
                        continue
                    key = go.m_Name
                    if "RoomIdsBySlotIndex" in json.dumps([str(k) for k in tt.keys()]):
                        view_dump[key] = tt
            for ch in getattr(tr, "m_Children", []) or []:
                c = get(ch)
                if c is not None:
                    stack.append(c)

    os.makedirs("out", exist_ok=True)
    with open("out/rea_mansion_hier.json", "w", encoding="utf-8") as fh:
        json.dump({"prefab": TARGET, "nodes": nodes}, fh, ensure_ascii=False, indent=1)
    with open("out/rea_mansion_view.json", "w", encoding="utf-8") as fh:
        json.dump(view_dump, fh, ensure_ascii=False, indent=1)
    print("saved out/rea_mansion_hier.json nodes=", len(nodes), " views=", len(view_dump))


if __name__ == "__main__":
    main()
