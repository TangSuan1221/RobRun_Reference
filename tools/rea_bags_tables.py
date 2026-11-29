"""Generate markdown tables for the REA bag/keychain report."""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "out")

bags = json.load(open(os.path.join(OUT, "rea_bags.json"), encoding="utf-8"))
keys = json.load(open(os.path.join(OUT, "rea_keychains.json"), encoding="utf-8"))

lines = []
lines.append("### TABLE A - bags")
for r in bags:
    lods = (r.get("content") or {}).get("lods") or []
    s = lods[0]["size_m"] if lods else [0, 0, 0]
    lines.append("| `{}` | {} | {} | {}/{} | {} | {} | {} | {} | {:.0f}x{:.0f}x{:.0f} | {:.0f} |".format(
        r["id"], r["name"], r["rarity"], lods[0]["verts"], lods[0]["tris"],
        lods[1]["tris"], lods[2]["tris"], lods[3]["tris"], lods[4]["tris"],
        s[0] * 100, s[1] * 100, s[2] * 100, r["content"]["bundle_size"] / 1024))

lines.append("\n### TABLE B - attach")
for r in bags:
    b = r["bag_position_offset"]; e = r["bag_euler_angles"]; k = r["keychain_position_offset"]
    lines.append("| `{}` | {} | {:.1f}, {:.1f}, {:.1f} | {:.2f}, {:.2f}, {:.2f} | {:.1f}, {:.1f}, {:.1f} |".format(
        r["id"], r["strap_bone_id"], b[0] * 100, b[1] * 100, b[2] * 100,
        e[0], e[1], e[2], k[0] * 100, k[1] * 100, k[2] * 100))

lines.append("\n### TABLE K - keychains")
for r in keys:
    lods = (r.get("content") or {}).get("lods") or []
    if not lods:
        lines.append("| `{}` | - | {} | - | - | - | - |".format(r["id"], r["rarity"]))
        continue
    dim = lods[0].get("size_m") or lods[0].get("bounds_size_m")
    lines.append("| `{}` | {} | {} | {}/{} | {} | {} | {:.1f} |".format(
        r["id"], r["name"], r["rarity"], lods[0]["verts"], lods[0]["tris"],
        lods[1]["tris"], lods[2]["tris"], max(dim) * 100))

text = "\n".join(lines)
open(os.path.join(OUT, "rea_report_tables.md"), "w", encoding="utf-8").write(text)
print(text)
