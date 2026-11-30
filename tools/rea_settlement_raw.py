"""Extract the Settlement TextAsset as RAW BYTES (no lossy str round-trip), then probe."""
import os
import re
import struct
from collections import Counter

import UnityPy

UnityPy.config.FALLBACK_UNITY_VERSION = "6000.3.18f1"
AA = r"D:\SteamLibrary\steamapps\common\Rob Run\ROB RUN_Data\StreamingAssets\aa\StandaloneWindows64"
BUNDLE = os.path.join(AA, "location-settlement-data_assets_all.bundle")
OUT = "out/settlement_data.bin"

env = UnityPy.load(BUNDLE)
for obj in env.objects:
    if obj.type.name != "TextAsset":
        continue
    raw_all = obj.get_raw_data()
    # TextAsset layout: m_Name (string), m_Script (string = int32 len + bytes), m_PathName
    def rd_str(buf, off):
        (n,) = struct.unpack_from("<i", buf, off)
        off += 4
        n2 = (n + 3) & ~3
        return buf[off:off + n], off + n2

    name, off = rd_str(raw_all, 0)
    script, off2 = rd_str(raw_all, off)
    print("name=%r script_len=%d rawhdr=%d" % (name.decode("utf-8", "replace"), len(script), len(raw_all)))
    if name == b"Settlement" and len(script) > 1000000:
        with open(OUT, "wb") as fh:
            fh.write(script)
        print("saved", len(script))

blob = open(OUT, "rb").read()
out = open("out/_blob_probe.txt", "w", encoding="utf-8")


def p(*a):
    out.write(" ".join(str(x) for x in a) + "\n")


p("size", len(blob))
p("head hex:", blob[:96].hex())

cnt = Counter()
locs = []
for m in re.finditer(rb"[\x20-\x7e]{5,}", blob):
    s = m.group().decode("ascii")
    cnt[s] += 1
    if len(locs) < 20000:
        locs.append((m.start(), s))
p("\n=== ascii strings: %d distinct / %d total ===" % (len(cnt), sum(cnt.values())))
for s, c in cnt.most_common(30):
    p("%-70s x%d" % (s[:70], c))

for key in ("home_", "storage", "shelv", "firstaid", "cargo", "collection", "playerhouse", "door", "MoneyWorkbench", "Container", "bedroom", "kitchen", "toilet"):
    hits = [(off, s) for off, s in locs if key.lower() in s.lower() and len(s) < 90]
    p("\n-- %-15s %d hits" % (key, len(hits)))
    for off, s in hits[:12]:
        p("   %9d  %s" % (off, s))

out.close()
print("done")
