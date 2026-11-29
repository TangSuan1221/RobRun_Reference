import os
import UnityPy

UnityPy.config.FALLBACK_UNITY_VERSION = "6000.3.18f1"
AA = r"C:\game\steamapps\common\Rob Run\ROB RUN_Data\StreamingAssets\aa\StandaloneWindows64"
BUNDLE = os.path.join(AA, "location-settlement-data_assets_all.bundle")
PATH = "Assets/Content/Generated/Plots/outbuilding_car_garage_0/outbuilding_car_garage_0_Runtime.prefab"

env = UnityPy.load(BUNDLE)
root = env.container.container_dict[PATH].read()
tr = root.m_Transform.read()
print("root", root.m_Name)
stack = [(tr, 0)]
found = 0
while stack:
    node, depth = stack.pop()
    go = node.m_GameObject.read() if node.m_GameObject else None
    name = go.m_Name if go else "?"
    if go:
        for comp in go.m_Component:
            p = comp.component if hasattr(comp, "component") else comp
            try:
                tree = p.read_typetree()
            except Exception:
                continue
            keys = list(tree.keys())
            if any("DoorPart" in k or "OpenForward" in k or "LabSmoke" in k or "DoorAnimation" in k or "TimerParent" in k or "CargoSlotViews" in k for k in keys):
                print(name, keys)
                found += 1
    for ch in node.m_Children:
        stack.append((ch.read(), depth + 1))
print("found", found)
