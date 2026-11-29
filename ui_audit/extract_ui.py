# -*- coding: utf-8 -*-
"""
Rob Run UI 全量提取器 v2
========================
在 v1（层级 + 锚点 + 解算矩形）基础上新增：
  * 跨包 MonoScript 名单解析（pathID = 类名哈希，已实测 100% 命中）→ 真实控件类名
  * 每个组件的真实尺寸统计（用于「尺寸规范」）
  * TextMeshProUGUI 字号 / 颜色抽样（用于「字号阶 / 色彩令牌」）
  * Image 家族 m_Color 抽样（用于「游戏 UI 实际色板」）

输出（ui_audit/out/）：
  ui_tree.json           完整机器数据
  ui_data.js             window.RR_UI = {...}
  report_components.md   组件库清单（类名 → 实例数 → 尺寸统计 → 锚点模式）
  report_geometry.md     层级 / 屏幕范围报告
  report_tokens.md       字号阶 / 色彩阶 / 图标尺寸
"""
import sys, os, json, time, collections, traceback, statistics

sys.path.insert(0, r'C:\Users\Lenovo\Desktop\robrun\tools\pylib')
import UnityPy

AA = r'D:\SteamLibrary\steamapps\common\Rob Run\ROB RUN_Data\StreamingAssets\aa\StandaloneWindows64'
OUT = r'C:\Users\Lenovo\Desktop\robrun\ui_audit\out'
os.makedirs(OUT, exist_ok=True)

TARGETS = [
    'space-battle_assets_all',
    'space-global_assets_all',
    'space-realm_assets_all',
    'space-mainmenu_assets_all',
    'space-global_scenes_all',
    'inbuild_assets_all',
    'location-prison-data_assets_all',
    'location-hub-data_assets_all',
    'location-city-standalone_scenes_city_standalone.unity',
    'scriptableobjects_assets_all',
]

MAX_TREE_NODES = 60000
MAX_CHILDREN_PER_ROOT = 400
STYLE_CLASSES = {'Image', 'ImageExtend', 'SlicedFilledImage', 'RawImage',
                 'TextMeshProUGUI', 'Text', 'TextLabel'}
MAX_SAMPLES_PER_CLASS = 6000


# ---------------- 全局脚本名单 ----------------
def build_script_map():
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


SCRIPT_MAP = build_script_map()


def xy(d):
    d = d or {}
    try:
        return float(d.get('x', 0.0)), float(d.get('y', 0.0))
    except Exception:
        return 0.0, 0.0


def col(d):
    d = d or {}
    try:
        return [round(float(d.get(k, 0.0)), 3) for k in ('r', 'g', 'b', 'a')]
    except Exception:
        return None


class BundleUI:
    def __init__(self, path, key):
        self.path, self.key = path, key
        self.go_tree, self.rt_tree = {}, {}
        self.mono_class, self.comp_type = {}, {}
        self.comp_go = {}
        self.canvas, self.scaler = [], {}
        self.type_counts = collections.Counter()
        self.roots = []
        self.node_style = {}      # rtid -> style dict

    def load(self):
        self.env = UnityPy.load(self.path)
        byid = {}
        for obj in self.env.objects:
            byid[obj.path_id] = obj
            self.type_counts[obj.type.name] += 1
        self.byid = byid

        rt_ids, go_ids, canvas_ids = [], [], []
        for pid, obj in byid.items():
            t = obj.type.name
            if t == 'RectTransform':
                rt_ids.append(pid)
            elif t == 'GameObject':
                go_ids.append(pid)
            elif t == 'Canvas':
                canvas_ids.append(pid)
            elif t == 'MonoScript':
                try:
                    self.mono_class[pid] = getattr(obj.read(), 'm_ClassName', '?')
                except Exception:
                    pass
        # 合并全局名单（本地优先）
        for k, v in SCRIPT_MAP.items():
            self.mono_class.setdefault(k, v)

        for pid in go_ids:
            try:
                tt = byid[pid].read_typetree()
            except Exception:
                continue
            comps = []
            for c in tt.get('m_Component', []) or []:
                cid = (c.get('component') or {}).get('m_PathID')
                if cid:
                    comps.append(cid)
            self.go_tree[pid] = {'name': tt.get('m_Name', '') or '?',
                                 'components': comps,
                                 'layer': tt.get('m_Layer', 0),
                                 'active': bool(tt.get('m_IsActive', 1))}

        for pid in rt_ids:
            try:
                tt = byid[pid].read_typetree()
            except Exception:
                continue
            self.rt_tree[pid] = {
                'go': (tt.get('m_GameObject') or {}).get('m_PathID', 0),
                'father': (tt.get('m_Father') or {}).get('m_PathID', 0),
                'children': [c.get('m_PathID', 0) for c in (tt.get('m_Children') or [])],
                'anchorMin': xy(tt.get('m_AnchorMin')),
                'anchorMax': xy(tt.get('m_AnchorMax')),
                'anchoredPos': xy(tt.get('m_AnchoredPosition')),
                'sizeDelta': xy(tt.get('m_SizeDelta')),
                'pivot': xy(tt.get('m_Pivot')) or (0.5, 0.5),
                'scale': xy(tt.get('m_LocalScale')),
                'localPos': xy(tt.get('m_LocalPosition')),
            }

        for pid in canvas_ids:
            try:
                tt = byid[pid].read_typetree()
            except Exception:
                tt = {}
            gid = (tt.get('m_GameObject') or {}).get('m_PathID', 0)
            self.canvas.append({'canvas': pid, 'go': gid,
                                'name': self.go_tree.get(gid, {}).get('name', '?'),
                                'renderMode': tt.get('m_RenderMode', -1),
                                'sortingOrder': tt.get('m_SortingOrder', 0)})

        # 组件类名解析
        ui_gos = {rt['go'] for rt in self.rt_tree.values()}
        need = []
        for gid in ui_gos:
            for cid in self.go_tree.get(gid, {}).get('components', []):
                need.append((cid, gid))
        for cid, gid in need:
            self.comp_go[cid] = gid
            obj = byid.get(cid)
            if obj is None:
                continue
            tn = obj.type.name
            if tn != 'MonoBehaviour':
                self.comp_type[cid] = tn
                continue
            cls = None
            tt = None
            try:
                tt = obj.read_typetree()
                sid = (tt.get('m_Script') or {}).get('m_PathID', 0)
                cls = self.mono_class.get(sid) or ('MonoBehaviour#%d' % sid)
            except Exception:
                cls = 'MonoBehaviour'
            self.comp_type[cid] = cls
            if cls == 'CanvasScaler':
                self.scaler[self.go_tree.get(gid, {}).get('name', '?')] = {
                    'uiScaleMode': tt.get('m_UiScaleMode'),
                    'referenceResolution': tt.get('m_ReferenceResolution'),
                    'screenMatchMode': tt.get('m_ScreenMatchMode'),
                    'matchWidthOrHeight': tt.get('m_MatchWidthOrHeight'),
                    'referencePixelsPerUnit': tt.get('m_ReferencePixelsPerUnit'),
                    'scaleFactor': tt.get('m_ScaleFactor'),
                }
            elif cls in STYLE_CLASSES and tt is not None:
                st = {}
                c = col(tt.get('m_Color'))
                if c and any(c[:3]):
                    st['color'] = c
                if cls in ('TextMeshProUGUI', 'Text', 'TextLabel'):
                    fs = tt.get('m_fontSize')
                    if fs:
                        try:
                            st['fontSize'] = round(float(fs), 2)
                        except Exception:
                            pass
                    for k, o in (('m_enableAutoSizing', 'autoSize'),
                                 ('m_fontSizeMin', 'fontMin'),
                                 ('m_fontSizeMax', 'fontMax')):
                        if k in tt and tt[k]:
                            st[o] = tt[k] if not isinstance(tt[k], float) else round(tt[k], 2)
                    txt = tt.get('m_text')
                    if isinstance(txt, str) and txt.strip():
                        st['text'] = txt.strip()[:48]
                if st:
                    self.node_style[cid] = st

        for pid, rt in self.rt_tree.items():
            if rt['father'] not in self.rt_tree:
                self.roots.append(pid)
        return self

    @staticmethod
    def solve(parent_rect, rt):
        px, py, pw, ph = parent_rect
        aminx, aminy = rt['anchorMin']
        amaxx, amaxy = rt['anchorMax']
        pvx, pvy = rt['pivot']
        if pvx == 0.0 and pvy == 0.0:
            pvx = pvy = 0.5
        sdx, sdy = rt['sizeDelta']
        apx, apy = rt['anchoredPos']
        ax_min, ax_max = px + aminx * pw, px + amaxx * pw
        ay_min, ay_max = py + aminy * ph, py + amaxy * ph
        w = (ax_max - ax_min) + sdx
        h = (ay_max - ay_min) + sdy
        refx = ax_min + (ax_max - ax_min) * pvx
        refy = ay_min + (ay_max - ay_min) * pvy
        return (refx + apx - pvx * w, refy + apy - pvy * h, w, h)

    def build(self):
        out, visited = [], set()
        canvas_by_go = {c['go']: c for c in self.canvas}

        def walk(rtid, parent_rect, depth, screen):
            if rtid in visited or rtid not in self.rt_tree:
                return None
            visited.add(rtid)
            rt = self.rt_tree[rtid]
            x, y, w, h = self.solve(parent_rect, rt)
            gid = rt['go']
            go = self.go_tree.get(gid, {})
            comps, style = [], {}
            for cid in go.get('components', []):
                tn = self.comp_type.get(cid)
                if tn and tn not in ('Transform', 'RectTransform'):
                    comps.append(tn)
                    if cid in self.node_style:
                        style[tn] = self.node_style[cid]
            node = {'id': rtid, 'go': gid, 'name': go.get('name', '?') or '?',
                    'active': go.get('active', True), 'depth': depth,
                    'rect': [round(x, 2), round(y, 2), round(w, 2), round(h, 2)],
                    'sizeDelta': [round(v, 2) for v in rt['sizeDelta']],
                    'anchorMin': rt['anchorMin'], 'anchorMax': rt['anchorMax'],
                    'pivot': rt['pivot'],
                    'components': comps, 'children': []}
            if style:
                node['style'] = style
            cx, cy, cw, ch = screen
            if cw and ch:
                node['pct'] = [round((x - cx) / cw * 100, 2), round((y - cy) / ch * 100, 2),
                               round(w / cw * 100, 2), round(h / ch * 100, 2)]
            for c in rt['children'][:MAX_CHILDREN_PER_ROOT]:
                cn = walk(c, (x, y, w, h), depth + 1, screen)
                if cn:
                    node['children'].append(cn)
            return node

        for rtid in self.roots:
            rt = self.rt_tree[rtid]
            gid = rt['go']
            go = self.go_tree.get(gid, {})
            cv = canvas_by_go.get(gid)
            sx, sy = rt['sizeDelta']
            sx = sx if sx > 0 else 1920.0
            sy = sy if sy > 0 else 1080.0
            screen = self.solve((0.0, 0.0, sx, sy), rt)
            node = walk(rtid, (0.0, 0.0, sx, sy), 0, screen)
            if node is None:
                continue
            info = {'bundle': self.key, 'rootName': go.get('name', '?') or '?',
                    'isCanvas': cv is not None, 'canvasSize': [sx, sy],
                    'renderMode': cv['renderMode'] if cv else None,
                    'sortingOrder': cv['sortingOrder'] if cv else None}
            if cv:
                info['canvasName'] = cv['name']
                info['scaler'] = self.scaler.get(cv['name'])
            out.append({'canvas': info, 'root': node})
        return out


def node_count(n):
    return 1 + sum(node_count(c) for c in n.get('children', []))


def flatten(n, acc=None):
    acc = acc if acc is not None else []
    acc.append(n)
    for c in n.get('children', []):
        flatten(c, acc)
    return acc


def pct(vals, p):
    if not vals:
        return 0
    s = sorted(vals)
    i = min(len(s) - 1, max(0, int(round((len(s) - 1) * p))))
    return s[i]


def main():
    t0 = time.time()
    all_bundles = {}
    comp_count = collections.Counter()
    comp_w = collections.defaultdict(list)
    comp_h = collections.defaultdict(list)
    comp_anchor = collections.defaultdict(collections.Counter)
    comp_sites = collections.defaultdict(list)
    font_sizes = collections.Counter()
    font_by_class = collections.defaultdict(collections.Counter)
    colors = collections.Counter()
    color_by_class = collections.defaultdict(collections.Counter)
    canvas_info = []
    geom = ['# Rob Run UI 尺寸 / 屏幕范围报告',
            '',
            '坐标系：Unity 约定，Y 轴向上。`rect` = `[x, y, w, h]`，单位 = Canvas 参考分辨率像素；',
            '`pct` = `[x%, y%, w%, h%]` 相对 Canvas 根矩形（即该组件在屏幕中的百分比范围）。',
            '锚点已全部解算为绝对矩形，可直接换算到任意分辨率。',
            '']

    for key in TARGETS:
        matches = [f for f in os.listdir(AA) if f.endswith('.bundle') and key in f]
        if not matches:
            continue
        fname = matches[0]
        path = os.path.join(AA, fname)
        mb = os.path.getsize(path) / 1048576
        print('\n===== %s (%.1f MB) =====' % (fname, mb), flush=True)
        try:
            b = BundleUI(path, key).load()
            trees = b.build()
        except Exception:
            traceback.print_exc()
            continue

        total = sum(node_count(t['root']) for t in trees)
        print('  roots=%d nodes=%d canvases=%d' % (len(trees), total, len(b.canvas)), flush=True)

        for t in trees:
            ci = t['canvas']
            canvas_info.append({'bundle': key, 'canvas': ci.get('canvasName'),
                                'root': ci['rootName'], 'isCanvas': ci['isCanvas'],
                                'canvasSize': ci['canvasSize'],
                                'renderMode': ci.get('renderMode'),
                                'scaler': ci.get('scaler')})
            for n in flatten(t['root']):
                w, h = n['rect'][2], n['rect'][3]
                anc = '%s→%s' % (n['anchorMin'], n['anchorMax'])
                for c in n['components']:
                    comp_count[c] += 1
                    if len(comp_w[c]) < MAX_SAMPLES_PER_CLASS:
                        comp_w[c].append(w)
                        comp_h[c].append(h)
                    if comp_count[c] <= 400:
                        comp_anchor[c][anc] += 1
                    if len(comp_sites[c]) < 30:
                        comp_sites[c].append(n['name'])
                for cls, st in (n.get('style') or {}).items():
                    if 'fontSize' in st:
                        fs = st['fontSize']
                        if 4 <= fs <= 200:
                            font_sizes[round(fs, 1)] += 1
                            font_by_class[cls][round(fs, 1)] += 1
                    if 'color' in st:
                        c4 = st['color']
                        if c4[3] > 0.02:
                            hx = '#%02x%02x%02x' % tuple(int(round(v * 255)) for v in c4[:3])
                            colors[hx] += 1
                            color_by_class[cls][hx] += 1

        all_bundles[key] = {'file': fname, 'sizeMB': round(mb, 1),
                            'canvases': b.canvas, 'scalers': b.scaler,
                            'typeCounts': dict(b.type_counts),
                            'trees': trees if total <= MAX_TREE_NODES else [],
                            'nodeCount': total}

        # 单包几何
        geom.append('## %s（`%s`，%.1f MB）' % (key, fname, mb))
        geom.append('')
        geom.append('- Canvas：%d；UI 根树：%d；RectTransform 节点：%d' % (len(b.canvas), len(trees), total))
        if b.scaler:
            geom.append('- CanvasScaler：`%s`' % json.dumps(b.scaler, ensure_ascii=False))
        for cvi in b.canvas:
            geom.append('  - Canvas `%s` renderMode=%s sortingOrder=%s'
                        % (cvi['name'], cvi['renderMode'], cvi['sortingOrder']))
        geom.append('')
        for t in trees[:60]:
            ci = t['canvas']
            geom.append('### %s / %s（根 `%s`）' % (key, ci.get('canvasName', '-'), ci['rootName']))
            geom.append('')
            geom.append('canvasSize=%s renderMode=%s' % (ci['canvasSize'], ci.get('renderMode')))
            geom.append('')
            geom.append('| 深 | 名称 | 组件 | rect [x,y,w,h] | 屏幕% | sizeDelta |')
            geom.append('|---:|---|---|---|---|---|')
            for n in flatten(t['root']):
                if n['depth'] > 2:
                    continue
                geom.append('| %d | `%s` | %s | %s | %s | %s |' % (
                    n['depth'], n['name'].replace('|', '/'),
                    ','.join(n['components'][:4]) or '-',
                    n['rect'], n.get('pct', '-'), n['sizeDelta']))
            geom.append('')
        b.env = None

    # ---- 组件库报告 ----
    lines = ['# Rob Run UI 组件库清单', '',
             '来源：10 个含 UI 的 Addressables 包，共 **%d** 个 RectTransform 节点、**%d** 种组件类型。' % (
                 sum(b['nodeCount'] for b in all_bundles.values()), len(comp_count)),
             '',
             '尺寸列 = 该组件所在 RectTransform 解算后的绝对尺寸（参考分辨率像素）：`w50/h50` = 中位数，`w5-w95` = 5%~95% 分位区间（去掉极端值后的真实尺寸带）。',
             '', '| 组件类 | 实例数 | w 中位 | h 中位 | w 常用带 | h 常用带 | 主导锚点 | 典型名称 |',
             '|---|---:|---:|---:|---|---|---|---|']
    for name, cnt in comp_count.most_common():
        ws, hs = comp_w[name], comp_h[name]
        top_anc = comp_anchor[name].most_common(1)
        lines.append('| `%s` | %d | %s | %s | %s–%s | %s–%s | %s | %s |' % (
            name, cnt,
            round(statistics.median(ws), 1) if ws else '-',
            round(statistics.median(hs), 1) if hs else '-',
            round(pct(ws, 0.05), 1) if ws else '-', round(pct(ws, 0.95), 1) if ws else '-',
            round(pct(hs, 0.05), 1) if hs else '-', round(pct(hs, 0.95), 1) if hs else '-',
            top_anc[0][0] if top_anc else '-',
            '；'.join(comp_sites[name][:2]).replace('|', '/')))
    lines += ['', '> `MonoBehaviour#<id>` 表示 MonoScript 不在 monoscripts 全表内（极少数运行时/插件脚本）。', '']

    # ---- 令牌报告 ----
    tok = ['# Rob Run UI 视觉令牌（从真实组件抽样的字号 / 色彩）', '']
    tok.append('## 1. 字号阶（TextMeshProUGUI / 自研 Text 的 m_fontSize 实测）')
    tok.append('')
    tok.append('| 字号 | 实例数 | 占比 | 归属类 |')
    tok.append('|---:|---:|---:|---|')
    fsum = sum(font_sizes.values()) or 1
    for fs, c in sorted(font_sizes.items()):
        owners = '；'.join('%s:%d' % (k, v) for k, v in
                          sorted(((k, d[fs]) for k, d in font_by_class.items() if fs in d),
                                 key=lambda x: -x[1])[:3])
        tok.append('| %s px | %d | %.1f%% | %s |' % (fs, c, 100.0 * c / fsum, owners))
    tok.append('')
    tok.append('## 2. 色彩阶（组件 m_Color 实测，按出现次数）')
    tok.append('')
    tok.append('| 颜色 | 次数 | 占比 | 主要组件 |')
    tok.append('|---|---:|---:|---|')
    csum = sum(colors.values()) or 1
    for hx, c in colors.most_common(40):
        owners = '；'.join('%s:%d' % (k, v) for k, v in
                          sorted(((k, d[hx]) for k, d in color_by_class.items() if hx in d),
                                 key=lambda x: -x[1])[:3])
        tok.append('| `%s` | %d | %.2f%% | %s |' % (hx, c, 100.0 * c / csum, owners))
    tok.append('')
    tok.append('## 3. Canvas / CanvasScaler 实况')
    tok.append('')
    tok.append('| 包 | Canvas | 画布尺寸 | renderMode | 参考分辨率 | uiScaleMode | match |')
    tok.append('|---|---|---|---|---|---|---|')
    for ci in canvas_info:
        sc = ci.get('scaler') or {}
        rr = sc.get('referenceResolution') or {}
        tok.append('| %s | `%s` | %s | %s | %sx%s | %s | %s |' % (
            ci['bundle'], ci['canvas'], ci['canvasSize'], ci['renderMode'],
            rr.get('x', '-') if isinstance(rr, dict) else '-',
            rr.get('y', '-') if isinstance(rr, dict) else '-',
            sc.get('uiScaleMode', '-'), sc.get('matchWidthOrHeight', '-')))
    tok.append('')

    payload = {'generatedAt': time.strftime('%Y-%m-%d %H:%M:%S'), 'source': AA,
               'bundles': all_bundles}
    with open(os.path.join(OUT, 'ui_tree.json'), 'w', encoding='utf-8') as fh:
        json.dump(payload, fh, ensure_ascii=False, separators=(',', ':'))
    with open(os.path.join(OUT, 'ui_data.js'), 'w', encoding='utf-8') as fh:
        fh.write('window.RR_UI = ')
        json.dump(payload, fh, ensure_ascii=False, separators=(',', ':'))
        fh.write(';\n')
    with open(os.path.join(OUT, 'report_components.md'), 'w', encoding='utf-8') as fh:
        fh.write('\n'.join(lines))
    with open(os.path.join(OUT, 'report_geometry.md'), 'w', encoding='utf-8') as fh:
        fh.write('\n'.join(geom))
    with open(os.path.join(OUT, 'report_tokens.md'), 'w', encoding='utf-8') as fh:
        fh.write('\n'.join(tok))

    print('\n组件类型数：%d' % len(comp_count), flush=True)
    print('TOP25: %s' % comp_count.most_common(25), flush=True)
    print('字号种数：%d  TOP12: %s' % (len(font_sizes), font_sizes.most_common(12)), flush=True)
    print('色彩种数：%d  TOP12: %s' % (len(colors), colors.most_common(12)), flush=True)
    print('DONE in %.1fs' % (time.time() - t0), flush=True)


if __name__ == '__main__':
    main()
