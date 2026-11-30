"""REA: mansion (playerhousebase_02) full anchor extraction.

Outputs:
  out/rea_mansion_tree.tsv   - every node: depth, path, name, world xyz, yaw, comps
  out/rea_mansion_slots.json - resolved slot references (Doors / Blinds / Containers / interactables)
"""
import json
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

    def get(obj):
        if obj is None:
            return None
        try:
            return obj.read()
        except Exception:
            return None

    ptr = env.container.container_dict.get(TARGET)
    root = get(ptr)
    root_tr = get(root.m_Transform)

    rows = []
    pid2node = {}  # any path_id -> node index
    comp_pid2node = {}
    view_box = {}

    def walk(tr, parent, path, depth):
        if tr is None or depth > 32:
            return
        lp, lq, ls = tr.m_LocalPosition, tr.m_LocalRotation, tr.m_LocalScale
        world = compose(parent, ((lp.x, lp.y, lp.z), (lq.x, lq.y, lq.z, lq.w), (ls.x, ls.y, ls.z)))
        go = get(tr.m_GameObject) if tr.m_GameObject else None
        gname = go.m_Name if go else "?"
        comps = []
        if go is not None:
            for comp in go.m_Component:
                p = comp.component if hasattr(comp, "component") else comp
                cn = "?"
                try:
                    c = get(p)
                    cn = c.__class__.__name__ if c is not None else "?"
                except Exception:
                    pass
                comps.append(cn)
                comp_pid2node.setdefault(p.path_id, len(rows))
                if "view" not in view_box:
                    try:
                        tt = p.read_typetree()
                        ks = [str(k) for k in tt.keys()]
                        if any("StorageRoomIdsBySlotIndex" in k for k in ks):
                            view_box["view"] = tt
                    except Exception:
                        pass
        idx = len(rows)
        if tr.m_GameObject:
            pid2node.setdefault(tr.m_GameObject.path_id, idx)
        rows.append(
            {
                "path": (path + "/" + gname) if path else gname,
                "name": gname,
                "depth": depth,
                "world": [round(v, 4) for v in world[0]],
                "yaw": yaw_deg(world[1]),
                "scale": [round(v, 4) for v in world[2]],
                "comps": comps,
                "go_pid": tr.m_GameObject.path_id if tr.m_GameObject else 0,
            }
        )
        full = rows[idx]["path"]
        for ch in getattr(tr, "m_Children", []) or []:
            walk(get(ch), world, full, depth + 1)

    walk(root_tr, ((0, 0, 0), (0.0, 0.0, 0.0, 1.0), (1, 1, 1)), "", 0)

    with open("out/rea_mansion_tree.tsv", "w", encoding="utf-8") as fh:
        fh.write("depth\tworld_x\tworld_y\tworld_z\tyaw\tname\tcomps\tpath\n")
        for r in rows:
            fh.write(
                "%d\t%.4f\t%.4f\t%.4f\t%.1f\t%s\t%s\t%s\n"
                % (r["depth"], r["world"][0], r["world"][1], r["world"][2], r["yaw"], r["name"], "|".join(r["comps"]), r["path"])
            )

    # PlotMainBuildingView typetree captured during the walk
    view = view_box.get("view")

    def node_of(pid):
        i = comp_pid2node.get(pid)
        if i is None:
            i = pid2node.get(pid)
        if i is None:
            return {"resolved": False, "pid": pid}
        r = rows[i]
        return {
            "resolved": True,
            "pid": pid,
            "name": r["name"],
            "path": r["path"],
            "world": r["world"],
            "yaw": r["yaw"],
        }

    out = {"prefab": TARGET, "node_count": len(rows), "slots": {}}
    if view:
        for key in ("Doors", "WindowBlinds", "PlotContainersView", "KinematicObjectsControllers"):
            lst = view.get(key) or []
            out["slots"][key] = [node_of(e["m_PathID"]) for e in lst]
        for key in (
            "LocationPlanningBoardView",
            "LocationMailboxView",
            "CarBenchView",
            "BuilderPanelView",
            "LaptopView",
            "MoneyWorkbenchView",
            "CustomizationInteractionView",
            "DefenseBlockView",
            "PresentationCamera",
        ):
            e = view.get(key)
            if isinstance(e, dict) and "m_PathID" in e:
                out["slots"][key] = node_of(e["m_PathID"])
        for key in (
            "<StorageRoomIdsBySlotIndex>k__BackingField",
            "<ShelvingRoomIdsBySlotIndex>k__BackingField",
            "<FirstAidCabinetRoomIdsBySlotIndex>k__BackingField",
            "<CargoWorkbenchRoomIdsBySlotIndex>k__BackingField",
            "<CollectionTableRoomIdsBySlotIndex>k__BackingField",
        ):
            out.setdefault("slot_arrays", {})[key] = view.get(key)
        out["doors_with_blinds"] = [
            {
                "door": node_of(p["DoorView"]["m_PathID"])["path"] if isinstance(p.get("DoorView"), dict) else None,
                "blind": node_of(p["WindowBlindsView"]["m_PathID"])["path"] if isinstance(p.get("WindowBlindsView"), dict) else None,
            }
            for p in (view.get("DoorsWithBlinds") or [])
        ]
        out["ak_rooms"] = len(view.get("AkRooms") or [])
        out["ak_portals"] = len(view.get("AkPortals") or [])
        out["grass_obbs"] = view.get("GrassObbs")

    with open("out/rea_mansion_slots.json", "w", encoding="utf-8") as fh:
        json.dump(out, fh, ensure_ascii=False, indent=1)
    print("tree rows", len(rows), "view found", view is not None)
    print("saved out/rea_mansion_tree.tsv and out/rea_mansion_slots.json")


if __name__ == "__main__":
    main()
