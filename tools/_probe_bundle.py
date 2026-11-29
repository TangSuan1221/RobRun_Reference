"""Probe ROB RUN Addressables bundles with UnityPy: object type census + GameObject name search."""
import os, sys, json, collections

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "pylib"))
import UnityPy

AA = r"D:\SteamLibrary\steamapps\common\Rob Run\ROB RUN_Data\StreamingAssets\aa\StandaloneWindows64"

TARGETS = sys.argv[1:] or [
    "location-settlement-data_assets_all.bundle",
    "shared-environment-plot_assets_all.bundle",
]

env = UnityPy.Environment()
for t in TARGETS:
    p = os.path.join(AA, t)
    print("loading", t, os.path.getsize(p))
    with open(p, "rb") as fh:
        env.load_file(fh, name=t)
print("total files:", len(env.files))

census = collections.Counter()
names = collections.Counter()
by_type = collections.defaultdict(list)
for obj in env.objects:
    tname = str(obj.type.name)
    census[tname] += 1
    if tname in ("GameObject", "Mesh", "Texture2D", "Material", "MeshRenderer", "MeshFilter", "Transform"):
        try:
            d = obj.read()
        except Exception:
            continue
        n = getattr(d, "m_Name", None)
        if n:
            names[n] += 1
            if len(by_type[tname]) < 4000:
                by_type[tname].append(n)

print("\n=== type census ===")
for k, v in census.most_common(30):
    print(f"{v:8d}  {k}")

kw = ("Home", "Wall", "Garage", "Narco", "Farm", "Garden", "Bed", "Lab", "Storage", "Workbench",
      "Shelving", "Plot", "Roof", "Floor", "Door", "Crypto", "Collect", "Freezer", "Money", "Launder")
print("\n=== GameObject names matching plot vocabulary ===")
hits = sorted({n for n in by_type.get("GameObject", []) if any(k.lower() in n.lower() for k in kw)})
for n in hits:
    print("  ", n)
print("hits:", len(hits), " / GO total:", census.get("GameObject", 0))

print("\n=== sample mesh names ===")
for n in sorted(set(by_type.get("Mesh", [])))[:60]:
    print("  ", n)
