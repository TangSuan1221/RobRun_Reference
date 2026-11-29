"""Probe 3: root hierarchy census (name from GameObject, mesh counts per subtree)."""
import os, sys, collections

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "pylib"))
import UnityPy

AA = r"D:\SteamLibrary\steamapps\common\Rob Run\ROB RUN_Data\StreamingAssets\aa\StandaloneWindows64"
FILES = ["location-settlement-data_assets_all.bundle", "shared-environment-plot_assets_all.bundle"]

env = UnityPy.Environment()
for t in FILES:
    with open(os.path.join(AA, t), "rb") as fh:
        env.load_file(fh, name=t)

by = collections.defaultdict(dict)
for o in env.objects:
    n = o.type.name
    if n in ("Transform", "GameObject", "MeshFilter", "MeshRenderer"):
        by[n][o.path_id] = o

# GameObject -> transform path_id
go_trans = {}
for gid, o in by["GameObject"].items():
    g = o.read()
    for c in g.m_Component:
        cp = getattr(c, "component", None)
        if cp is None:
            cp = c
        if getattr(cp, "type", None) is not None and cp.type.name == "Transform":
            go_trans[gid] = cp.path_id
            break

tr_go = {}
children = {}
names = {}
for tid, o in by["Transform"].items():
    t = o.read()
    gid = getattr(t.m_GameObject, "path_id", 0)
    tr_go[tid] = gid
    if gid in by["GameObject"]:
        names[tid] = by["GameObject"][gid].read().m_Name
    kids = []
    for c in (t.m_Children or []):
        cid = c if isinstance(c, int) else getattr(c, "path_id", c)
        kids.append(cid)
    children[tid] = kids

mesh_count = collections.Counter()
for fid, o in by["MeshFilter"].items():
    d = o.read()
    gid = getattr(d.m_GameObject, "path_id", 0)
    for tid, g in tr_go.items():
        if g == gid:
            mesh_count[tid] += 1
            break

roots = [tid for tid, o in by["Transform"].items()
         if getattr(o.read().m_Father, "path_id", 0) == 0]

rows = []
for pid in roots:
    stack, seen, cnt = [pid], set(), 0
    while stack:
        cur = stack.pop()
        if cur in seen:
            continue
        seen.add(cur)
        cnt += mesh_count.get(cur, 0)
        stack.extend(children.get(cur, []))
    rows.append((cnt, len(seen), names.get(pid, "?"), pid))

rows.sort(reverse=True)
print(f"roots={len(rows)}  meshes={sum(mesh_count.values())}")
for cnt, nodes, name, pid in rows:
    print(f"  mesh={cnt:5d} nodes={nodes:5d}  {name!r}  pid={pid}")
