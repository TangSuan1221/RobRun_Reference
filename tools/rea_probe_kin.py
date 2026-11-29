import os
import UnityPy

UnityPy.config.FALLBACK_UNITY_VERSION = "6000.3.18f1"
AA = r"C:\game\steamapps\common\Rob Run\ROB RUN_Data\StreamingAssets\aa\StandaloneWindows64"
BUNDLE = os.path.join(AA, "location-settlement-data_assets_all.bundle")
PATH = "Assets/Content/Generated/Plots/outbuilding_car_garage_0/outbuilding_car_garage_0_Runtime.prefab"

env = UnityPy.load(BUNDLE)
root = env.container.container_dict[PATH].read()
tr = root.m_Transform.read()
stack = [tr]
while stack:
    node = stack.pop()
    go = node.m_GameObject.read() if node.m_GameObject else None
    if go:
        for comp in go.m_Component:
            p = comp.component if hasattr(comp, "component") else comp
            try:
                tree = p.read_typetree()
            except Exception:
                continue
            if "KinematicObjects" in tree and "InteractPoint" in tree:
                print(go.m_Name)
                print("InteractPoint", tree.get("InteractPoint"))
                print("Name", tree.get("Name"))
                print("KinematicObjects", tree.get("KinematicObjects"))
                print("keys", list(tree.keys()))
                raise SystemExit
    for ch in node.m_Children:
        stack.append(ch.read())
