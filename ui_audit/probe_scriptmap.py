# -*- coding: utf-8 -*-
"""验证：MonoScript pathID 是否为跨包稳定的类名哈希，从而可解析自研控件类名。"""
import sys, os, collections
sys.path.insert(0, r'C:\Users\Lenovo\Desktop\robrun\tools\pylib')
import UnityPy

AA = r'D:\SteamLibrary\steamapps\common\Rob Run\ROB RUN_Data\StreamingAssets\aa\StandaloneWindows64'

# 1) 从 monoscripts 包建立 pathID -> 类名 全表
mono = [f for f in os.listdir(AA) if 'monoscripts' in f][0]
env = UnityPy.load(os.path.join(AA, mono))
script_map = {}
for obj in env.objects:
    if obj.type.name != 'MonoScript':
        continue
    try:
        ms = obj.read()
        script_map[obj.path_id] = getattr(ms, 'm_ClassName', '?')
    except Exception:
        pass
print('monoscripts bundle: %s  MonoScript 数 = %d' % (mono, len(script_map)), flush=True)
sample = list(script_map.items())[:8]
print('sample:', sample, flush=True)
env = None

# 2) 拿战斗包的 MonoBehaviour m_Script pathID，测命中率
target = [f for f in os.listdir(AA) if 'space-battle_assets_all' in f][0]
env = UnityPy.load(os.path.join(AA, target))
hit = miss = 0
mbc = collections.Counter()
miss_ids = collections.Counter()
for obj in env.objects:
    if obj.type.name != 'MonoBehaviour':
        continue
    try:
        tt = obj.read_typetree()
    except Exception:
        continue
    sid = (tt.get('m_Script') or {}).get('m_PathID', 0)
    if sid in script_map:
        hit += 1
        mbc[script_map[sid]] += 1
    else:
        miss += 1
        miss_ids[sid] += 1

print('battle MB: hit=%d miss=%d  命中率=%.1f%%' % (hit, miss, 100.0 * hit / max(1, hit + miss)), flush=True)
print('\n解析出的类名 TOP40:', flush=True)
for n, c in mbc.most_common(40):
    print('  %-52s %6d' % (n, c), flush=True)
print('\n未命中 TOP20 pathID:', miss_ids.most_common(20), flush=True)
print('类名总种数:', len(mbc), flush=True)
