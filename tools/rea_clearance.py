"""REA: measure character skeleton clearances around the bag joint (male/female)."""
import json
import math
import os

import UnityPy

UnityPy.config.FALLBACK_UNITY_VERSION = "6000.3.18f1"
AA = r"C:\game\steamapps\common\Rob Run\ROB RUN_Data\StreamingAssets\aa\StandaloneWindows64"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "out")
BUNDLE = "character_assets_.bundle"


def qmul(a, b):
    ax, ay, az, aw = a
    bx, by, bz, bw = b
    return (
        aw * bx + ax * bw + ay * bz - az * by,
        aw * by - ax * bz + ay * bw + az * bx,
        aw * bz + ax * by - ay * bx + az * bw,
        aw * bw - ax * bx - ay * by - az * bz,
    )


def qrot(q, v):
    x, y, z, w = q
    vx, vy, vz = v
    # t = 2 * cross(q.xyz, v)
    tx = 2 * (y * vz - z * vy)
    ty = 2 * (z * vx - x * vz)
    tz = 2 * (x * vy - y * vx)
    return (
        vx + w * tx + (y * tz - z * ty),
        vy + w * ty + (z * tx - x * tz),
        vz + w * tz + (x * ty - y * tx),
    )


def main():
    env = UnityPy.load(os.path.join(AA, BUNDLE))
    objs = {o.path_id: o for o in env.objects}

    def tree(pid):
        return objs[pid].read_typetree()

    # index transforms by gameobject name
    transforms = {}
    for pid, o in objs.items():
        if o.type.name != "Transform":
            continue
        try:
            t = o.read_typetree()
        except Exception:  # noqa: BLE001
            continue
        go = (t.get("m_GameObject") or {}).get("m_PathID")
        if go in objs:
            try:
                name = tree(go).get("m_Name")
            except Exception:  # noqa: BLE001
                continue
            transforms.setdefault(name, []).append((pid, t))

    def world_of(pid, depth=0):
        """compose local TRS up the parent chain."""
        t = tree(pid)
        p = t.get("m_LocalPosition") or {"x": 0, "y": 0, "z": 0}
        q = t.get("m_LocalRotation") or {"x": 0, "y": 0, "z": 0, "w": 1}
        s = t.get("m_LocalScale") or {"x": 1, "y": 1, "z": 1}
        pos = (p["x"] * s["x"], p["y"] * s["y"], p["z"] * s["z"])
        rot = (q["x"], q["y"], q["z"], q["w"])
        father = (t.get("m_Father") or {}).get("m_PathID")
        if father and depth < 30:
            fp, fr = world_of(father, depth + 1)
            pos = qrot(fr, pos)
            pos = (pos[0] + fp[0], pos[1] + fp[1], pos[2] + fp[2])
            rot = qmul(fr, rot)
        return pos, rot

    # find customization views
    views = []
    for o in env.objects:
        if o.type.name != "MonoBehaviour":
            continue
        try:
            t = o.read_typetree()
        except Exception:  # noqa: BLE001
            continue
        if "_bagPlaceholder" in t and "_keychainPlaceholder" in t:
            go = (t.get("m_GameObject") or {}).get("m_PathID")
            views.append((o.path_id, go, t))
    print("views", len(views))

    for pid, go, t in views:
        name = tree(go).get("m_Name") if go in objs else "?"
        bag_ptr = (t.get("_bagPlaceholder") or {}).get("m_PathID")
        bag_t = tree(bag_ptr)
        bag_jnt_pid = (bag_t.get("m_Father") or {}).get("m_PathID")
        bag_jnt_world, _ = world_of(bag_ptr)
        bag_jnt_name = tree((tree(bag_jnt_pid).get("m_GameObject") or {}).get("m_PathID")).get("m_Name")
        print("\n=== view", name, "pid", pid)
        print("bag_placeholder world cm", [round(v * 100, 2) for v in bag_jnt_world])
        print("parent", bag_jnt_name)
        for bone in ("M_hips_jnt", "M_spine_1_jnt", "M_spine_2_jnt", "M_spine_3_jnt",
                     "M_neck_jnt", "M_head_1_jnt", "M_upperarm_l_jnt", "M_upperarm_r_jnt",
                     "M_lowerarm_l_jnt", "M_lowerarm_r_jnt", "M_hand_l_jnt", "M_hand_r_jnt",
                     "M_thigh_l_jnt", "M_thigh_r_jnt", "M_calf_l_jnt", "M_calf_r_jnt"):
            if bone in transforms:
                bp, _ = world_of(transforms[bone][0][0])
                rel = [round((bp[i] - bag_jnt_world[i]) * 100, 2) for i in range(3)]
                print(f"{bone:20s} world={[round(v*100,2) for v in bp]} rel_bag={rel}")
            else:
                print(f"{bone:20s} MISSING")


if __name__ == "__main__":
    main()
