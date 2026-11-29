"""诊断：屋顶/天花板对象是否被 m_IsActive 关掉；顺便统计不激活对象。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "pylib"))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import UnityPy
from rr_export3d import AA, SEED_BUNDLES

env = UnityPy.Environment()
for t in SEED_BUNDLES:
    with open(os.path.join(AA, t), "rb") as fh:
        env.load_file(fh, name=t)

go = {}
for o in env.objects:
    if o.type.name == "GameObject":
        go[o.path_id] = o

inactive = 0
total = 0
hits = []
for o in go.values():
    g = o.read()
    total += 1
    act = getattr(g, "m_IsActive", True)
    if not act:
        inactive += 1
    nm = (g.m_Name or "")
    low = nm.lower()
    if any(k in low for k in ("roof", "ceiling", "cover", "canopy")):
        hits.append((act, nm))
print("GameObject total=%d inactive=%d" % (total, inactive))
print("\nroof-like objects (%d):" % len(hits))
for act, nm in sorted(hits)[:40]:
    print("   active=%-5s %s" % (act, nm))

# MeshRenderer enabled?
mr_dis = 0
mr_tot = 0
for o in env.objects:
    if o.type.name == "MeshRenderer":
        try:
            r = o.read()
        except Exception:
            continue
        mr_tot += 1
        if not getattr(r, "m_Enabled", True):
            mr_dis += 1
print("\nMeshRenderer total=%d disabled=%d" % (mr_tot, mr_dis))
