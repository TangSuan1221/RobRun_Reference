"""Print depth-N structure of the mansion tree TSV."""
import csv
import sys

depth_target = int(sys.argv[1]) if len(sys.argv) > 1 else 2
max_rows = int(sys.argv[2]) if len(sys.argv) > 2 else 400

rows = []
with open("out/rea_mansion_tree.tsv", encoding="utf-8") as fh:
    r = csv.reader(fh, delimiter="\t")
    next(r)
    for row in r:
        rows.append(row)

print("total rows", len(rows))
sel = [x for x in rows if x[0].isdigit() and int(x[0]) == depth_target]
print("depth", depth_target, "count", len(sel))
for x in sel[:max_rows]:
    print("%9s %9s %9s yaw%7s  %-46s <- %s" % (x[1], x[2], x[3], x[4], x[5][:46], x[7][:90]))
