import json, re, sys, os

# 目标：确认 ROB RUN 是否有「州地图 prefab / 地图地形贴图」这类资产，用来比对截图是否为 ROB RUN 的州地图
pat = re.compile(r'realm', re.I)
hits = []
with open('out/mb_all.jsonl', encoding='utf-8') as f:
    for line in f:
        try:
            j = json.loads(line)
        except Exception:
            continue
        nm = j.get('name') or ''
        sc = j.get('script') or ''
        if pat.search(nm) or pat.search(sc):
            hits.append((j.get('bundle'), sc, nm))
print('name/script 含 realm 的 MonoBehaviour 数:', len(hits))
seen = set()
for b, sc, nm in hits:
    k = (sc, nm)
    if k in seen:
        continue
    seen.add(k)
    print('%-52s | %-34s | %s' % (b, sc, nm))
    if len(seen) > 60:
        break
