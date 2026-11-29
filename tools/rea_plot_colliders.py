"""List BoxColliders in the Plot_Runtime prefab to recover plot footprint."""
import os

import UnityPy

UnityPy.config.FALLBACK_UNITY_VERSION = "6000.3.18f1"
AA = r"C:\game\steamapps\common\Rob Run\ROB RUN_Data\StreamingAssets\aa\StandaloneWindows64"
BUNDLE = os.path.join(AA, "location-settlement-data_assets_all.bundle")
PATH = "Assets/Content/Generated/Plots/Plot/Plot_Runtime.prefab"

env = UnityPy.load(BUNDLE)
root = env.container.container_dict[PATH].read()
root_tr = root.m_Transform.read()
rows = []


def walk(tr, depth):
    go = tr.m_GameObject.read() if tr.m_GameObject else None
    name = go.m_Name if go else "?"
    if go:
        for comp in go.m_Component:
            try:
                c = (comp.component if hasattr(comp, "component") else comp).read()
            except Exception:
                continue
            if c.__class__.__name__ == "BoxCollider":
                size = c.m_Size
                center = c.m_Center
                rows.append(
                    {
                        "path": name,
                        "depth": depth,
                        "size": [round(size.x, 3), round(size.y, 3), round(size.z, 3)],
                        "center": [round(center.x, 3), round(center.y, 3), round(center.z, 3)],
                        "trigger": bool(getattr(c, "m_IsTrigger", 0)),
                    }
                )
    for ch in tr.m_Children:
        walk(ch.read(), depth + 1)


walk(root_tr, 0)
rows.sort(key=lambda r: -(r["size"][0] * r["size"][2]))
for r in rows[:40]:
    print(r)
print("total", len(rows))
