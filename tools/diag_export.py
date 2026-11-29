# -*- coding: utf-8 -*-
"""diag_export.py — 诊断导出缺口：未解析的网格所在 cabinet、贴图解码失败的具体异常。"""
import os, sys, json, collections, traceback
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import export_models_3d as E

ex = E.Exporter(os.path.join(os.environ.get('TEMP', '.'), 'rob3d_diag'), with_tex=True)

# cabid -> bundle 反查表
rev = {}
for k, v in ex.cabmap.items():
    rev[k] = v
loaded = set(ex.file_list)
print('loaded bundles:', len(loaded))

cpath = 'Assets/Content/Generated/Plots/playerhousebase_02/playerhousebase_02_Runtime.prefab'
parts = ex.assemble(cpath) or []
print('parts:', len(parts))
miss_cab = collections.Counter()
mat_cab = collections.Counter()
tex_cab = collections.Counter()
mesh_ok = 0
for mref, mats, M, name, sb in parts:
    if mref in ex.objs:
        mesh_ok += 1
    else:
        miss_cab[mref[0]] += 1
    for mk in (mats or []):
        if mk not in ex.objs:
            mat_cab[mk[0]] += 1
print('mesh ok=%d missing=%d' % (mesh_ok, sum(miss_cab.values())))
print('missing mesh cabinets:', miss_cab.most_common(10))
print('missing mat cabinets:', mat_cab.most_common(10))

# 缺的 cabinet 对应哪个 bundle（cabmap 的 key 是 cabinet 全名小写）
def find_bundle(cab):
    hits = [v for k, v in ex.cabmap.items() if k.startswith('cab-') and cab and cab in k.replace('-', '')[:16]]
    return hits[:3]
for cab, _ in list(miss_cab.most_common(5)) + list(mat_cab.most_common(5)):
    print('  cab', repr(cab), '-> bundle?', find_bundle(cab))

# 贴图诊断：拿前几个可达材质，看 texenv 解析与解码
tex_err = collections.Counter()
tex_ok = 0
formats = collections.Counter()
shown = 0
for mref, mats, M, name, sb in parts:
    for mk in (mats or []):
        o = ex.objs.get(mk)
        if o is None:
            continue
        try:
            d = o.read()
            sp = d.m_SavedProperties
            te = sp.m_TexEnvs
            for k, v in (te.items() if hasattr(te, 'items') else te):
                r = E.ref(o.assets_file, v.m_Texture)
                if not r:
                    continue
                to = ex.objs.get(r)
                if to is None:
                    tex_err['unresolved:' + r[0]] += 1
                    continue
                td = to.read()
                fm = int(td.m_TextureFormat)
                formats[fm] += 1
                try:
                    img = td.image
                    if img is None:
                        tex_err['NoneImage'] += 1
                    else:
                        tex_ok += 1
                        if shown < 3:
                            print('   OK tex', td.m_Name, img.size, 'fmt', fm)
                            shown += 1
                except Exception as e:
                    tex_err[type(e).__name__ + ':' + str(e)[:60]] += 1
            if shown >= 3 and tex_ok > 3:
                break
        except Exception as e:
            tex_err['matread:' + type(e).__name__] += 1
    if tex_ok > 3 and shown >= 3:
        break
print('tex ok=%d' % tex_ok)
print('tex formats:', formats.most_common(8))
print('tex errs:', tex_err.most_common(10))
