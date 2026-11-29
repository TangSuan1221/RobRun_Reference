"""Probe house prefabs for built-in car garage / carport objects."""
import os

import UnityPy

UnityPy.config.FALLBACK_UNITY_VERSION = "6000.3.18f1"
AA = r"C:\game\steamapps\common\Rob Run\ROB RUN_Data\StreamingAssets\aa\StandaloneWindows64"
BUNDLE = os.path.join(AA, "location-settlement-data_assets_all.bundle")
TARGETS = [
    "Assets/Content/Generated/Plots/playerhousebase_00/playerhousebase_00_Runtime.prefab",
    "Assets/Content/Generated/Plots/playerhousebase_01/playerhousebase_01_Runtime.prefab",
    "Assets/Content/Generated/Plots/playerhousebase_02/playerhousebase_02_Runtime.prefab",
]
KEYS = ("car", "garage", "shed", "canopy", "carport", "vehicle", "parking")

env = UnityPy.load(BUNDLE)
for path in TARGETS:
    root = env.container.container_dict[path].read()
    tr = root.m_Transform.read()
    print("===", os.path.basename(path))
    stack = [(tr, 0)]
    hits = []
    while stack:
        node, depth = stack.pop()
        go = node.m_GameObject.read() if node.m_GameObject else None
        name = go.m_Name if go else ""
        low = name.lower()
        if any(k in low for k in KEYS):
            hits.append((depth, name))
        for ch in node.m_Children:
            stack.append((ch.read(), depth + 1))
    for depth, name in sorted(hits)[:80]:
        print("  " * depth + name)
    # Read PlotMainBuildingView typetree to see if CarBenchView is assigned
    for obj in env.objects:
        if obj.type.name != "MonoBehaviour":
            continue
        try:
            tree = obj.read_typetree()
        except Exception:
            continue
        if "CarBenchView" in tree and "PlotContainersView" in tree:
            go = obj.read().m_GameObject.read()
            if go.m_Name == os.path.basename(path).replace(".prefab", ""):
                print("  PlotMainBuildingView.CarBenchView =", tree.get("CarBenchView"))
                break
