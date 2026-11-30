"""Compute per-object and total bounding boxes from exported OBJ models (robrun_3D模型).

Outputs out/model_bboxes.tsv (one row per folder+object) and prints a compact summary.
Used to derive the 'dimension reservation' numbers for the mansion interior spec.
"""
import glob
import json
import os

ROWS = []
TOTALS = []

for obj_path in sorted(glob.glob("robrun_3D模型/**/*.obj", recursive=True)):
    folder = os.path.basename(os.path.dirname(obj_path))
    cur = "(none)"
    boxes = {}
    with open(obj_path, "r", encoding="utf-8", errors="replace") as fh:
        for line in fh:
            if line.startswith("o ") or line.startswith("g "):
                cur = line[2:].strip()
                boxes.setdefault(cur, [1e18, 1e18, 1e18, -1e18, -1e18, -1e18, 0])
            elif line.startswith("v "):
                try:
                    _, xs, ys, zs = line.split()[:4]
                    x, y, z = float(xs), float(ys), float(zs)
                except ValueError:
                    continue
                b = boxes.setdefault(cur, [1e18, 1e18, 1e18, -1e18, -1e18, -1e18, 0])
                if x < b[0]: b[0] = x
                if y < b[1]: b[1] = y
                if z < b[2]: b[2] = z
                if x > b[3]: b[3] = x
                if y > b[4]: b[4] = y
                if z > b[5]: b[5] = z
                b[6] += 1
    tot = [1e18, 1e18, 1e18, -1e18, -1e18, -1e18, 0]
    for name, b in boxes.items():
        if b[6] == 0:
            continue
        for i in range(6):
            tot[i] = min(tot[i], b[i]) if i < 3 else max(tot[i], b[i])
        tot[6] += b[6]
        ROWS.append((folder, name, b))
    TOTALS.append((folder, tot))

with open("out/model_bboxes.tsv", "w", encoding="utf-8") as fh:
    fh.write("folder\tobject\tminx\tminy\tminz\tmaxx\tmaxy\tmaxz\tsx\tsy\tsz\tverts\n")
    for folder, name, b in ROWS:
        fh.write("%s\t%s\t%.4f\t%.4f\t%.4f\t%.4f\t%.4f\t%.4f\t%.4f\t%.4f\t%.4f\t%d\n" % (
            folder, name, b[0], b[1], b[2], b[3], b[4], b[5],
            b[3] - b[0], b[4] - b[1], b[5] - b[2], b[6]))

print("=== TOTAL bbox per model (X x Y x Z, min corner) ===")
for folder, t in TOTALS:
    if t[6] == 0:
        print("%-38s EMPTY" % folder)
        continue
    print("%-38s %7.3f x %6.3f x %7.3f   min(%8.3f,%7.3f,%8.3f)  verts=%d" % (
        folder, t[3] - t[0], t[4] - t[1], t[5] - t[2], t[0], t[1], t[2], t[6]))
print("\nwrote out/model_bboxes.tsv rows=%d" % len(ROWS))
