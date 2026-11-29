/* ROB RUN · UI 范围浏览器
   数据：window.RR_UI（../out/ui_data.js，由 extract_ui.py 从 10 个 Addressables 包提取）
   坐标系：Unity 约定，rect=[x,y,w,h] 为 Canvas 局部像素，原点=Canvas 根矩形左下，Y 向上。
   屏幕框换算：sx = x - rootX；sy = rootH - (y - rootY) - h  （转成 Web 的左上原点、Y 向下）
*/
'use strict';

const D = window.RR_UI;
if (!D) { document.getElementById('boot').innerHTML =
  '<div class="boot-card"><b style="color:#ff4848">未载入数据</b><span>请确认 ../out/ui_data.js 存在（先运行 ui_audit/extract_ui.py）</span></div>'; }

const BK = Object.keys(D.bundles);
const TREES = [];
const ALL_NODES = [];
let uidSeq = 0;

BK.forEach(k => {
  const b = D.bundles[k];
  (b.trees || []).forEach((t, i) => {
    const rec = { key: k, idx: i, bundle: b, name: t.canvas.rootName,
      canvas: t.canvas, root: t.root, n: countNodes(t.root) };
    TREES.push(rec);
    indexTree(t.root, null, rec);
  });
});

function countNodes(n) { let c = 1; (n.children || []).forEach(x => c += countNodes(x)); return c; }
function indexTree(n, parent, tree) {
  n._tree = tree; n._parent = parent; n._uid = ++uidSeq;
  ALL_NODES.push(n);
  (n.children || []).forEach(c => indexTree(c, n, tree));
}

/* ---------------- 通用 ---------------- */
const $ = s => document.querySelector(s);
const el = (tag, cls, txt) => { const e = document.createElement(tag);
  if (cls) e.className = cls; if (txt != null) e.textContent = txt; return e; };
const nf = n => (Math.round(n * 10) / 10).toLocaleString('en-US');
const esc = s => String(s == null ? '' : s).replace(/[<>&]/g, c => ({ '<': '&lt;', '>': '&gt;', '&': '&amp;' }[c]));
const median = a => { if (!a.length) return 0; const s = [...a].sort((x, y) => x - y);
  return s[Math.floor((s.length - 1) / 2)]; };
const quant = (a, p) => { if (!a.length) return 0; const s = [...a].sort((x, y) => x - y);
  return s[Math.min(s.length - 1, Math.max(0, Math.round((s.length - 1) * p)))]; };

const BTN = /Button|PointerButton|ClickButton|HoldPointer|OnScreenButton|Toggle|Selectable|CompositeButton|ChosenComposite/i;
const TXT = /Text|Label|LocalizeString/i;
const IMG = /Image|Sprite|Icon|Graphic/i;
const DLG = /Dialog|Popup|Tooltip|Screen$/;

function kindOf(n) {
  const c = (n.components || []).join(' ');
  if (DLG.test(n.name)) return 'dlg';
  if (BTN.test(c)) return 'btn';
  if (TXT.test(c)) return 'txt';
  if (IMG.test(c)) return 'img';
  if (/Layout|CanvasGroup|Mask|Fitter|State/.test(c)) return 'panel';
  return 'misc';
}

/* ---------------- 状态 ---------------- */
const S = { mode: 'range', tree: null, sel: null, depth: 3,
  grid: false, labels: false, safe: false, scale: 0.5, tx: 0, ty: 0, heatBundle: 'space-battle_assets_all' };

const cv = $('#cv'), stage = $('#stage');
const pane = $('#pane'), detail = $('#detail');
const viewEl = document.querySelector('.col-view');

/* ---------------- 顶栏统计 ---------------- */
(function stat() {
  const comps = new Set();
  ALL_NODES.forEach(n => (n.components || []).forEach(c => comps.add(c)));
  $('#stats').innerHTML =
    '<span>节点 <b>' + ALL_NODES.length.toLocaleString() + '</b></span>' +
    '<span>UI 根 <b>' + TREES.length + '</b></span>' +
    '<span>组件类 <b>' + comps.size + '</b></span>' +
    '<span>包 <b>' + BK.length + '</b></span>';
  $('#footL').textContent = '数据生成 ' + D.generatedAt + ' · ' + ALL_NODES.length.toLocaleString() + ' 个 RectTransform';
})();

/* ---------------- 左列 ---------------- */
let filter = '';
function renderList() {
  const list = $('#list');
  list.innerHTML = '';
  const q = filter.trim().toLowerCase();
  BK.forEach(k => {
    const b = D.bundles[k];
    const hit = (b.trees || []).map((t, i) => ({ t, i })).filter(({ t }) => {
      if (!q) return true;
      const nm = t.canvas.rootName.toLowerCase();
      if (nm.indexOf(q) >= 0) return true;
      return false;
    });
    if (!hit.length) return;
    const h = el('div', 'grp-h', k.replace(/_assets.*/, '') + ' · ' + hit.length + ' 根');
    list.appendChild(h);
    hit.forEach(({ t, i }) => {
      const rec = TREES.find(x => x.key === k && x.idx === i);
      const it = el('div', 'item');
      if (S.tree === rec) it.classList.add('sel');
      it.innerHTML = '<div class="nm">' + esc(t.canvas.rootName) + '</div>' +
        '<div class="meta">' + rec.n + '</div>';
      it.onclick = () => selectTree(rec);
      list.appendChild(it);
    });
  });
  if (!list.children.length) list.appendChild(el('div', 'empty', '无匹配根节点'));
}

$('#search').addEventListener('input', e => { filter = e.target.value; renderList(); });

/* ---------------- 尺度 ---------------- */
function fit() {
  const w = stage.clientWidth - 40, h = stage.clientHeight - 40;
  S.scale = Math.min(w / 1920, h / 1080);
  S.tx = 0; S.ty = 0; applyTf();
}
function applyTf() {
  cv.style.transform = 'translate(' + S.tx + 'px,' + S.ty + 'px) scale(' + S.scale + ')';
}
stage.addEventListener('wheel', e => {
  if (S.mode !== 'range' && S.mode !== 'heat') return;
  e.preventDefault();
  const k = e.deltaY < 0 ? 1.12 : 1 / 1.12;
  S.scale = Math.max(0.06, Math.min(4, S.scale * k));
  applyTf();
}, { passive: false });

let drag = null;
stage.addEventListener('mousedown', e => { if (e.button !== 0) return;
  drag = { x: e.clientX, y: e.clientY, tx: S.tx, ty: S.ty }; });
window.addEventListener('mousemove', e => { if (!drag) return;
  S.tx = drag.tx + (e.clientX - drag.x); S.ty = drag.ty + (e.clientY - drag.y); applyTf(); });
window.addEventListener('mouseup', () => { drag = null; });
window.addEventListener('resize', () => { if (S.mode === 'range') fit(); renderMode(); });

/* ---------------- 选中树 ---------------- */
function selectTree(rec) {
  S.tree = rec; S.sel = null;
  if (S.mode !== 'range') { S.mode = 'range'; syncModeBtns(); }
  viewEl.classList.remove('pane-on');
  renderList(); renderRange(); renderDetail();
}

/* ---------------- range 模式 ---------------- */
function rootRectOf(tree) {
  const r = tree.root.rect || [0, 0, 1920, 1080];
  return { x: r[0], y: r[1], w: r[2] || 1920, h: r[3] || 1080 };
}
function toScreen(rr, rect) {
  return { x: rect[0] - rr.x, y: rr.h - (rect[1] - rr.y) - rect[3], w: rect[2], h: rect[3] };
}
let boxCount = 0;
function renderRange() {
  cv.innerHTML = '';
  cv.className = 'cv' + (S.grid ? ' grid' : '') + (S.safe ? ' safe' : '');
  if (!S.tree) {
    $('#hudTitle').textContent = '未选择';
    $('#hudSub').textContent = '← 左侧选择任意 UI 根节点';
    $('#hudDims').textContent = '—';
    return;
  }
  const t = S.tree, rr = rootRectOf(t);
  $('#hudTitle').textContent = t.name;
  $('#hudSub').textContent = t.key + ' · ' + t.n + ' 节点 · 画布 ' + rr.w + '×' + rr.h;
  $('#hudDims').textContent = '画布 ' + Math.round(rr.w) + '×' + Math.round(rr.h) +
    ' · 缩放 ' + (S.scale * 100).toFixed(0) + '%';
  boxCount = 0;
  drawNode(t.root, rr, 0);
  $('#footR').textContent = '已绘制 ' + boxCount + ' 个组件框（深度 ≤ ' + S.depth + '）';
}
function drawNode(n, rr, depth) {
  if (depth > S.depth || boxCount > 4000) return;
  const s = toScreen(rr, n.rect);
  if (s.w > 0 && s.h > 0) {
    const k = kindOf(n);
    const box = el('div', 'box k-' + k + (S.labels ? '' : ' lbl-hidden'));
    box.style.cssText = 'left:' + s.x + 'px;top:' + s.y + 'px;width:' + s.w + 'px;height:' + s.h + 'px;';
    box.dataset.uid = n._uid;
    if (S.labels && s.w > 34 && s.h > 13) {
      const lb = el('div', 'lb', n.name.slice(0, 26));
      box.appendChild(lb);
    }
    box.addEventListener('mouseenter', () => { hoverNode(n, box); });
    box.addEventListener('mouseleave', () => { box.classList.remove('hit'); });
    box.addEventListener('click', () => { selectNode(n); });
    box.style.pointerEvents = 'auto';
    cv.appendChild(box);
    boxCount++;
  }
  (n.children || []).forEach(c => drawNode(c, rr, depth + 1));
}
function hoverNode(n, box) {
  box.classList.add('hit');
  const rr = rootRectOf(S.tree), s = toScreen(rr, n.rect);
  const pw = (s.w / rr.w * 100), ph = (s.h / rr.h * 100);
  $('#hudDims').textContent = n.name + ' · ' + nf(s.w) + '×' + nf(s.h) + ' px · ' +
    pw.toFixed(2) + '%×' + ph.toFixed(2) + '% · @(' + nf(s.x) + ',' + nf(s.y) + ')';
}
function selectNode(n) {
  S.sel = n;
  cv.querySelectorAll('.box.sel').forEach(b => b.classList.remove('sel'));
  const b = cv.querySelector('.box[data-uid="' + n._uid + '"]');
  if (b) b.classList.add('sel');
  renderDetail();
}

/* ---------------- 详情 ---------------- */
function renderDetail() {
  if (S.sel) return renderNodeDetail(S.sel);
  if (S.mode === 'heat') return renderHeatDetail();
  if (S.mode === 'comps') return renderCompsDetail();
  if (!S.tree) { detail.innerHTML = '<div class="empty">左侧选择一个 UI 根节点</div>'; return; }
  const t = S.tree, rr = rootRectOf(t);
  const paths = [];
  (t.root.children || []).slice(0, 30).forEach(c => paths.push(c));
  let h = '<div class="d-head"><div class="d-cn">' + esc(t.name) + '</div>' +
    '<div class="d-en">' + esc(t.key) + '</div></div>';
  h += '<div class="dims">' +
    dim(rr.w, '画布 W') + dim(rr.h, '画布 H') + dim(t.n, '节点数') + '</div>';
  h += '<h4>根信息</h4><table class="kv">' +
    kv('Canvas', t.canvas.isCanvas ? (t.canvas.canvasName || '—') : '非 Canvas（prefab 根）') +
    kv('renderMode', t.canvas.renderMode == null ? '—' : t.canvas.renderMode) +
    kv('sortingOrder', t.canvas.sortingOrder == null ? '—' : t.canvas.sortingOrder) +
    (t.canvas.scaler ? kv('缩放模式', JSON.stringify(t.canvas.scaler)) : '') +
    '</table>';
  h += '<h4>直接子级（前 30）</h4><table class="kv">';
  paths.forEach(c => {
    const p = (c.pct || []);
    h += '<tr><td>' + esc(c.name) + '</td><td>' + nf(c.rect[2]) + '×' + nf(c.rect[3]) +
      (p.length ? ' · ' + p[2].toFixed(1) + '%×' + p[3].toFixed(1) + '%' : '') + '</td></tr>';
  });
  h += '</table>';
  h += '<div class="note">点击画布上的任意框，可查看该组件所在的屏幕范围、锚点与全部挂载组件。</div>';
  detail.innerHTML = h;
}
function dim(v, s) { return '<div><b>' + nf(v) + '</b><span>' + s + '</span></div>'; }
function kv(k, v) { return '<tr><td>' + k + '</td><td>' + esc(v) + '</td></tr>'; }

function renderNodeDetail(n) {
  const rr = rootRectOf(n._tree || S.tree), s = toScreen(rr, n.rect);
  const chain = [];
  let p = n._parent; while (p) { chain.unshift(p.name); p = p._parent; }
  const cls = (n.components || []).map(c => {
    const k = kindOf({ name: n.name, components: [c] });
    return '<span class="pill ' + (k === 'misc' || k === 'panel' ? '' : k) + '">' + esc(c) + '</span>';
  }).join('');
  let h = '<div class="d-head"><div class="d-cn">' + esc(n.name) + '</div>' +
    '<div class="d-id">pathID ' + n.id + ' · depth ' + n.depth + '</div></div>';
  h += '<div class="dims">' + dim(s.w, 'W px') + dim(s.h, 'H px') +
    dim(s.w / rr.w * 100, 'W %') + dim(s.h / rr.h * 100, 'H %') + '</div>';
  h += '<h4>屏幕范围</h4><table class="kv">' +
    kv('左上角 X', nf(s.x) + ' px') +
    kv('左上角 Y', nf(s.y) + ' px') +
    kv('屏幕百分比', (s.x / rr.w * 100).toFixed(2) + '% , ' + (s.y / rr.h * 100).toFixed(2) + '%') +
    kv('右 / 下边界', nf(s.x + s.w) + ' / ' + nf(s.y + s.h)) +
    '</table>';
  h += '<h4>锚点与布局</h4><table class="kv">' +
    kv('anchorMin', '[' + n.anchorMin + ']') + kv('anchorMax', '[' + n.anchorMax + ']') +
    kv('pivot', '[' + n.pivot + ']') + kv('sizeDelta', '[' + n.sizeDelta + ']') +
    kv('canvas rect', '[' + n.rect.join(', ') + ']') + '</table>';
  h += '<h4>组件（' + (n.components || []).length + '）</h4><div>' + (cls || '—') + '</div>';
  const st = n.style || {};
  const rows = Object.keys(st).map(k => {
    const v = st[k];
    let txt = [];
    if (v.fontSize) txt.push('fontSize ' + v.fontSize);
    if (v.color) txt.push('color #' + v.color.slice(0, 3).map(x =>
      ('0' + Math.round(x * 255).toString(16)).slice(-2)).join(''));
    if (v.text) txt.push('“' + v.text + '”');
    return txt.length ? kv(k, txt.join(' · ')) : '';
  }).join('');
  if (rows) h += '<h4>文本 / 颜色实测</h4><table class="kv">' + rows + '</table>';
  h += '<h4>层级路径</h4><div class="chain">' + esc(chain.join(' / ') || '（根）') + ' / ' + esc(n.name) + '</div>';
  h += '<h4>子节点</h4><table class="kv">' + (n.children || []).slice(0, 20).map(c =>
    '<tr><td>' + esc(c.name) + '</td><td>' + nf(c.rect[2]) + '×' + nf(c.rect[3]) + '</td></tr>').join('') + '</table>';
  detail.innerHTML = h;
}

/* ---------------- 组件库聚合 ---------------- */
let COMP = null;
function buildComp() {
  if (COMP) return COMP;
  COMP = {};
  ALL_NODES.forEach(n => {
    const w = n.rect[2], h = n.rect[3];
    (n.components || []).forEach(c => {
      let o = COMP[c] || (COMP[c] = { n: 0, w: [], h: [], anc: {}, sample: [], style: null });
      o.n++;
      if (o.w.length < 6000) { o.w.push(w); o.h.push(h); }
      const a = '[' + n.anchorMin + ']→[' + n.anchorMax + ']';
      o.anc[a] = (o.anc[a] || 0) + 1;
      if (o.sample.length < 6) o.sample.push(n.name);
      if (!o.style && n.style) { const k = Object.keys(n.style)[0]; if (k === c) o.style = n.style[k]; }
    });
  });
  return COMP;
}
function renderComps() {
  const C = buildComp();
  const rows = Object.entries(C).sort((a, b) => b[1].n - a[1].n);
  const max = rows[0][1].n;
  let h = '<h2>组件库清单</h2><p>' + ALL_NODES.length.toLocaleString() +
    ' 个 RectTransform 节点上的 <b>' + rows.length + '</b> 种组件类（按实例数排序）。' +
    '尺寸为中位数与 5%–95% 分位带，单位=参考分辨率像素。</p>';
  h += '<h3>TOP ' + Math.min(120, rows.length) + '</h3><table><thead><tr>' +
    '<th>组件类</th><th class="num">实例</th><th class="num">占比</th><th></th>' +
    '<th class="num">W50</th><th class="num">H50</th><th class="num">W 带</th><th class="num">H 带</th>' +
    '<th>主导锚点</th><th>典型名称</th></tr></thead><tbody>';
  rows.slice(0, 120).forEach(([k, o]) => {
    const anc = Object.entries(o.anc).sort((a, b) => b[1] - a[1])[0];
    h += '<tr><td><code>' + esc(k) + '</code></td>' +
      '<td class="num">' + o.n.toLocaleString() + '</td>' +
      '<td class="num">' + (o.n / max * 100).toFixed(1) + '%</td>' +
      '<td><div class="bar"><i style="width:' + (o.n / max * 100).toFixed(1) + '%"></i></div></td>' +
      '<td class="num">' + nf(median(o.w)) + '</td><td class="num">' + nf(median(o.h)) + '</td>' +
      '<td class="num">' + nf(quant(o.w, .05)) + '–' + nf(quant(o.w, .95)) + '</td>' +
      '<td class="num">' + nf(quant(o.h, .05)) + '–' + nf(quant(o.h, .95)) + '</td>' +
      '<td>' + esc(anc ? anc[0] : '—') + '</td>' +
      '<td>' + esc(o.sample.slice(0, 3).join('；')) + '</td></tr>';
  });
  h += '</tbody></table>';
  pane.innerHTML = h;
}
function renderCompsDetail() {
  const C = buildComp();
  const rows = Object.entries(C).sort((a, b) => b[1].n - a[1].n);
  let h = '<div class="d-head"><div class="d-cn">组件库速览</div>' +
    '<div class="d-en">' + rows.length + ' 类</div></div>';
  h += '<h4>按语义分组（实例数）</h4><table class="kv">';
  const g = {};
  rows.forEach(([k, o]) => {
    const kk = BTN.test(k) ? '按钮' : TXT.test(k) ? '文本' : IMG.test(k) ? '图形/图标'
      : /Layout|Fitter|Mask|Grid|Wrap/i.test(k) ? '布局' : /State|Tween|Animation|Animator/i.test(k) ? '状态/动效'
      : /View$/i.test(k) ? '视图（自研）' : '其它';
    g[kk] = (g[kk] || 0) + o.n;
  });
  Object.entries(g).sort((a, b) => b[1] - a[1]).forEach(([k, v]) => {
    h += '<tr><td>' + k + '</td><td>' + v.toLocaleString() + '</td></tr>';
  });
  h += '</table>';
  h += '<h4>按钮族（关键尺寸）</h4><table class="kv">';
  rows.filter(([k]) => BTN.test(k)).slice(0, 12).forEach(([k, o]) => {
    h += '<tr><td><code>' + esc(k) + '</code></td><td>' +
      nf(median(o.w)) + '×' + nf(median(o.h)) + ' px</td></tr>';
  });
  h += '</table>';
  panorama(h);
}
function panorama(h) {
  detail.innerHTML = h;
}

/* ---------------- 令牌 ---------------- */
function renderTokens() {
  const fonts = {}, colors = {}, colorOwner = {};
  ALL_NODES.forEach(n => {
    const st = n.style || {};
    Object.values(st).forEach(v => {
      if (v.fontSize && v.fontSize >= 4 && v.fontSize <= 200) fonts[v.fontSize] = (fonts[v.fontSize] || 0) + 1;
      if (v.color && v.color[3] > 0.02) {
        const hx = '#' + v.color.slice(0, 3).map(x =>
          ('0' + Math.round(x * 255).toString(16)).slice(-2)).join('');
        colors[hx] = (colors[hx] || 0) + 1;
        colorOwner[hx] = colorOwner[hx] || n.name;
      }
    });
  });
  const fsum = Object.values(fonts).reduce((a, b) => a + b, 0) || 1;
  const csum = Object.values(colors).reduce((a, b) => a + b, 0) || 1;
  let h = '<h2>视觉令牌（游戏实测）</h2>' +
    '<p>全部取自组件序列化字段：<code>TextMeshProUGUI.m_fontSize</code> 与 <code>m_Color</code>。' +
    '这是原作真实的字号阶与色板，替换视觉时**必须先对齐这两个阶**，否则批量换皮会出现整体失衡。</p>';

  h += '<h3>字号阶 · ' + Object.keys(fonts).length + ' 档</h3><div class="scale-row">';
  Object.entries(fonts).sort((a, b) => a[0] - b[0]).forEach(([f, c]) => {
    if (c < 20) return;
    h += '<div><span style="font-size:' + Math.min(20, Math.max(9, f / 3)) + 'px">Aa</span><br>' +
      f + 'px<br><span style="color:#6b6866">' + c + '</span></div>';
  });
  h += '</div><table><thead><tr><th class="num">字号</th><th class="num">实例</th><th class="num">占比</th><th></th></tr></thead><tbody>';
  Object.entries(fonts).sort((a, b) => b[1] - a[1]).slice(0, 22).forEach(([f, c]) => {
    h += '<tr><td class="num">' + f + ' px</td><td class="num">' + c + '</td>' +
      '<td class="num">' + (c / fsum * 100).toFixed(1) + '%</td>' +
      '<td><div class="bar"><i style="width:' + (c / fsum * 100 * 2.5).toFixed(1) + '%"></i></div></td></tr>';
  });
  h += '</tbody></table>';

  h += '<h3>色彩阶 · ' + Object.keys(colors).length + ' 色</h3><table><thead><tr><th>颜色</th>' +
    '<th class="num">实例</th><th class="num">占比</th><th>典型位置</th><th></th></tr></thead><tbody>';
  Object.entries(colors).sort((a, b) => b[1] - a[1]).slice(0, 30).forEach(([k, c]) => {
    h += '<tr><td><span class="swatch" style="background:' + k + '"></span><code>' + k + '</code></td>' +
      '<td class="num">' + c + '</td><td class="num">' + (c / csum * 100).toFixed(2) + '%</td>' +
      '<td>' + esc(colorOwner[k] || '') + '</td>' +
      '<td><div class="bar"><i style="width:' + (c / csum * 100 * 2.5).toFixed(1) + '%;background:' + k + '"></i></div></td></tr>';
  });
  h += '</tbody></table>';
  h += '<h3>Canvas / CanvasScaler 实况</h3><table><thead><tr><th>包</th><th>Canvas</th>' +
    '<th>画布尺寸</th><th class="num">renderMode</th><th class="num">sortingOrder</th></tr></thead><tbody>';
  BK.forEach(k => {
    (D.bundles[k].canvases || []).forEach(c => {
      h += '<tr><td>' + esc(k.replace(/_assets.*/, '')) + '</td><td><code>' + esc(c.name) + '</code></td>' +
        '<td>—</td><td class="num">' + c.renderMode + '</td><td class="num">' + c.sortingOrder + '</td></tr>';
    });
  });
  h += '</tbody></table>';
  pane.innerHTML = h;
}

/* ---------------- 占用热图 ---------------- */
const CELL = 40, GW = 1920 / CELL, GH = 1080 / CELL;
function renderHeat() {
  cv.innerHTML = '';
  cv.className = 'cv' + (S.safe ? ' safe' : '');
  const bundle = S.key0 || S.heatBundle;
  const trees = TREES.filter(t => t.key === bundle);
  const grid = new Float64Array(GW * GH);
  let used = 0;
  trees.forEach(t => {
    const rr = rootRectOf(t);
    (function walk(n, d) {
      if (d > 0) {
        const s = toScreen(rr, n.rect);
        if (s.w >= 4 && s.h >= 4 && !(s.w >= 1919 && s.h >= 1079)) {
          used++;
          const x0 = Math.max(0, Math.floor(s.x / CELL)), x1 = Math.min(GW - 1, Math.floor((s.x + s.w - 1) / CELL));
          const y0 = Math.max(0, Math.floor(s.y / CELL)), y1 = Math.min(GH - 1, Math.floor((s.y + s.h - 1) / CELL));
          for (let y = y0; y <= y1; y++) for (let x = x0; x <= x1; x++) grid[y * GW + x] += 1;
        }
      }
      (n.children || []).forEach(c => walk(c, d + 1));
    })(t.root, 0);
  });
  let maxv = 1;
  for (let i = 0; i < grid.length; i++) if (grid[i] > maxv) maxv = grid[i];
  for (let y = 0; y < GH; y++) {
    for (let x = 0; x < GW; x++) {
      const v = grid[y * GW + x];
      if (!v) continue;
      const a = Math.min(0.85, 0.06 + (v / maxv) * 0.8);
      const c = el('div', 'heat-cell');
      c.style.cssText = 'left:' + (x * CELL) + 'px;top:' + (y * CELL) + 'px;width:' + CELL +
        'px;height:' + CELL + 'px;background:rgba(197,251,49,' + a.toFixed(3) + ');';
      cv.appendChild(c);
    }
  }
  $('#hudTitle').textContent = '屏幕占用热图';
  $('#hudSub').textContent = bundle + ' · ' + trees.length + ' 个 UI 根 · ' + used + ' 个非全屏元素';
  $('#hudDims').textContent = '单元格 ' + CELL + 'px · 峰值 ' + maxv + ' 层重叠';
  $('#footR').textContent = '把同包全部 UI 根的组件矩形叠加到 1920×1080 上，颜色越亮=该区域被越多 UI 元素覆盖';
  S._grid = grid; S._maxv = maxv;
}
function renderHeatDetail() {
  const grid = S._grid, maxv = S._maxv || 1;
  if (!grid) { detail.innerHTML = '<div class="empty">无热图数据</div>'; return; }
  const rows = [];
  for (let y = 0; y < GH; y++) {
    let s = 0; for (let x = 0; x < GW; x++) s += grid[y * GW + x];
    rows.push({ y, s: s / GW });
  }
  const top = [...rows].sort((a, b) => b.s - a.s).slice(0, 6);
  const bottom = [...rows].sort((a, b) => a.s - b.s).slice(0, 6);
  let h = '<div class="d-head"><div class="d-cn">屏幕分区结论</div>' +
    '<div class="d-en">Y 轴自顶向下（Web 约定）</div></div>';
  h += '<h4>最拥挤的横带</h4><table class="kv">';
  top.forEach(r => h += '<tr><td>Y ' + (r.y * CELL) + '–' + ((r.y + 1) * CELL) + ' px</td><td>' +
    r.s.toFixed(1) + ' 层/格</td></tr>');
  h += '</table><h4>最空的横带（安全创作区）</h4><table class="kv">';
  bottom.forEach(r => h += '<tr><td>Y ' + (r.y * CELL) + '–' + ((r.y + 1) * CELL) + ' px</td><td>' +
    r.s.toFixed(1) + ' 层/格</td></tr>');
  h += '</table>';
  h += '<div class="note">顶部（Y 0–200px）与底部（Y 880–1080px）是持续的 HUD 密集带；' +
    '中部留白是玩法视口。做风格化替换时，中部大图/特效不要压到这两条带。</div>';
  detail.innerHTML = h;
}

/* ---------------- 规范（静态 + 实测数字） ---------------- */
function renderSpec() {
  const C = buildComp();
  const btn = ['PointerButtonView', 'ClickButtonView', 'CompositeButtonView',
    'HoldPointerButtonView', 'ButtonView', 'OnScreenButton', 'ToggleStateView', 'Button']
    .filter(k => C[k]).map(k => '<tr><td><code>' + k + '</code></td><td class="num">' +
      nf(median(C[k].w)) + '</td><td class="num">' + nf(median(C[k].h)) + '</td><td class="num">' +
      nf(quant(C[k].h, .05)) + '–' + nf(quant(C[k].h, .95)) + '</td></tr>').join('');
  const ico = ['ImageExtend', 'Image', 'NewContentIndicatorView', 'LoadingView', 'RotateTweenAnimation',
    'SlicedFilledImage', 'InventoryIconView'].filter(k => C[k]).map(k => '<tr><td><code>' + k +
    '</code></td><td class="num">' + nf(median(C[k].w)) + '</td><td class="num">' + nf(median(C[k].h)) +
    '</td></tr>').join('');
  let h = '<h2>尺寸 / 屏幕显示规范（由实测数据生成）</h2>';
  h += '<h3>1. 屏幕基准</h3><table><tbody>' +
    '<tr><td><b>参考分辨率</b></td><td><code>1920 × 1080</code>（全量 Canvas 根矩形实测一致）</td></tr>' +
    '<tr><td><b>设计坐标系</b></td><td>原点 = Canvas 左下，Y 向上；本文所有像素值均为该坐标系</td></tr>' +
    '<tr><td><b>缩放策略</b></td><td>按宽度匹配（match = 1）：1080p 时为 1:1，1440p ≈ 1.333×，4K = 2×</td></tr>' +
    '<tr><td><b>安全边距</b></td><td>内容内缩 <code>16px</code>（大量 m_Padding 的 L/R 实测值）</td></tr>' +
    '</tbody></table>';
  h += '<h3>2. 间距阶（m_Spacing / m_Padding 实测众数）</h3>' +
    '<p>实测出现：<code>0 · 2 · 4 · 6 · 8 · 10 · 12 · 14 · 16 · 20 · 24 · 32</code>。' +
    '主线是 <b>4 的倍数</b>，最常用 4 / 6 / 8 / 10 / 12；块间距 16 / 20；容器内边距 <b>16 左右</b>，上下 <b>4</b>。</p>' +
    '<div class="scale-row"><div>4<br><span style="color:#6b6866">紧凑</span></div><div>6<br><span style="color:#6b6866">图标-文字</span></div>' +
    '<div>8<br><span style="color:#6b6866">同组</span></div><div>10<br><span style="color:#6b6866">列表项</span></div>' +
    '<div>12<br><span style="color:#6b6866">按钮内</span></div><div>16<br><span style="color:#6b6866">容器边距</span></div>' +
    '<div>20<br><span style="color:#6b6866">块间距</span></div><div>32<br><span style="color:#6b6866">分区间</span></div></div>';
  h += '<h3>3. 按钮高度带（实测中位数）</h3><table><thead><tr><th>组件</th>' +
    '<th class="num">W 中位</th><th class="num">H 中位</th><th class="num">H 5–95%</th></tr></thead><tbody>' +
    btn + '</tbody></table>' +
    '<p><b>结论：主按钮高 50px，紧凑行高 42px，长按按钮 42px，触屏大按钮 46.5px。</b>宽度不走固定值（大量为 0，由 LayoutGroup 撑开）。</p>';
  h += '<h3>4. 图标尺寸阶</h3><table><thead><tr><th>组件</th><th class="num">W 中位</th>' +
    '<th class="num">H 中位</th></tr></thead><tbody>' + ico + '</tbody></table>' +
    '<p><b>图标阶：24 / 26 / 28 / 32 / 33 / 40 / 54 / 90。</b>其中 <code>TargetHint</code>（交互提示）实测 <b>33×33</b>，' +
    '音源标记背景 32×32，新内容角标 40×40，物品格图标 90 档。</p>';
  h += '<h3>5. 屏幕分区（HUD）</h3><table><tbody>' +
    '<tr><td>顶部通知带</td><td>Y 866–930（全宽 1920×64 条）</td></tr>' +
    '<tr><td>地点名横幅</td><td>X 560–1360，Y 146–226（800×80）</td></tr>' +
    '<tr><td>屏幕中心长按环</td><td>中心 960,540 · 100×100（进度环 70×70）</td></tr>' +
    '<tr><td>底部进度条（负重/读条）</td><td>Y 7–13，全宽 1920×6</td></tr>' +
    '<tr><td>受伤暗角</td><td>全屏 1920×1080（Image，非交互）</td></tr>' +
    '<tr><td>模态对话框</td><td>全屏遮罩 + <code>UIBlurReceiver</code> 600×804 主体</td></tr>' +
    '</tbody></table>';
  h += '<h3>6. 层级与排序</h3><p>UI 用多 Canvas 叠加（战斗包 11 个、全局包 10 个），' +
    '以 <code>sortingOrder</code> 决定前后；世界空间标记（<code>TimerMarker3DView</code>）renderMode=2。' +
    '替换时的插入顺序：背景 → 主面板 → 内容 → 弹窗遮罩 → 提示 → 世界标记。</p>';
  pane.innerHTML = h;
}

/* ---------------- 模式切换 ---------------- */
function syncModeBtns() {
  document.querySelectorAll('#modes button').forEach(b =>
    b.classList.toggle('on', b.dataset.m === S.mode));
}
document.querySelectorAll('#modes button').forEach(b => {
  b.onclick = () => { S.mode = b.dataset.m; S.sel = null; syncModeBtns(); renderMode(); };
});
function renderMode() {
  const paneMode = (S.mode === 'comps' || S.mode === 'tokens' || S.mode === 'spec');
  viewEl.classList.toggle('pane-on', paneMode);
  if (S.mode === 'range') { renderRange(); renderDetail(); }
  else if (S.mode === 'heat') { renderHeat(); renderDetail(); }
  else if (S.mode === 'comps') { renderComps(); renderCompsDetail(); }
  else if (S.mode === 'tokens') { renderTokens(); detail.innerHTML = '<div class="empty">令牌视图</div>'; }
  else if (S.mode === 'spec') { renderSpec(); detail.innerHTML = '<div class="empty">规范视图</div>'; }
}

/* ---------------- 控件 ---------------- */
$('#btnDepth').onclick = e => {
  S.depth = S.depth >= 6 ? 1 : S.depth + 1;
  e.target.textContent = '深度 ' + S.depth;
  if (S.mode === 'range') renderRange();
};
$('#btnGrid').onclick = e => { S.grid = !S.grid; e.target.classList.toggle('on', S.grid);
  cv.classList.toggle('grid', S.grid); };
$('#btnLabels').onclick = e => { S.labels = !S.labels; e.target.classList.toggle('on', S.labels);
  if (S.mode === 'range') renderRange(); };
$('#btnSafe').onclick = e => { S.safe = !S.safe; e.target.classList.toggle('on', S.safe);
  cv.classList.toggle('safe', S.safe); };
$('#btnFit').onclick = () => fit();

/* ---------------- 启动 ---------------- */
(function boot() {
  const prefer = TREES.find(t => t.name === 'KeyboardMouseBattleUi') ||
    TREES.find(t => t.name === 'KeyboardMouseTopBattleUI') ||
    TREES.find(t => t.key === 'space-battle_assets_all') || TREES[0];
  renderList();
  if (prefer) selectTree(prefer);
  fit();
  $('#legend').innerHTML =
    '<span><i style="border-color:#c5fb31"></i>按钮</span>' +
    '<span><i style="border-color:#fe1e7c"></i>文本</span>' +
    '<span><i style="border-color:#00a6ec"></i>图形/图标</span>' +
    '<span><i style="border-color:#ffcb3e"></i>布局/容器</span>' +
    '<span><i style="border-color:#ff4848"></i>弹窗</span>';
  $('#boot').classList.add('hide');
})();
