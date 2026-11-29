import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "pylib"))
import UnityPy

AA = r"D:\SteamLibrary\steamapps\common\Rob Run\ROB RUN_Data\StreamingAssets\aa\StandaloneWindows64"
env = UnityPy.Environment()
for t in ["location-settlement-data_assets_all.bundle"]:
    with open(os.path.join(AA, t), "rb") as fh:
        bf = env.load_file(fh, name=t)
print("BundleFile attrs:", [a for a in dir(bf) if not a.startswith("_")])
files = getattr(bf, "files", {})
print("inner serialized files:", list(files.keys())[:10])
for k, sf in files.items():
    print("  == ", k, type(sf).__name__)
    exts = getattr(sf, "externals", None)
    if exts:
        print("     externals:", len(exts))
        for e in exts[:40]:
            print("       ", getattr(e, "path", e), "|", getattr(e, "name", ""))
    break

# 材质贴图覆盖率：统计 settlement bundle 里材质的 _MainTex 指向
from collections import Counter
c = Counter()
have = Counter()
for o in env.objects:
    if o.type.name == "Material":
        try:
            m = o.read()
        except Exception:
            continue
        te = None
        try:
            te = m.m_SavedProperties.m_TexEnvs
        except Exception:
            pass
        keys = []
        if isinstance(te, dict):
            keys = list(te.keys())
        elif te:
            keys = [k for k, v in te]
        has = any(str(k).lower() in ("_maintex", "_basemap") for k in keys)
        c["mat"] += 1
        c["has_maintex_prop"] += 1 if has else 0
        if has:
            for k, v in (te.items() if isinstance(te, dict) else te):
                if str(k).lower() in ("_maintex", "_basemap"):
                    pid = getattr(v.m_Texture, "path_id", 0)
                    have[bool(pid)] += 1
print("\nmaterials:", c)
print("maintex ptr non-null:", have)
