"""Dump the Plot_Runtime prefab transform hierarchy."""
import os

import UnityPy

UnityPy.config.FALLBACK_UNITY_VERSION = "6000.3.18f1"
AA = r"C:\game\steamapps\common\Rob Run\ROB RUN_Data\StreamingAssets\aa\StandaloneWindows64"
BUNDLE = os.path.join(AA, "location-settlement-data_assets_all.bundle")
PATH = "Assets/Content/Generated/Plots/Plot/Plot_Runtime.prefab"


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


env = UnityPy.load(BUNDLE)
ptr = env.container.container_dict[PATH]
root = ptr.read()
root_tr = root.m_Transform.read()
identity = ((0, 0, 0), (0.0, 0.0, 0.0, 1.0), (1, 1, 1))
lp, lq, ls = root_tr.m_LocalPosition, root_tr.m_LocalRotation, root_tr.m_LocalScale
world = compose(identity, ((lp.x, lp.y, lp.z), (lq.x, lq.y, lq.z, lq.w), (ls.x, ls.y, ls.z)))

stack = [(root_tr, world, 0)]
rows = []
while stack:
    tr, w, depth = stack.pop()
    go = tr.m_GameObject.read() if tr.m_GameObject else None
    name = go.m_Name if go else "?"
    comps = []
    if go:
        for comp in go.m_Component:
            try:
                c = (comp.component if hasattr(comp, "component") else comp).read()
                comps.append(c.__class__.__name__)
            except Exception:
                pass
    rows.append((depth, name, [round(v, 3) for v in w[0]], comps))
    for ch in tr.m_Children:
        stack.append((ch.read(), w, depth + 1))

rows.sort(key=lambda r: (r[0], r[1]))
for depth, name, pos, comps in rows[:400]:
    print("  " * depth + f"{name}  pos={pos}  {','.join(comps)}")
