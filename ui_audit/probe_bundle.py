# -*- coding: utf-8 -*-
"""Probe a single Addressables bundle: object type census + RectTransform sample."""
import sys, collections, json
sys.path.insert(0, r'C:\Users\Lenovo\Desktop\robrun\tools\pylib')
import UnityPy

path = sys.argv[1]
env = UnityPy.load(path)

types = collections.Counter()
rt_samples = []
go_names = []
for obj in env.objects:
    t = obj.type.name
    types[t] += 1
    if t == 'RectTransform' and len(rt_samples) < 3:
        try:
            d = obj.read()
            rt_samples.append({
                'm_Name': getattr(d, 'm_Name', None),
                'm_AnchorMin': list(getattr(d, 'm_AnchorMin', [])),
                'm_AnchorMax': list(getattr(d, 'm_AnchorMax', [])),
                'm_AnchoredPosition': list(getattr(d, 'm_AnchoredPosition', [])),
                'm_SizeDelta': list(getattr(d, 'm_SizeDelta', [])),
                'm_Pivot': list(getattr(d, 'm_Pivot', [])),
                'm_LocalScale': list(getattr(d, 'm_LocalScale', [])),
            })
        except Exception as e:
            rt_samples.append({'error': repr(e)})
    if t == 'GameObject' and len(go_names) < 5:
        try:
            go_names.append(obj.read().m_Name)
        except Exception as e:
            go_names.append(repr(e))

print('BUNDLE:', path)
print('--- type census (top 40) ---')
for k, v in types.most_common(40):
    print('%-28s %d' % (k, v))
print('--- RectTransform samples ---')
print(json.dumps(rt_samples, ensure_ascii=False, indent=1))
print('--- GameObject name samples ---')
print(json.dumps(go_names, ensure_ascii=False))
