"""列出某个 GLB 每个 primitive 的 bbox 与材质名，用来定位异常大件。"""
import json, os, struct, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from rr_preview3d import read_glb, read_accessor

path = sys.argv[1]
js, binchunk = read_glb(path)
mats = js.get("materials", [])
print("file:", path, " materials:", len(mats), " primitives:", len(js["meshes"][0]["primitives"]))
rows = []
for i, p in enumerate(js["meshes"][0]["primitives"]):
    pos = read_accessor(js, binchunk, p["attributes"]["POSITION"])
    if not pos:
        continue
    xs = [v[0] for v in pos]; ys = [v[1] for v in pos]; zs = [v[2] for v in pos]
    m = mats[p.get("material", 0)] if mats else {}
    name = m.get("name", "?")
    ds = m.get("doubleSided")
    tri = js["accessors"][p["indices"]]["count"] // 3
    rows.append((max(xs) - min(xs), max(ys) - min(ys), max(zs) - min(zs), tri, name, ds,
                 (min(xs), max(xs)), (min(ys), max(ys)), (min(zs), max(zs))))
rows.sort(reverse=True)
for r in rows[:14]:
    print("  dx=%6.2f dy=%6.2f dz=%6.2f tri=%6d  %-38s double=%s" % (r[0], r[1], r[2], r[3], r[4][:38], r[5]))
    print("        x[%6.2f,%6.2f] y[%6.2f,%6.2f] z[%6.2f,%6.2f]" % (r[6][0], r[6][1], r[7][0], r[7][1], r[8][0], r[8][1]))
