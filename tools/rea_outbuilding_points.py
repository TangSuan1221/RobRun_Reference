"""Extract outbuilding interaction points, slot counts, and animated objects from prefabs."""
import json
import os

import UnityPy

UnityPy.config.FALLBACK_UNITY_VERSION = "6000.3.18f1"
AA = r"C:\game\steamapps\common\Rob Run\ROB RUN_Data\StreamingAssets\aa\StandaloneWindows64"
BUNDLE = os.path.join(AA, "location-settlement-data_assets_all.bundle")
OUT = "out/rea_outbuilding_points.json"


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
    with open("out/loc_keymap.json", encoding="utf-8") as fh:
        keymap = json.load(fh)
    with open("out/loc_en.json", encoding="utf-8") as fh:
        loc = json.load(fh)

    env = UnityPy.load(BUNDLE)
    targets = [
        path
        for path in env.container.container_dict
        if "/outbuilding_" in path and path.endswith("_Runtime.prefab") and "_map" not in path
    ]
    targets.sort()
    results = []

    def resolve_name(tree):
        ls = tree.get("Name")
        if not isinstance(ls, dict):
            return None, None
        key_id = None
        try:
            key_id = ls.get("m_TableEntryReference", {}).get("m_KeyId")
        except Exception:
            pass
        if key_id is None:
            return None, None
        key = keymap.get(str(key_id))
        text = loc.get(key) if key else None
        return key, text

    def find_obj(path_id):
        return next((o for o in env.objects if o.path_id == path_id), None)

    def world_for_gameobject_ptr(ptr):
        try:
            c = ptr.read()
            go = c.m_GameObject.read()
            return world_for_transform_ptr(go.m_Transform)
        except Exception:
            return None

    def world_for_transform_ptr(ptr):
        try:
            t = ptr.read()
        except Exception:
            return None
        local = (
            (t.m_LocalPosition.x, t.m_LocalPosition.y, t.m_LocalPosition.z),
            (t.m_LocalRotation.x, t.m_LocalRotation.y, t.m_LocalRotation.z, t.m_LocalRotation.w),
            (t.m_LocalScale.x, t.m_LocalScale.y, t.m_LocalScale.z),
        )
        world = compose(((0, 0, 0), (0.0, 0.0, 0.0, 1.0), (1, 1, 1)), local)
        try:
            father_ptr = t.m_Father
            while father_ptr and getattr(father_ptr, "path_id", 0):
                ft = father_ptr.read()
                local = (
                    (ft.m_LocalPosition.x, ft.m_LocalPosition.y, ft.m_LocalPosition.z),
                    (ft.m_LocalRotation.x, ft.m_LocalRotation.y, ft.m_LocalRotation.z, ft.m_LocalRotation.w),
                    (ft.m_LocalScale.x, ft.m_LocalScale.y, ft.m_LocalScale.z),
                )
                world = compose(compose(((0, 0, 0), (0.0, 0.0, 0.0, 1.0), (1, 1, 1)), local), world)
                father_ptr = ft.m_Father
        except Exception:
            pass
        return world

    for path in targets:
        root = env.container.container_dict[path].read()
        root_ptr = root.m_Transform
        root_tr = root_ptr.read()
        identity = ((0, 0, 0), (0.0, 0.0, 0.0, 1.0), (1, 1, 1))
        lp, lq, ls = root_tr.m_LocalPosition, root_tr.m_LocalRotation, root_tr.m_LocalScale
        root_world = compose(identity, ((lp.x, lp.y, lp.z), (lq.x, lq.y, lq.z, lq.w), (ls.x, ls.y, ls.z)))

        world_by_id = {}
        rows = []
        stack = [(root_tr, root_world, root_ptr.path_id)]
        while stack:
            tr, world, tr_id = stack.pop()
            world_by_id[tr_id] = world
            go = tr.m_GameObject.read() if tr.m_GameObject else None
            gname = go.m_Name if go else "?"
            if go:
                for comp in go.m_Component:
                    p = comp.component if hasattr(comp, "component") else comp
                    try:
                        tree = p.read_typetree()
                    except Exception:
                        continue
                    keys = set(tree.keys())
                    rec = {"kind": None, "gameobject": gname}
                    if any("StorageRoomIdsBySlotIndex" in k for k in keys) and any(
                        "CargoProductionRoomIdsBySlotIndex" in k for k in keys
                    ):
                        rec["kind"] = "PlotOutbuildingView"
                        for key in keys:
                            if "RoomIdsBySlotIndex" in key and isinstance(tree[key], list):
                                clean = key.replace("<", "").replace(">", "").replace("k__BackingField", "")
                                rec[clean] = len(tree[key])
                        for ref in ("CarBenchView", "HelicopterBenchView", "BuilderPanelView", "DefenseBlockView", "MethLaboratoryView"):
                            val = tree.get(ref)
                            rec[ref] = bool(isinstance(val, dict) and val.get("m_PathID"))
                            if isinstance(val, dict) and val.get("m_PathID"):
                                w = world_for_gameobject_ptr(find_obj(val["m_PathID"]))
                                if w:
                                    rec[ref + "_pos"] = [round(v, 3) for v in w[0]]
                        rec["Doors"] = len(tree.get("Doors") or [])
                        rec["KinematicObjectsControllers"] = len(tree.get("KinematicObjectsControllers") or [])
                    elif "KinematicObjects" in keys and "InteractPoint" in keys and "Name" in keys:
                        rec["kind"] = "KinematicObjectsController"
                        key, text = resolve_name(tree)
                        rec["name_key"] = key
                        rec["name_text"] = text
                        rec["parts"] = []
                        for item in tree.get("KinematicObjects") or []:
                            try:
                                view = item.get("View")
                                if isinstance(view, dict):
                                    c = next((o for o in env.objects if o.path_id == view["m_PathID"]), None)
                                    if c is not None:
                                        pt = c.read_typetree()
                                        gop = pt.get("m_GameObject")
                                        if isinstance(gop, dict):
                                            goo = next((o for o in env.objects if o.path_id == gop["m_PathID"]), None)
                                            if goo is not None:
                                                rec["parts"].append(goo.read().m_Name)
                            except Exception:
                                pass
                        ip = tree.get("InteractPoint")
                        if isinstance(ip, dict):
                            w = world_for_transform_ptr(env.objects_by_path_id(ip["m_PathID"]) if hasattr(env, "objects_by_path_id") else next((o for o in env.objects if o.path_id == ip.get("m_PathID")), None))
                            if w:
                                rec["interact_point"] = [round(v, 3) for v in w[0]]
                        rec["character_target"] = bool(isinstance(tree.get("CharacterTargetObjectView"), dict) and tree["CharacterTargetObjectView"].get("m_PathID"))
                        rec["vehicle_target"] = bool(isinstance(tree.get("VehicleTargetObjectView"), dict) and tree["VehicleTargetObjectView"].get("m_PathID"))
                    elif any("DoorPartViews" in k for k in keys) and any("OpenForwardAnimation" in k for k in keys):
                        rec["kind"] = "DoorEntityView"
                        rec["forward_animation"] = bool(isinstance(tree.get("<OpenForwardAnimation>k__BackingField") or tree.get("OpenForwardAnimation"), dict))
                        rec["backward_animation"] = bool(isinstance(tree.get("<OpenBackwardAnimation>k__BackingField") or tree.get("OpenBackwardAnimation"), dict))
                        rec["blind"] = bool(tree.get("<IsBlind>k__BackingField") or tree.get("IsBlind"))
                        mp = tree.get("<MarkerParent>k__BackingField") or tree.get("MarkerParent")
                        if isinstance(mp, dict):
                            w = world_for_transform_ptr(find_obj(mp.get("m_PathID")))
                            if w:
                                rec["marker_pos"] = [round(v, 3) for v in w[0]]
                    elif any("LabSmokeParent" in k for k in keys):
                        rec["kind"] = "MethLaboratoryView"
                        sp = tree.get("<LabSmokeParent>k__BackingField") or tree.get("LabSmokeParent")
                        rec["smoke_parent"] = bool(isinstance(sp, dict))
                        if isinstance(sp, dict):
                            w = world_for_transform_ptr(find_obj(sp.get("m_PathID")))
                            if w:
                                rec["smoke_parent_pos"] = [round(v, 3) for v in w[0]]
                    elif any("DoorAnimation" in k for k in keys) and any("WorkingState" in k for k in keys):
                        rec["kind"] = "CargoChargeWorkbenchView"
                        rec["door_animation"] = bool(isinstance(tree.get("<DoorAnimation>k__BackingField") or tree.get("DoorAnimation"), dict))
                        rec["working_state"] = bool(isinstance(tree.get("<WorkingState>k__BackingField") or tree.get("WorkingState"), dict))
                        rec["slot_count"] = len(tree.get("<Slots>k__BackingField") or tree.get("Slots") or [])
                    elif any("TimerParent" in k for k in keys) and any("CargoSlotViews" in k for k in keys):
                        rec["kind"] = "CargoProductionWorkbenchView"
                        rec["timer_parent"] = bool(isinstance(tree.get("<TimerParent>k__BackingField") or tree.get("TimerParent"), dict))
                        rec["sound_emitter"] = bool(isinstance(tree.get("<SoundEmitter>k__BackingField") or tree.get("SoundEmitter"), dict))
                        rec["cargo_slots"] = len(tree.get("<CargoSlotViews>k__BackingField") or tree.get("CargoSlotViews") or [])
                    elif any("_animation" in k for k in keys) and any("MarkerParent" in k for k in keys) and any("TargetObjectView" in k for k in keys):
                        rec["kind"] = "StorageBoxView"
                        rec["animation"] = bool(isinstance(tree.get("_animation"), dict))
                    elif any("_animation" in k for k in keys) and any("CargoParent" in k for k in keys):
                        rec["kind"] = "ShelvingEntityView"
                        rec["animation"] = bool(isinstance(tree.get("_animation"), dict))
                    elif any("SlotsUpgradeContents" in k for k in keys) and any("MarkerRoot" in k for k in keys) and any("TargetObjectView" in k for k in keys):
                        rec["kind"] = "CollectionTableView"
                        rec["slot_count"] = len(tree.get("<SlotsUpgradeContents>k__BackingField") or tree.get("SlotsUpgradeContents") or [])
                    elif any("Status" in k for k in keys) and any("_markerPosition" in k for k in keys):
                        rec["kind"] = "PlotDefenseBlockView"
                        mp = tree.get("_markerPosition")
                        if isinstance(mp, dict):
                            rec["marker_local"] = [round(mp.get("x", 0), 3), round(mp.get("y", 0), 3), round(mp.get("z", 0), 3)]
                    elif any("MarkerRoot" in k for k in keys) and any("TargetObjectView" in k for k in keys) and "builderpanel" in gname.lower().replace("_", ""):
                        rec["kind"] = "LocationPlotBuilderPanelView"
                    elif any("MarkerRoot" in k for k in keys) and any("TargetObjectView" in k for k in keys) and "carbench" in gname.lower().replace("_", ""):
                        rec["kind"] = "CarBenchView"
                    elif any("MarkerRoot" in k for k in keys) and any("TargetObjectView" in k for k in keys) and "helicopterbench" in gname.lower().replace("_", ""):
                        rec["kind"] = "HelicopterBenchView"
                    if rec["kind"]:
                        rows.append(rec)
            for ch in tr.m_Children:
                try:
                    stack.append((ch.read(), world, ch.path_id))
                except Exception:
                    pass

        results.append({"prefab": path, "components": rows})
        print("done", os.path.basename(path), "components", len(rows))

    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(results, fh, ensure_ascii=False, indent=1)
    print("saved", OUT)


if __name__ == "__main__":
    main()
