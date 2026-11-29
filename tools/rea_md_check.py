"""Sanity check markdown tables: each block should have consistent cell counts."""
import re
import sys

path = sys.argv[1]
lines = open(path, encoding="utf-8").read().splitlines()
blocks = []
cur = []
for i, line in enumerate(lines, 1):
    if line.strip().startswith("|") and line.strip().endswith("|"):
        cur.append((i, line.count("|") - 1))
    else:
        if cur:
            blocks.append(cur)
            cur = []
if cur:
    blocks.append(cur)

bad = 0
for b in blocks:
    counts = {c for _, c in b}
    if len(counts) > 1:
        bad += 1
        print("MISMATCH block starting line", b[0][0], counts)
        for ln, c in b:
            print(" ", ln, c, lines[ln - 1][:120])
print("blocks", len(blocks), "bad", bad)
