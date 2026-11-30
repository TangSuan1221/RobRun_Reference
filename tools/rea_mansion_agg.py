"""Aggregate mansion colliders per group; dump anchors and room-container subtrees."""
import csv
from collections import defaultdict

ROOT = "playerhousebase_02_Runtime/Interactive/"
OUT = open("out/_mansion_collider_agg.txt", "w", encoding="utf-8")


def p(*a):
    OUT.write(" ".join(str(x) for x in a) + "\n")


# ---------- 1. colliders ----------
agg = defaultdict(lambda: [1e9, 1e9, 1e9, -1e9, -1e9, -1e9, 0])
cg = defaultdict(lambda: [1e9, 1e9, 1e9, -1e9, -1e9, -1e9, 0])
nrow = 0
with open("out/rea_mansion_colliders.tsv", encoding="utf-8") as fh:
    r = csv.DictReader(fh, delimiter="\t")
    for row in r:
        nrow += 1
        path = row["path"]
        rel = path.split(ROOT)[-1] if ROOT in path else path.replace("playerhousebase_02_Runtime/", "")
        key = rel.split("/")[0]
        try:
            x, y, z = float(row["wx"]), float(row["wy"]), float(row["wz"])
            sx, sy, sz = abs(float(row["sx"])), abs(float(row["sy"])), abs(float(row["sz"]))
        except Exception:
            continue
        for target in (agg[key], cg[row["comp"]]):
            target[0] = min(target[0], x - sx / 2); target[3] = max(target[3], x + sx / 2)
            target[1] = min(target[1], y - sy / 2); target[4] = max(target[4], y + sy / 2)
            target[2] = min(target[2], z - sz / 2); target[5] = max(target[5], z + sz / 2)
            target[6] += 1

p("collider rows: %d" % nrow)
p("=== colliders grouped by Interactive-or-Root top segment ===")
for k, a in sorted(agg.items(), key=lambda kv: -kv[1][6]):
    p("%-30s n=%-4d X[%7.2f,%7.2f] Y[%6.2f,%6.2f] Z[%7.2f,%7.2f]  ext %.2f x %.2f x %.2f" % (
        k, a[6], a[0], a[3], a[1], a[4], a[2], a[5], a[3]-a[0], a[4]-a[1], a[5]-a[2]))
p("\n=== colliders by component type ===")
for k, a in cg.items():
    p("%-20s n=%-4d X[%7.2f,%7.2f] Y[%6.2f,%6.2f] Z[%7.2f,%7.2f]" % (k, a[6], a[0], a[3], a[1], a[4], a[2], a[5]))

# ---------- 2. anchors ----------
p("\n=== anchors (all 142) ===")
with open("out/rea_mansion_anchors.tsv", encoding="utf-8") as fh:
    r = csv.DictReader(fh, delimiter="\t")
    an = 0
    for row in r:
        an += 1
        p("%-6s %-14s %-40s %8s %8s %8s yaw%7s  %s" % (
            row["group"], row["name"][:14], row["path"].replace("playerhousebase_02_Runtime/", "")[:40],
            row["wx"], row["wy"], row["wz"], row["yaw"], row["group2"]))
    p("total anchors: %d" % an)

# ---------- 3. room container subtrees ----------
tree = []
with open("out/rea_mansion_tree.tsv", encoding="utf-8") as fh:
    r = csv.DictReader(fh, delimiter="\t")
    for row in r:
        tree.append(row)

containers = ["house_table_3_bedroom_small_0", "house_table_3_bedroom_small_1", "closet_2_bedroom_medium_0",
             "cupboard_3_kitchen_small_0", "house_fridge_2_kitchen_medium_0", "bath_box_3_toilet_small_0",
             "closet_3_toilet_small_1"]
p("\n=== room-container subtrees ===")
for c in containers:
    hits = [i for i, row in enumerate(tree) if row["path"].endswith("/" + c)]
    p("\n--- %s   (tree idx %s)" % (c, hits))
    for i in hits:
        base = tree[i]
        d0 = base["depth"]
        p("  [%s] %-36s %8s %8s %8s yaw%7s comps=%s" % (d0, base["name"][:36], base["world_x"],
                                                        base["world_y"], base["world_z"], base["yaw"], base["comps"]))
        for j in range(i + 1, min(i + 40, len(tree))):
            row = tree[j]
            if row["depth"] <= d0:
                break
            p("    %s| %-34s %8s %8s %8s yaw%7s %s" % (" " * (int(float(row["depth"])) - int(float(d0))),
                                                       row["name"][:34], row["world_x"], row["world_y"],
                                                       row["world_z"], row["yaw"], row["comps"]))

OUT.close()
print("ok")
