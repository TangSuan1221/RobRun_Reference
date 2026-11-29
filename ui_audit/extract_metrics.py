# -*- coding: utf-8 -*-
"""
Rob Run UI 度量提取器
=====================
补齐两份「规范」所需的硬数据：

A. 布局度量（LayoutGroup / LayoutElement）→ 间距 & 内边距 & 元素固定尺寸规范
   Horizontal/VerticalLayoutGroup: m_Spacing, m_Padding(l/r/t/b), m_ChildForceExpand*
   GridLayoutGroup: m_CellSize, m_Spacing, m_Constraint/Count
   LayoutElement / LayoutElementWrap: min/preferred/flexible width & height
   ContentSizeFitter: horizontalFit/verticalFit

B. UI 精灵清单（全部 ui-spriteatlas* / ui-skincenter-icons* 包）→ 素材原生分辨率规范
   Sprite: name, rect(w,h), pixelsPerUnit, atlas 名, 变体(qhd/hd/4k)

输出（ui_audit/out/）：
  layout_metrics.json   原始聚合
  report_layout.md      间距 / 内边距 / 尺寸档 报告
  sprite_manifest.json  全部 UI 精灵（name → w×h → 所属图集）
  report_sprites.md     素材规格报告（按图集分组 + 尺寸分布）
"""
import sys, os, json, time, collections, traceback, statistics

sys.path.insert(0, r'C:\Users\Lenovo\Desktop\robrun\tools\pylib')
import UnityPy

AA = r'D:\SteamLibrary\steamapps\common\Rob Run\ROB RUN_Data\StreamingAssets\aa\StandaloneWindows64'
OUT = r'C:\Users\Lenovo\Desktop\robrun\ui_audit\out'
os.makedirs(OUT, exist_ok=True)

UI_BUNDLES = ['space-battle_assets_all', 'space-global_assets_all', 'space-realm_assets_all',
              'space-mainmenu_assets_all', 'inbuild_assets_all', 'location-prison-data_assets_all',
              'location-hub-data_assets_all']
LAYOUT_CLASSES = {'HorizontalLayoutGroup', 'VerticalLayoutGroup', 'GridLayoutGroup',
                  'LayoutElement', 'LayoutElementWrap', 'ContentSizeFitter',
                  'ContentSizeFitterWrap', 'AspectRatioFitter', 'LayoutGroupElement',
                  'LayoutElementProxy', 'ScrollRect'}


def script_map():
    mono = [f for f in os.listdir(AA) if 'monoscripts' in f][0]
    env = UnityPy.load(os.path.join(AA, mono))
    m = {}
    for obj in env.objects:
        if obj.type.name != 'MonoScript':
            continue
        try:
            m[obj.path_id] = getattr(obj.read(), 'm_ClassName', '?')
        except Exception:
            pass
    env = None
    return m


SCRIPT = script_map()


def fnum(v, d=0.0):
    try:
        return round(float(v), 2)
    except Exception:
        return d


def main():
    t0 = time.time()
    spacing = collections.Counter()
    padding = collections.Counter()
    pad_by_class = collections.defaultdict(collections.Counter)
    cell = collections.Counter()
    le_w_min, le_w_pref = collections.Counter(), collections.Counter()
    le_h_min, le_h_pref = collections.Counter(), collections.Counter()
    child_align = collections.Counter()
    variants = collections.Counter()

    for key in UI_BUNDLES:
        ms = [f for f in os.listdir(AA) if f.endswith('.bundle') and key in f]
        if not ms:
            continue
        path = os.path.join(AA, ms[0])
        print('>> layout: %s' % key, flush=True)
        try:
            env = UnityPy.load(path)
        except Exception:
            traceback.print_exc()
            continue
        for obj in env.objects:
            if obj.type.name != 'MonoBehaviour':
                continue
            try:
                tt = obj.read_typetree()
            except Exception:
                continue
            sid = (tt.get('m_Script') or {}).get('m_PathID', 0)
            cls = SCRIPT.get(sid)
            if cls not in LAYOUT_CLASSES:
                continue
            if 'm_Spacing' in tt and cls != 'GridLayoutGroup':
                spacing[fnum(tt.get('m_Spacing'))] += 1
            if cls == 'GridLayoutGroup':
                spacing[fnum(tt.get('m_Spacing', {}).get('y', 0) if isinstance(tt.get('m_Spacing'), dict) else 0)] += 1
                cs = tt.get('m_CellSize') or {}
                if isinstance(cs, dict):
                    cell['%sx%s' % (fnum(cs.get('x')), fnum(cs.get('y')))] += 1
            p = tt.get('m_Padding')
            if isinstance(p, dict):
                vals = tuple(fnum(p.get(k)) for k in ('m_Left', 'm_Right', 'm_Top', 'm_Bottom'))
                if any(vals):
                    padding[vals] += 1
                    pad_by_class[cls][vals] += 1
            if 'm_ChildAlignment' in tt:
                child_align[fnum(tt.get('m_ChildAlignment'), -1)] += 1
            for src, dst in (('m_MinWidth', le_w_min), ('m_PreferredWidth', le_w_pref),
                             ('m_MinHeight', le_h_min), ('m_PreferredHeight', le_h_pref)):
                if src in tt:
                    v = fnum(tt.get(src), -1)
                    if v > 0:
                        dst[v] += 1
            if cls in ('ContentSizeFitter', 'ContentSizeFitterWrap'):
                variants['%s fitH=%s fitV=%s' % (cls, tt.get('m_HorizontalFit'), tt.get('m_VerticalFit'))] += 1
        env = None

    lay = {'spacing': spacing.most_common(), 'padding': [{'v': list(k), 'n': n} for k, n in padding.most_common()],
           'cellSize': cell.most_common(), 'wMin': le_w_min.most_common(), 'wPref': le_w_pref.most_common(),
           'hMin': le_h_min.most_common(), 'hPref': le_h_pref.most_common(),
           'childAlign': child_align.most_common(), 'fitter': variants.most_common()}
    with open(os.path.join(OUT, 'layout_metrics.json'), 'w', encoding='utf-8') as fh:
        json.dump(lay, fh, ensure_ascii=False, indent=1)

    L = ['# Rob Run UI 布局度量（间距 / 内边距 / 元素尺寸档）', '',
         '数据源：7 个含 UI 的 Addressables 包中全部 LayoutGroup / LayoutElement / ContentSizeFitter 的序列化字段实测。',
         '', '## 1. 布局组间距 `m_Spacing`（出现次数）', '', '| 间距 | 次数 |', '|---:|---:|']
    for v, n in spacing.most_common(24):
        L.append('| %s px | %d |' % (v, n))
    L += ['', '## 2. 布局组内边距 `m_Padding`（左/右/上/下）', '', '| L,R,T,B | 次数 | 主要组件 |', '|---|---:|---|']
    for k, n in padding.most_common(20):
        owners = '；'.join('%s:%d' % (c, d[k]) for c, d in pad_by_class.items() if k in d)[:120]
        L.append('| %s | %d | %s |' % (list(k), n, owners))
    L += ['', '## 3. GridLayoutGroup 单元格尺寸', '', '| cellSize | 次数 |', '|---|---:|']
    for v, n in cell.most_common(20):
        L.append('| %s | %d |' % (v, n))
    for title, dd in (('LayoutElement 最小宽 `m_MinWidth`', le_w_min),
                      ('LayoutElement 首选宽 `m_PreferredWidth`', le_w_pref),
                      ('LayoutElement 最小高 `m_MinHeight`', le_h_min),
                      ('LayoutElement 首选高 `m_PreferredHeight`', le_h_pref)):
        L += ['', '## %s' % title, '', '| 值 | 次数 |', '|---:|---:|']
        for v, n in dd.most_common(18):
            L.append('| %s px | %d |' % (v, n))
    L += ['', '## 4. ContentSizeFitter 模式', '', '| 模式 | 次数 |', '|---|---:|']
    for v, n in variants.most_common(12):
        L.append('| %s | %d |' % (v, n))
    L.append('')
    with open(os.path.join(OUT, 'report_layout.md'), 'w', encoding='utf-8') as fh:
        fh.write('\n'.join(L))

    # ---------------- B. UI 精灵清单 ----------------
    sprite_bundles = [f for f in os.listdir(AA)
                      if f.endswith('.bundle') and ('ui-spriteatlas' in f or 'ui-skincenter-icons' in f)]
    sprite_bundles.sort()
    print('\n>> sprites: %d bundles' % len(sprite_bundles), flush=True)
    sprites = []
    by_atlas = collections.Counter()
    size_hist = collections.Counter()
    for i, f in enumerate(sprite_bundles):
        path = os.path.join(AA, f)
        atlas = f.replace('.bundle', '')
        variant = 'qhd'
        for t in ('4k', 'hd', 'qhd'):
            if t in f:
                variant = t
                break
        try:
            env = UnityPy.load(path)
        except Exception:
            continue
        n_ok = 0
        for obj in env.objects:
            if obj.type.name != 'Sprite':
                continue
            try:
                sp = obj.read()
                name = getattr(sp, 'm_Name', '?')
                r = getattr(sp, 'm_Rect', None)
                w = fnum(getattr(r, 'width', 0) if r is not None else 0)
                h = fnum(getattr(r, 'height', 0) if r is not None else 0)
                sprites.append({'name': name, 'w': w, 'h': h, 'atlas': atlas, 'variant': variant})
                by_atlas[atlas] += 1
                size_hist['%gx%g' % (w, h)] += 1
                n_ok += 1
            except Exception:
                pass
        print('  [%d/%d] %-62s sprites=%d' % (i + 1, len(sprite_bundles), f[:62], n_ok), flush=True)
        env = None

    with open(os.path.join(OUT, 'sprite_manifest.json'), 'w', encoding='utf-8') as fh:
        json.dump({'count': len(sprites), 'sprites': sprites}, fh, ensure_ascii=False, indent=0)

    S = ['# Rob Run UI 精灵素材清单（批量替换的素材规格）', '',
         '共 **%d** 个 UI 精灵，来自 **%d** 个图集包。' % (len(sprites), len(by_atlas)), '',
         '>`variant` = 图集分辨率档：`qhd` / `hd` / `4k`（同一图集三种分辨率各一份，替换时须三档同改或按目标平台选档）。',
         '', '## 1. 图集 → 精灵数', '', '| 图集包 | 精灵数 |', '|---|---:|']
    for a, n in by_atlas.most_common():
        S.append('| `%s` | %d |' % (a, n))
    S += ['', '## 2. 精灵尺寸分布（原生像素，按出现次数）', '', '| 尺寸 | 次数 |', '|---|---:|']
    for v, n in size_hist.most_common(60):
        S.append('| %s | %d |' % (v, n))
    ws = [s['w'] for s in sprites if s['w'] > 0]
    hs = [s['h'] for s in sprites if s['h'] > 0]
    if ws:
        S += ['', '## 3. 尺寸统计', '',
              '| 指标 | 宽 | 高 |', '|---|---:|---:|',
              '| 中位数 | %g | %g |' % (statistics.median(ws), statistics.median(hs)),
              '| 最小 | %g | %g |' % (min(ws), min(hs)),
              '| 最大 | %g | %g |' % (max(ws), max(hs))]
    S += ['', '## 4. 全部精灵（按图集分组，name @ wxh）', '']
    cur = None
    for s in sorted(sprites, key=lambda x: (x['atlas'], x['name'])):
        if s['atlas'] != cur:
            cur = s['atlas']
            S.append('\n### `%s`\n' % cur)
        S.append('- `%s` — %g×%g' % (s['name'], s['w'], s['h']))
    S.append('')
    with open(os.path.join(OUT, 'report_sprites.md'), 'w', encoding='utf-8') as fh:
        fh.write('\n'.join(S))

    print('\n间距 TOP: %s' % spacing.most_common(10), flush=True)
    print('内边距 TOP: %s' % padding.most_common(8), flush=True)
    print('精灵总数 %d；尺寸 TOP: %s' % (len(sprites), size_hist.most_common(12)), flush=True)
    print('DONE in %.1fs' % (time.time() - t0), flush=True)


if __name__ == '__main__':
    main()
