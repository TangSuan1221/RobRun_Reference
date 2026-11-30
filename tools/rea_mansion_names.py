"""Summarize node naming in the mansion prefab hierarchy: name -> count, sample worlds."""
import json
import re
from collections import Counter, defaultdict

with open("out/rea_mansion_hier.json", encoding="utf-8") as fh:
    data = json.load(fh)
nodes = data["nodes"]
print("total nodes", len(nodes))

# normalize names: strip trailing digits / _digits
def norm(n):
    return re.sub(r"[_\s]?\d+$", "", n)

cnt = Counter(norm(n["name"]) for n in nodes)
print("\n=== distinct normalized names:", len(cnt), "===")
for name, c in cnt.most_common(400):
    print(f"{c:5d}  {name}")
