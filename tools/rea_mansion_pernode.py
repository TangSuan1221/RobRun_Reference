"""Per-instance collider footprint for each door / window / blind / interactable node in the mansion."""
import csv
from collections import defaultdict

ROOT = "playerhousebase_02_Runtime/"
rows = []
with open("out/rea_mansion_colliders.tsv", encoding="utf-8") as fh:
    for r in csv.DictReader(fh, delimiter="\t"):
        rows.append(r)

# group colliders by the 4th path segment (the interactive node name)
agg = defaultdict(lambda: [1e9, 1e9, 1e9, -1e9, -1e9, -1e9, 0])
for r in rows:
    path = r["path"]
    if "Interactive" not in path:
        continue
    parts = path.replace(ROOT, "").split("/")
    # node name = segment after 'Interactive' (+ 'Draft_Interactive')
    i = parts.index("Interactive")
    seg = parts[i + 1] if len(parts) > i + 1 else "?"
    if seg == "Draft_Interactive" and len(parts) > i + 2:
        seg = "Draft_Interactive/" + parts[i + 2]
    try:
        x, y, z = float(r["wx"]), float(r["wy"]), float(r["wz"])
        sx, sy, sz = abs(float(r["sx"])), abs(float(r["sy"])), abs(float(r["sz"]))
    except ValueError:
        continue
    a = agg[seg]
    a[0] = min(a[0], x - sx / 2); a[3] = max(a[3], x + sx / 2)
    a[1] = min(a[1], y - sy / 2); a[4] = max(a[4], y + sy / 2)
    a[2] = min(a[2], z - sz / 2); a[5] = max(a[5], z + sz / 2)
    a[6] += 1

print("%-52s %3s  %6s %6s %6s   center(x,y,z)" % ("node", "n", "sx", "sy", "sz"))
for k, a in sorted(agg.items(), key=lambda kv: kv[0].lower()):
    cx, cy, cz = (a[0] + a[3]) / 2, (a[1] + a[4]) / 2, (a[2] + a[5]) / 2
    print("%-52s %3d  %6.2f %6.2f %6.2f   (%7.2f,%6.2f,%7.2f)" % (
        k[:52], a[6], a[3] - a[0], a[4] - a[1], a[5] - a[2], cx, cy, cz))

# anchor summary
print("\n=== anchors by name ===")
cnt = defaultdict(int)
for row in csv.DictReader(open("out/rea_mansion_anchors.tsv", encoding="utf-8"), delimiter="\t"):
    cnt[(row["name"], row["group"])] += 1
for (name, grp), c in sorted(cnt.items(), key=lambda kv: -kv[1]):
    print("%-24s %-10s x%d" % (name, grp, c))
