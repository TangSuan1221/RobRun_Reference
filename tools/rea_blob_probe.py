"""Probe the Settlement blob structure: strings, magic, and candidate position clusters."""
import re
import struct
from collections import Counter

blob = open("out/settlement_data.bin", "rb").read()
out = open("out/_blob_probe.txt", "w", encoding="utf-8")


def p(*a):
    out.write(" ".join(str(x) for x in a) + "\n")


p("size", len(blob))
p("head hex:", blob[:64].hex())
p("tail hex:", blob[-32:].hex())

# strings
strs = re.finditer(rb"[\x20-\x7e]{6,}", blob)
cnt = Counter()
locs = []
for m in strs:
    s = m.group().decode("ascii")
    cnt[s] += 1
    if len(locs) < 4000:
        locs.append((m.start(), s))
p("\n=== long ascii strings: %d distinct, %d total ===" % (len(cnt), sum(cnt.values())))
for s, c in cnt.most_common(40):
    p("%-60s x%d" % (s[:60], c))

for key in ("home_0", "home_1", "home_2", "storage", "shelv", "firstaid", "first_aid", "cargo", "collection", "playerhousebase", "door_single", "MoneyWorkbench", "PlotContainer"):
    hits = [(off, s) for off, s in locs if key.lower() in s.lower() and len(s) < 80]
    p("\n-- %-16s %d hits" % (key, len(hits)))
    for off, s in hits[:14]:
        p("   %9d  %s" % (off, s))

# float cluster scan: find runs of plausible position+quaternion records
p("\n=== scanning for Vector3+Quaternion records in mansion local space ===")
MX, MY, MZ = (-32.0, -4.0, -20.0), (-8.0, 9.0, 18.0)


def plausible(x, y, z):
    return MX[0] <= x <= MX[1] and MY[0] <= y <= MY[1] and MZ[0] <= z <= MZ[1]


runs = []
i = 0
n = len(blob)
hits = []
while i + 28 <= n:
    x, y, z = struct.unpack_from("<fff", blob, i)
    if plausible(x, y, z):
        q = struct.unpack_from("<ffff", blob, i + 12)
        qn = sum(v * v for v in q)
        if 0.90 < qn < 1.10:
            hits.append((i, (x, y, z), q))
            i += 28
            continue
    i += 4
p("plausible position+quat records: %d" % len(hits))
for h in hits[:200]:
    p("  %9d  pos(%.4f,%.4f,%.4f) q(%.4f,%.4f,%.4f,%.4f)" % (h[0], *h[1], *h[2]))

out.close()
print("ok", len(hits))
