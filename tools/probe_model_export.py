# -*- coding: utf-8 -*-
"""probe_model_export.py — 摸清 settlement bundle 里基地 prefab 的网格/材质/贴图可达性。
只读，不改任何文件。用法: python -X utf8 tools/probe_model_export.py [prefab关键字]
"""
import os, sys, json, collections, re

B = r'D:\SteamLibrary\steamapps\common\Rob Run\ROB RUN_Data\StreamingAssets\aa\StandaloneWindows64'
CAB = r'E:\REDNAME\04_美术资源\data\_cabmap.json'
SETTLE = 'location-settlement-data_assets_all.bundle'
PLOT = 'shared-environment-plot_assets_all.bundle'

import UnityPy
from UnityPy.helpers.MeshHelper import MeshHandler

kw = sys.argv[1] if len(sys.argv) > 1 else 'playerhousebase_02'
cabmap = json.load(open(CAB, encoding='utf-8'))

def load_env(fns):
    paths = [os.path.join(B, f) for f in fns]
    return UnityPy.load(*paths)

t0 = load_env([SETTLE, PLOT])
prim = set(f.name for f in t0.assets)
print('primary assets:', len(prim))
# 依赖收敛
deps = set()
for f in t0.assets:
    for e in getattr(f, 'externals', []):
        nm = (getattr(e, 'path', None) or getattr(e, 'name', '') or '').split('/')[-1].lower()
        b = cabmap.get(nm)
        if b and b not in (SETTLE, PLOT) and os.path.getsize(os.path.join(B, b)) < 300e6:
            deps.add(b)
print('deps:', len(deps), sorted(deps)[:10])
env = load_env([SETTLE, PLOT] + sorted(deps))

M64 = 0xFFFFFFFFFFFFFFFF
def cabid(name):
    m = re.match(r'(?i)CAB-([0-9a-f]+)(\.sharedAssets)?', name or '')
    if m:
        return m.group(1)[:12].lower() + ('s' if m.group(2) else '')
    return re.sub(r'\W', '', name or 'x')[:14]
def oid(f, pid):
    return '%s_%016x' % (cabid(f.name), pid & M64)

objs = {}
T = {}; G = {}; parts_of = collections.defaultdict(list)
for o in env.objects:
    f = o.assets_file
    objs[(cabid(f.name), o.path_id)] = o
    tn = o.type.name
    if tn in ('Transform', 'RectTransform'):
        d = o.read()
        p, r, s = d.m_LocalPosition, d.m_LocalRotation, d.m_LocalScale
        T[(cabid(f.name), o.path_id)] = (d.m_GameObject.m_PathID, d.m_Father.m_FileID, d.m_Father.m_PathID,
                                         (p.x, p.y, p.z), (r.x, r.y, r.z, r.w), (s.x, s.y, s.z))
    elif tn == 'GameObject':
        d = o.read()
        G[(cabid(f.name), o.path_id)] = d.m_Name
    elif tn == 'MeshFilter':
        d = o.read()
        parts_of[(cabid(f.name), d.m_GameObject.m_PathID)].append(('mesh', d.m_Mesh.m_FileID, d.m_Mesh.m_PathID))
    elif tn in ('MeshRenderer', 'SkinnedMeshRenderer'):
        d = o.read()
        mats = [(x.m_FileID, x.m_PathID) for x in (getattr(d, 'm_Materials', None) or [])]
        parts_of[(cabid(f.name), d.m_GameObject.m_PathID)].append(('rend', tn, mats))

print('transforms:', len(T), 'gameobjects:', len(G))
cont = {}
for k, v in env.container.items():
    if k.endswith('.prefab') and kw in k:
        cont[k] = (cabid(v.assetsfile.name), v.path_id)
print('container hits:', json.dumps(cont, ensure_ascii=False, indent=1)[:800])
if not cont:
    sys.exit('no container matched')

# 打印目标 prefab 的层级摘要
cpath, (cab, gpid) = sorted(cont.items())[0]
kids = collections.defaultdict(list)
go2t = {}
for tk, v in T.items():
    go2t[(tk[0], v[0])] = tk
    if v[2]:
        kids[(tk[0], v[1], v[2])].append(tk)
root = go2t.get((cab, gpid))
print('root transform:', root)
if root:
    stack = [(root, 0)]
    seen = 0
    while stack and seen < 60:
        tk, depth = stack.pop()
        seen += 1
        gname = G.get((tk[0], T[tk][0]), '?')
        print('  ' * depth + f'- {gname[:46]}  mat={len([x for x in parts_of.get((tk[0], T[tk][0]), [])])}')
        for c in kids.get((tk[0], T[tk][1], T[tk][2]), ()):
            stack.append((c, depth + 1))

# 网格 & 材质 & 贴图样本
mesh_k = [k for k in parts_of if any(p[0] == 'mesh' for p in parts_of[k])][:3]
for k in mesh_k:
    for p in parts_of[k]:
        if p[0] != 'mesh':
            continue
        ok = (cabid(k[0]), p[2])
        mo = objs.get((cabid(k[0]), p[2]))
        if mo is None:
            print('!! mesh unresolved', k, p)
            continue
        d = mo.read()
        print('MESH', d.m_Name, 'verts', d.m_VertexData.m_VertexCount, 'submeshes', len(d.m_SubMeshes))
        h = MeshHandler(d); h.process()
        attrs = [a for a in dir(h) if a.startswith('m_')]
        print('   handler attrs:', attrs)
        print('   verts', len(h.m_Vertices) if getattr(h, 'm_Vertices', None) else 0,
              'uv0', len(getattr(h, 'm_UV0', []) or []),
              'normals', len(getattr(h, 'm_Normals', []) or []),
              'tris', len(h.get_triangles()))
        break

mat_cnt = 0
for k, v in parts_of.items():
    for p in v:
        if p[0] == 'rend' and mat_cnt < 4:
            for fid, pid in p[2][:2]:
                mo = objs.get((cabid(k[0]), pid)) if fid == 0 else None
                if mo is None:
                    print('   mat fid!=0 or unresolved', fid, pid)
                    continue
                md = mo.read()
                sp = md.m_SavedProperties
                te = sp.m_TexEnvs
                keys = [str(x) for x, _ in (te.items() if hasattr(te, 'items') else te)]
                print('MAT', md.m_Name, 'texenvs', keys[:8], 'shader', getattr(md.m_Shader, 'm_PathID', None))
                mat_cnt += 1
print('DONE')
