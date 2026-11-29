"""REA: dump bag preview camera transforms/lenses from scene bundle."""
import json
import os
import re

import UnityPy

UnityPy.config.FALLBACK_UNITY_VERSION = "6000.3.18f1"
AA = r"C:\game\steamapps\common\Rob Run\ROB RUN_Data\StreamingAssets\aa\StandaloneWindows64"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "out")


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
    bundle = os.path.join(AA, "space-global_scenes_all.bundle")
    env = UnityPy.load(bundle)
    objs = {o.path_id: o for o in env.objects}

    def tree(pid):
        return objs[pid].read_typetree()

    tr_by_go = {}
    for pid, o in objs.items():
        if o.type.name == "Transform":
            try:
                t = o.read_typetree()
            except Exception:  # noqa: BLE001
                continue
            tr_by_go[(t.get("m_GameObject") or {}).get("m_PathID")] = pid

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

    result = {}
    for pid, o in objs.items():
        if o.type.name != "GameObject":
            continue
        try:
            go = o.read()
            name = go.m_Name
        except Exception:  # noqa: BLE001
            continue
        if not re.search(r"(Male|Female)Bag", name):
            continue
        tpid = tr_by_go.get(pid)
        pos = rot = None
        if tpid:
            pos, rot = world(tpid)
        comps = []
        for pair in (go.m_Component or []):
            cpid = getattr(pair, "component", None)
            cpid = getattr(cpid, "m_PathID", None) if cpid is not None else None
            if not cpid or cpid not in objs:
                continue
            co = objs[cpid]
            entry = {"type": co.type.name, "pid": cpid}
            if co.type.name == "MonoBehaviour":
                try:
                    t = co.read_typetree()
                except Exception:  # noqa: BLE001
                    t = {}
                if "m_Lens" in t:
                    entry["lens"] = t["m_Lens"]
                    entry["priority"] = t.get("m_Priority")
                    entry["follow"] = t.get("m_Follow")
                    entry["lookat"] = t.get("m_LookAt")
                elif "m_FieldOfView" in t:
                    entry["camera"] = {k: t.get(k) for k in ("m_Orthographic", "m_OrthographicSize", "m_FieldOfView", "m_NearClip", "m_FarClip")}
            elif co.type.name == "Camera":
                try:
                    t = co.read_typetree()
                except Exception:  # noqa: BLE001
                    t = {}
                entry["camera"] = {k: t.get(k) for k in ("orthographic", "orthographic size", "field of view", "near clip plane", "far clip plane", "m_Orthographic", "m_OrthographicSize", "m_FieldOfView", "m_NearClip", "m_FarClip")}
            comps.append(entry)
        result[name] = {"pos_m": [round(v, 4) for v in pos] if pos else None,
                        "rot": [round(v, 4) for v in rot] if rot else None,
                        "components": comps}
        print("\n===", name)
        print(" pos cm", [round(v * 100, 1) for v in pos] if pos else None, "rot", result[name]["rot"])
        for c in comps:
            print(" ", c)

    json.dump(result, open(os.path.join(OUT, "rea_bag_cameras.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
