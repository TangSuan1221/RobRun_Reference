import os
import UnityPy

UnityPy.config.FALLBACK_UNITY_VERSION = "6000.3.18f1"
AA = r"C:\game\steamapps\common\Rob Run\ROB RUN_Data\StreamingAssets\aa\StandaloneWindows64"
BUNDLE = os.path.join(AA, "location-settlement-data_assets_all.bundle")
PATH = "Assets/Content/Generated/Plots/playerhousebase_00/playerhousebase_00_Runtime.prefab"

env = UnityPy.load(BUNDLE)
root = env.container.container_dict[PATH].read()
tr = root.m_Transform.read()
go = tr.m_GameObject.read()
for i, comp in enumerate(go.m_Component):
    p = comp.component if hasattr(comp, "component") else comp
    try:
        tree = p.read_typetree()
        print(i, "OK keys", list(tree.keys())[:30])
    except Exception as exc:
        print(i, "ERR", exc)
