"""List direct children of Interactive / Draft_Interactive with coords + components."""
import csv

tree = []
with open("out/rea_mansion_tree.tsv", encoding="utf-8") as fh:
    for row in csv.DictReader(fh, delimiter="\t"):
        tree.append(row)

targets = ["playerhousebase_02_Runtime/Interactive", "playerhousebase_02_Runtime/Interactive/Draft_Interactive"]
out = open("out/_interactive_children.txt", "w", encoding="utf-8")
for t in targets:
    rows = [r for r in tree if r["path"] == t]
    if not rows:
        out.write("MISSING %s\n" % t)
        continue
    d0 = rows[0]["depth"]
    out.write("\n=== direct children of %s (depth %s) ===\n" % (t, d0))
    started = False
    for r in tree:
        if r is rows[0]:
            started = True
            continue
        if not started:
            continue
        if float(r["depth"]) <= float(d0):
            break
        if float(r["depth"]) == float(d0) + 1:
            out.write("%-44s %9s %9s %9s yaw%7s  comps=%s\n" % (
                r["name"][:44], r["world_x"], r["world_y"], r["world_z"], r["yaw"], r["comps"]))
out.close()
print("ok")
