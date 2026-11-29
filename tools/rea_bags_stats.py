"""REA: aggregate statistics for bag / keychain asset specs."""
import json
import os
import statistics as st

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "out")

bags = json.load(open(os.path.join(OUT, "rea_bags.json"), encoding="utf-8"))
keys = json.load(open(os.path.join(OUT, "rea_keychains.json"), encoding="utf-8"))


def q(vals, p):
    vals = sorted(vals)
    if not vals:
        return None
    i = (len(vals) - 1) * p
    lo, hi = int(i), min(int(i) + 1, len(vals) - 1)
    return vals[lo] + (vals[hi] - vals[lo]) * (i - lo)


print("== bags", len(bags))
rar = {}
for r in bags:
    rar[r["rarity"]] = rar.get(r["rarity"], 0) + 1
print("rarity", rar)

lod_stats = {}
for i in range(5):
    verts, tris, ratios, widths, heights, depths = [], [], [], [], [], []
    for r in bags:
        c = r.get("content") or {}
        lods = c.get("lods") or []
        if len(lods) <= i:
            continue
        l = lods[i]
        verts.append(l["verts"])
        tris.append(l["tris"])
        sx, sy, sz = l["size_m"]
        widths.append(sx); heights.append(sy); depths.append(sz)
        base = lods[0]["tris"] or 1
        ratios.append(l["tris"] / base)
    lod_stats[i] = {
        "verts": (min(verts), st.median(verts), max(verts)),
        "tris": (min(tris), st.median(tris), max(tris)),
        "tri_ratio_median": st.median(ratios),
        "size_x": (min(widths), st.median(widths), max(widths)),
        "size_y": (min(heights), st.median(heights), max(heights)),
        "size_z": (min(depths), st.median(depths), max(depths)),
    }
    print(i, lod_stats[i])

sizes = [r["content"]["bundle_size"] for r in bags if r.get("content")]
print("bundle KB", min(sizes) / 1024, st.median(sizes) / 1024, max(sizes) / 1024)

print("\n== keychains", len(keys))
rar = {}
for r in keys:
    rar[r["rarity"]] = rar.get(r["rarity"], 0) + 1
print("rarity", rar)
for i in range(3):
    verts, tris, dims = [], [], []
    for r in keys:
        lods = (r.get("content") or {}).get("lods") or []
        if len(lods) <= i:
            continue
        verts.append(lods[i]["verts"]); tris.append(lods[i]["tris"])
        dims.append(max(lods[i].get("size_m") or lods[i].get("bounds_size_m")))
    print(i, "verts", (min(verts), st.median(verts), max(verts)), "tris", (min(tris), st.median(tris), max(tris)),
          "max_dim", (min(dims), st.median(dims), max(dims)))

print("\n== per bag table")
for r in bags:
    c = r.get("content") or {}
    lods = c.get("lods") or []
    print("|", r["id"], "|", r.get("name"), "|", r["rarity"], "|", len(lods), "|", lods[0]["verts"] if lods else "-",
          "|", lods[0]["tris"] if lods else "-", "|", lods[-1]["tris"] if lods else "-", "|",
          "x".join(str(round(v, 3)) for v in (lods[0]["size_m"] if lods else [])), "|", r["strap_bone_id"], "|")

print("\n== per keychain table")
for r in keys:
    lods = (r.get("content") or {}).get("lods") or []
    print("|", r["id"], "|", r.get("name"), "|", r["rarity"], "|", len(lods), "|",
          lods[0]["verts"] if lods else "-", "|", lods[0]["tris"] if lods else "-", "|",
          "x".join(str(round(v, 3)) for v in (lods[0]["size_m"] if lods else [])), "|")
