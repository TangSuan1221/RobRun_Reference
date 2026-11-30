"""Search mansion tree / colliders / anchors TSV for keywords; aggregate by group."""
import csv
import sys
from collections import Counter, defaultdict

tree = []
with open("out/rea_mansion_tree.tsv", encoding="utf-8") as fh:
    r = csv.reader(fh, delimiter="\t")
    next(r)
    for row in r:
        if len(row) >= 8:
            tree.append(row)

kw = [k.lower() for k in sys.argv[1:]] or ["slot"]
print("=== tree hits for", kw, "===")
hits = defaultdict(list)
for row in tree:
    txt = (row[5] + " " + row[6] + " " + row[7]).lower()
    for k in kw:
        if k in txt:
            hits[k].append(row)
for k in kw:
    print(f"\n-- {k}: {len(hits[k])} hits")
    for row in hits[k][:80]:
        print("  d%-2s %8s %8s %8s yaw%7s  %-40s <- %s" % (row[0], row[1], row[2], row[3], row[4], row[5][:40], row[7][:80]))
