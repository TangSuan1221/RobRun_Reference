"""诊断：材质贴图是否真的解出来了（格式/尺寸/内容），导出样张到 out/3d/_texprobe。"""
import io, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "pylib"))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import UnityPy
from rr_export3d import AA, SEED_BUNDLES

out = os.path.join(ROOT, "out", "3d", "_texprobe")
os.makedirs(out, exist_ok=True)

env = UnityPy.Environment()
for t in SEED_BUNDLES + ["environment-materiallibrary-legacy_assets_all.bundle",
                         "shared-environment-common_assets_all.bundle",
                         "shared-environment-props_assets_all.bundle",
                         "environment-props-legacy_assets_all.bundle"]:
    p = os.path.join(AA, t)
    if os.path.exists(p):
        with open(p, "rb") as fh:
            env.load_file(fh, name=t)

# 找 GardenBed 的网格与材质
from UnityPy.helpers.MeshHelper import MeshHandler
byid = {}
for o in env.objects:
    byid.setdefault(o.path_id, o)

root = None
for o in env.objects:
    if o.type.name == "Transform":
        pass

# 直接按名字找 MeshRenderer 的材质
n = 0
seen = set()
for o in env.objects:
    if o.type.name != "Material":
        continue
    try:
        m = o.read()
    except Exception:
        continue
    nm = m.m_Name or ""
    if not any(k in nm.lower() for k in ("wood", "metal", "plastic", "grow", "plant", "soil", "concrete", "trailer", "env")):
        continue
    props = m.m_SavedProperties
    te = props.m_TexEnvs
    pairs = te.items() if isinstance(te, dict) else (te or [])
    line = ["MAT", nm]
    for k, v in pairs:
        line.append(str(k))
    try:
        for k, c in (props.m_Colors or []):
            line.append("%s=(%.2f,%.2f,%.2f)" % (k, c.r, c.g, c.b))
    except Exception:
        pass
    for k, v in pairs:
        kn = str(k).lower()
        if kn in ("_maintex", "_basemap"):
            tp = v.m_Texture
            if not getattr(tp, "m_PathID", 0):
                line.append("  maintex=NULL")
                continue
            try:
                tex = tp.read()
                img = tex.image
                key = (nm, kn)
                if key in seen:
                    continue
                seen.add(key)
                if img is not None:
                    fn = os.path.join(out, "%s_%s.png" % (nm.replace("/", "_")[:40], kn.strip("_")))
                    img.save(fn)
                    line.append("  tex=%s fmt=%s size=%s -> %s" % (
                        tex.m_Name, getattr(tex, "m_TextureFormat", "?"), img.size, os.path.basename(fn)))
                else:
                    line.append("  tex=%s img=None fmt=%s" % (tex.m_Name, getattr(tex, "m_TextureFormat", "?")))
            except Exception as e:
                line.append("  maintex ERR %s" % e)
    print(" | ".join(line))
    n += 1
    if n > 22:
        break
print("saved to", out)
