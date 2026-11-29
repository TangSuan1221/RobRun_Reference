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
print("root", go.m_Name, "components", len(go.m_Component))
for comp in go.m_Component:
    p = comp.component if hasattr(comp, "component") else comp
    try:
        c = p.read()
        print("class", c.__class__.__name__, "name", getattr(c, "m_Name", ""))
        if c.__class__.__name__ == "MonoBehaviour":
            s = c.m_Script.read()
            print("  script", s.__class__.__name__, getattr(s, "m_Name", ""), getattr(s, "m_ClassName", ""), getattr(s, "m_Namespace", ""))
            tree = p.read_typetree()
            print("  keys", list(tree.keys())[:20])
    except Exception as exc:
        print("err", exc)
