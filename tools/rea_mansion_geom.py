"""Analyse mansion per-object bboxes: find floor slabs, walls, and the house envelope."""
import csv

rows = []
with open("out/model_bboxes.tsv", encoding="utf-8") as fh:
    for r in csv.DictReader(fh, delimiter="\t"):
        if r["folder"] == "home_2_Mansion":
            rows.append(r)

print("mansion objects:", len(rows))


def f(r, k):
    return float(r[k])


print("\n=== top 25 by footprint area (sx*sz) ===")
for r in sorted(rows, key=lambda r: -f(r, "sx") * f(r, "sz"))[:25]:
    print("%-52s %7.2f x %6.2f x %7.2f  min(%8.2f,%7.2f,%8.2f)" % (
        r["object"][:52], f(r, "sx"), f(r, "sy"), f(r, "sz"), f(r, "minx"), f(r, "miny"), f(r, "minz")))

print("\n=== slab candidates: sy < 0.35 and area > 30 ===")
for r in sorted(rows, key=lambda r: -f(r, "sx") * f(r, "sz")):
    if f(r, "sy") < 0.35 and f(r, "sx") * f(r, "sz") > 30:
        print("%-52s %7.2f x %6.2f x %7.2f  min(%8.2f,%7.2f,%8.2f)" % (
            r["object"][:52], f(r, "sx"), f(r, "sy"), f(r, "sz"), f(r, "minx"), f(r, "miny"), f(r, "minz")))

print("\n=== objects whose bbox spans y 0..9 at 1F (walls): sy > 2.5 and miny < 1.0 ===")
n = 0
for r in sorted(rows, key=lambda r: -f(r, "sy")):
    if f(r, "sy") > 2.5 and f(r, "miny") < 1.0:
        n += 1
        if n <= 30:
            print("%-52s %7.2f x %6.2f x %7.2f  min(%8.2f,%7.2f,%8.2f)" % (
                r["object"][:52], f(r, "sx"), f(r, "sy"), f(r, "sz"), f(r, "minx"), f(r, "miny"), f(r, "minz")))
print("total:", n)

print("\n=== distinct object name prefixes (first 3 tokens) ===")
from collections import Counter
c = Counter()
for r in rows:
    tok = "_".join(r["object"].split("_")[:2])
    c[tok] += 1
for k, v in c.most_common(40):
    print("%-40s %d" % (k, v))
