"""List GameObject names containing plot/spot in the settlement bundle."""
import json
import os
from collections import Counter

import UnityPy

UnityPy.config.FALLBACK_UNITY_VERSION = "6000.3.18f1"
AA = r"C:\game\steamapps\common\Rob Run\ROB RUN_Data\StreamingAssets\aa\StandaloneWindows64"
BUNDLE = os.path.join(AA, "location-settlement-data_assets_all.bundle")

env = UnityPy.load(BUNDLE)
names = Counter()
samples = []
for obj in env.objects:
    if obj.type.name != "GameObject":
        continue
    try:
        data = obj.read()
        name = data.m_Name or ""
    except Exception:
        continue
    low = name.lower()
    if "plot" in low or "spot" in low:
        names[name] += 1
        if len(samples) < 120:
            samples.append(name)

print("unique", len(names), "total", sum(names.values()))
for name, count in names.most_common(80):
    print(count, name)
with open("out/rea_plot_names.json", "w", encoding="utf-8") as fh:
    json.dump(names.most_common(), fh, ensure_ascii=False, indent=1)
