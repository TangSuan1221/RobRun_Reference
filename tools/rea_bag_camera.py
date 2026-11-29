"""REA: inspect SkinCenter bag preview cameras (position, lens, framing)."""
import json
import os

import UnityPy

UnityPy.config.FALLBACK_UNITY_VERSION = "6000.3.18f1"
AA = r"C:\game\steamapps\common\Rob Run\ROB RUN_Data\StreamingAssets\aa\StandaloneWindows64"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "out")
BUNDLE = "space-global_scenes_all.bundle"

TARGETS = {
    "MaleBag_Camera", "FemaleBag_Camera", "MaleBag_PackPreview_Camera", "FemaleBag_PackPreview_Camera",
    "MaleBag_BattlePassPreview_Camera", "FemaleBag_BattlePassPreview_Camera",
    "CamMaleBag", "CamFemaleBag", "CamMaleBagKeychain", "CamFemaleBagKeychain",
}


def qmul(a, b):
    ax, ay, az, aw = a; bx, by, bz, bw = b
    return (aw * bx + ax * bw + ay * bz - az * by,
            aw * by - ax * bz + ay * bw + az * bx,
            aw * bz + ax * by - ay * bx + az * bw,
            aw * bw - ax * bx - ay * by - az * bz)


def qrot(q, v):
    x, y, z, w = q; vx, vy, vz = v
    tx = 2 * (y * vz - z * vy); ty = 2 * (z * vx - x * vz); tz = 2 * (x * vy - y * vx)
    return (vx + w * tx + (y * tz - z * ty), vy + w * ty + (z * tx - x * tz), vz + w * tz + (x * ty - y * tx))


def main():
    env = UnityPy.load(os.path.join(AA, BUNDLE))
    objs = {o.path_id: o for o in env.objects}

    def tree(pid):
        return objs[pid].read_typetree()

    gos = {}
    for pid, o in objs.items():
        if o.type.name == "GameObject":
            try:
                n = o.read().m_Name
            except Exception:  # noqa: BLE001
                continue
            if n in TARGETS:
                gos[pid] = n
    print("found gameobjects", len(gos))

    # transforms
    tr_by_go = {}
    for pid, o in objs.items():
        if o.type.name == "Transform":
            try:
                t = o.read_typetree()
            except Exception:  # noqa: BLE001
                continue
            go = (t.get("m_GameObject") or {}).get("m_PathID")
            tr_by_go[go] = (pid, t)

    def world(pid, d=0):
        t = tree(pid)
        p = t["m_LocalPosition"]; q = t["m_LocalRotation"]; s = t["m_LocalScale"]
        pos = (p["x"] * s["x"], p["y"] * s["y"], p["z"] * s["z"])
        rot = (q["x"], q["y"], q["z"], q["w"])
        f = (t.get("m_Father") or {}).get("m_PathID")
        if f and d < 30:
            fp, fr = world(f, d + 1)
            pos = qrot(fr, pos); pos = (pos[0] + fp[0], pos[1] + fp[1], pos[2] + fp[2]); rot = qmul(fr, rot)
        return pos, rot

    for go_pid, name in gos.items():
        go = tree(go_pid)
        print("\n===", name, "pid", go_pid)
        comps = go.get("m_Component") or []
        for c in comps:
            cpid = (c.get("component") or c.get("m_Component") or {}).get("m_PathID")
            if not cpid or cpid not in objs:
                continue
            o = objs[cpid]
            if o.type.name == "Transform":
                if cpid in tr_by_go:
                    pos, rot = world(cpid)
                    print(" Transform world pos cm", [round(v * 100, 2) for v in pos], "rot", [round(v, 4) for v in rot])
            elif o.type.name == "MonoBehaviour":
                try:
                    t = o.read_typetree()
                except Exception:  # noqa: BLE001
                    continue
                keys = [k for k in t if any(s in k.lower() for s in ("lens", "field", "ortho", "follow", "look", "priority", "clip", "fov"))]
                if keys:
                    print(" MB", o.path_id, {k: t[k] for k in keys})
            elif o.type.name == "Camera":
                t = o.read_typetree()
                print(" Camera", {k: t.get(k) for k in ("orthographic", "orthographic size", "field of view", "near clip plane", "far clip plane", "m_Orthographic", "m_FieldOfView", "m_NearClip", "m_FarClip")})


if __name__ == "__main__":
    main()
