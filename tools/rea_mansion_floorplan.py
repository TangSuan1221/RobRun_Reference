"""Rasterise mansion colliders into 0.5 m occupancy grid per storey (house interior only).

Filters out terrain/plot-scale colliders (max footprint side > 12 m), capsule colliders (foliage),
and anything outside the house envelope X[-33,-8] Z[-20,18].
"""
import csv
import math

STEP = 0.5
X0, X1 = -33.5, -7.5
Z0, Z1 = -20.5, 18.5
NX = int((X1 - X0) / STEP)
NZ = int((Z1 - Z0) / STEP)
MAXSIDE = 12.0

rows = []
skipped = 0
with open("out/rea_mansion_colliders.tsv", encoding="utf-8") as fh:
    for r in csv.DictReader(fh, delimiter="\t"):
        try:
            x, y, z = float(r["wx"]), float(r["wy"]), float(r["wz"])
            sx, sy, sz = abs(float(r["sx"])), abs(float(r["sy"])), abs(float(r["sz"]))
        except ValueError:
            continue
        if r["comp"] != "BoxCollider":
            skipped += 1
            continue
        if max(sx, sz) > MAXSIDE:
            skipped += 1
            continue
        if not (X0 - 1 <= x <= X1 + 1 and Z0 - 1 <= z <= Z1 + 1):
            skipped += 1
            continue
        rows.append((x, y, z, sx, sy, sz, float(r["yaw"]), r["name"]))
print("kept %d colliders (skipped %d)" % (len(rows), skipped))

BANDS = [("1F", 0.15, 1.60), ("2F", 4.42, 6.20)]


def build(ylo, yhi):
    grid = [[0] * NX for _ in range(NZ)]
    for (x, y, z, sx, sy, sz, yaw, name) in rows:
        if y + sy / 2 < ylo or y - sy / 2 > yhi:
            continue
        t = math.radians(yaw)
        c, s = abs(math.cos(t)), abs(math.sin(t))
        hx = (sx * c + sz * s) / 2
        hz = (sx * s + sz * c) / 2
        i0 = max(0, int((x - hx - X0) / STEP))
        i1 = min(NX - 1, int((x + hx - X0) / STEP))
        k0 = max(0, int((z - hz - Z0) / STEP))
        k1 = min(NZ - 1, int((z + hz - Z0) / STEP))
        for k in range(k0, k1 + 1):
            for i in range(i0, i1 + 1):
                grid[k][i] = 1
    return grid


for label, ylo, yhi in BANDS:
    g = build(ylo, yhi)
    occ = sum(row.count(1) for row in g)
    print("\n=== %s occupancy %d/%d (%.1f%%) ===" % (label, occ, NX * NZ, 100.0 * occ / (NX * NZ)))
    with open("out/_floorplan_%s.txt" % label, "w", encoding="utf-8") as fh:
        fh.write("%s grid %.2f m  X[%.1f,%.1f] Z[%.1f,%.1f]\n" % (label, STEP, X0, X1, Z0, Z1))
        fh.write("      " + "".join(str(int(abs(X0 + i * STEP)) % 10) for i in range(NX)) + "\n")
        for k in range(NZ):
            fh.write("%6.1f " % (Z0 + k * STEP) + "".join("#" if g[k][i] else "." for i in range(NX)) + "\n")
    print("      " + "".join(str(int(abs(X0 + i * STEP)) % 10) for i in range(NX)))
    for k in range(NZ):
        print("%6.1f " % (Z0 + k * STEP) + "".join("#" if g[k][i] else "." for i in range(NX)))
