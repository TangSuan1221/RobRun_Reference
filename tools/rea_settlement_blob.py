"""REA: extract the 15 MB 'Settlement' TextAsset blob and locate known door transforms inside it.

Purpose: MainBuildingDescription (storage/shelving/firstaid/cargo/collection slot positions)
is [BinarySerializable] and lives in this blob, NOT in the prefab. Doors are our ground truth:
their world positions are known from the prefab, so finding them anchors the record layout.
"""
import os
import struct
import sys

import UnityPy

UnityPy.config.FALLBACK_UNITY_VERSION = "6000.3.18f1"
AA = r"D:\SteamLibrary\steamapps\common\Rob Run\ROB RUN_Data\StreamingAssets\aa\StandaloneWindows64"
BUNDLE = os.path.join(AA, "location-settlement-data_assets_all.bundle")
OUT = "out/settlement_data.bin"

if not os.path.exists(OUT):
    env = UnityPy.load(BUNDLE)
    saved = 0
    for obj in env.objects:
        if obj.type.name != "TextAsset":
            continue
        d = obj.read()
        raw = d.m_Script if hasattr(d, "m_Script") else d.script
        if isinstance(raw, str):
            raw = raw.encode("utf-8", "surrogateescape")
        print("TextAsset name=%r size=%d" % (d.m_Name, len(raw)))
        if d.m_Name == "Settlement" and len(raw) > 1000000:
            with open(OUT, "wb") as fh:
                fh.write(raw)
            saved = len(raw)
    print("saved", saved)

blob = open(OUT, "rb").read()
print("blob size", len(blob))

# known door/window world positions (prefab ground truth)
KNOWN = [
    (-20.3839, 0.0986, -3.1414),
    (-12.7270, 0.0986, -6.0523),
    (-18.0430, 0.0986, -6.0523),
    (-25.3839, 0.0986, -3.1414),
    (-22.0732, 0.0986, 3.0489),
    (-22.0479, 0.0986, 15.2978),
    (-24.0478, 4.3990, -3.1629),
    (-26.3203, 4.3988, 7.1679),
    (-24.0478, 4.3986, -8.9416),
    (-29.3270, 5.4831, 2.1370),
    (-19.9911, 5.4824, -6.0932),
    (-19.9900, 5.4824, -12.6840),
    (-16.8090, 0.1007, -17.8710),
    (-28.3800, 4.6190, -2.4080),
    (-21.7784, 0.9590, -17.8040),
    (-25.2253, 1.3026, -11.7680),
    (-17.0319, 0.0986, 12.0129),
    (-16.6000, 0.0940, -3.0060),
    (-12.8840, 1.2890, -8.0860),
]


def find_f32_triplet(blob, x, y, z):
    """Find occurrences allowing float32 rounding: search on x value then verify y,z."""
    pat = struct.pack("<f", x)
    hits = []
    start = 0
    while True:
        i = blob.find(pat, start)
        if i < 0:
            break
        hits.append(i)
        start = i + 1
        if len(hits) > 4000:
            break
    good = []
    for i in hits:
        if i + 12 > len(blob):
            continue
        vy, vz = struct.unpack_from("<ff", blob, i + 4)
        if abs(vy - y) < 0.01 and abs(vz - z) < 0.01:
            good.append(i)
    return good


print("\n=== locating known transforms in blob ===")
found = {}
for (x, y, z) in KNOWN:
    g = find_f32_triplet(blob, x, y, z)
    found[(x, y, z)] = g
    print("(%9.4f,%8.4f,%9.4f) -> %d hits %s" % (x, y, z, len(g), g[:6]))

anchors = [(k, v[0]) for k, v in found.items() if v]
print("\nlocated %d / %d" % (len(anchors), len(KNOWN)))

if anchors:
    anchors.sort(key=lambda kv: kv[1])
    print("\n=== sorted offsets (byte offset in blob) ===")
    prev = None
    for k, off in anchors:
        delta = "" if prev is None else "  +%d" % (off - prev)
        print("off=%-9d %s%s" % (off, k, delta))
        prev = off

    # dump a hex window around the densest cluster
    base = anchors[0][1]
    with open("out/_settlement_window.txt", "w", encoding="utf-8") as fh:
        for k, off in anchors:
            fh.write("\n#### anchor %s at %d\n" % (k, off))
            s = max(0, off - 96)
            e = min(len(blob), off + 160)
            for p in range(s, e, 16):
                chunk = blob[p:p + 16]
                fh.write("%9d  %-48s |%s|\n" % (
                    p, " ".join("%02x" % b for b in chunk),
                    "".join(chr(b) if 32 <= b < 127 else "." for b in chunk)))
            # decode as floats/ints
            fh.write("  floats: ")
            for p in range(s, e - 4, 4):
                (v,) = struct.unpack_from("<f", blob, p)
                fh.write("%d:%.3f " % (p - off, v))
            fh.write("\n  int32 : ")
            for p in range(s, e - 4, 4):
                (v,) = struct.unpack_from("<i", blob, p)
                fh.write("%d:%d " % (p - off, v))
            fh.write("\n")
    print("\nwrote out/_settlement_window.txt")
