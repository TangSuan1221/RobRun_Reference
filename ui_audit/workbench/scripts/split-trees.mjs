#!/usr/bin/env node
/* ui_data.js / ui_tree.json → public/data/**
   - index.json   408 根清单 {id,bundle,name,nodeCount,cls,canvasSize,rootRect,variant}
   - trees/<id>.json  单根一份，按需加载
   - stats.json   组件类聚合（照抄 preview/app.js buildComp 逻辑）+ 字号阶 + 色阶
   pathID（64 位）在 JSON.parse 前先改写成字符串，保证精度不丢。
   用法：node scripts/split-trees.mjs [--if-missing]   （--if-missing：产物比源数据新就跳过） */
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { aggregate, countNodes, classOf, BTN_RE } from './lib/aggregate.mjs';

const here = path.dirname(fileURLToPath(import.meta.url));
const WB = path.resolve(here, '..');
const OUT = path.resolve(WB, '..', 'out');
const DST = path.join(WB, 'public', 'data');

const srcJson = path.join(OUT, 'ui_tree.json');
const srcJs = path.join(OUT, 'ui_data.js');
const src = fs.existsSync(srcJson) ? srcJson : srcJs;
if (!fs.existsSync(src)) {
  console.error('✗ 找不到数据源：' + srcJson + ' / ' + srcJs);
  process.exit(1);
}

const idxFile = path.join(DST, 'index.json');
if (process.argv.includes('--if-missing') && fs.existsSync(idxFile) &&
    fs.statSync(idxFile).mtimeMs >= fs.statSync(src).mtimeMs &&
    fs.existsSync(path.join(DST, 'stats.json'))) {
  console.log('· public/data 已是最新，跳过拆分');
  process.exit(0);
}

const t0 = Date.now();
let text = fs.readFileSync(src, 'utf8');
if (src.endsWith('.js')) text = text.slice(text.indexOf('{'), text.lastIndexOf('}') + 1);
// 64 位整数 → 字符串（id / go / canvas 三个字段）
text = text.replace(/"(id|go|canvas)":(-?\d{15,})/g, '"$1":"$2"');
const D = JSON.parse(text);
const tParse = Date.now() - t0;

fs.rmSync(path.join(DST, 'trees'), { recursive: true, force: true });
fs.mkdirSync(path.join(DST, 'trees'), { recursive: true });

const metas = [];
const trees = [];
const bundles = [];
let id = 0;
for (const [key, b] of Object.entries(D.bundles)) {
  bundles.push({ key, file: b.file, sizeMB: b.sizeMB, nodeCount: b.nodeCount, canvases: b.canvases || [], typeCounts: b.typeCounts || {}, trees: (b.trees || []).length });
  for (const t of b.trees || []) {
    const n = countNodes(t.root);
    const cls = classOf(n);
    const buttons = new Set();
    const buttonsHidden = new Set();
    (function w(x, act) {
      act = act && x.active !== false;
      if ((x.components || []).some((c) => BTN_RE.test(c)) || /^(Bt|bt|Btn)[A-Z_]|^Button[A-Z_]|Button$/.test(x.name)) (act ? buttons : buttonsHidden).add(x.name);
      (x.children || []).forEach((c) => w(c, act));
    })(t.root, true);
    for (const b of buttons) buttonsHidden.delete(b);
    const m = {
      id, bundle: key, name: t.canvas.rootName, nodeCount: n, cls,
      canvasSize: t.canvas.canvasSize, rootRect: t.root.rect,
      isCanvas: !!t.canvas.isCanvas, renderMode: t.canvas.renderMode ?? null,
      sortingOrder: t.canvas.sortingOrder ?? null, canvasName: t.canvas.canvasName ?? null,
      variant: null, buttons: [...buttons], buttonsHidden: [...buttonsHidden],
    };
    metas.push(m);
    trees.push({ treeId: id, cls, root: t.root });
    fs.writeFileSync(path.join(DST, 'trees', id + '.json'), JSON.stringify(t));
    id++;
  }
}

// 规则 5：KeyboardMouse* / Keyboard* / KeybordMouse* ↔ Touch* 互为同页面变体
const stem = (nm) => {
  const m = /^(KeyboardMouse|KeybordMouse|Keyboard|Touch)(.+)$/.exec(nm);
  return m ? { dev: m[1] === 'Touch' ? 'T' : 'K', rest: m[2] } : null;
};
const byKey = new Map();
for (const m of metas) {
  const s = stem(m.name);
  if (!s) continue;
  const k = m.bundle + '|' + s.dev + '|' + s.rest;
  if (!byKey.has(k)) byKey.set(k, m);
}
for (const m of metas) {
  const s = stem(m.name);
  if (!s) continue;
  const other = byKey.get(m.bundle + '|' + (s.dev === 'K' ? 'T' : 'K') + '|' + s.rest) ||
    metas.find((x) => { const y = stem(x.name); return y && y.dev !== s.dev && y.rest === s.rest; });
  if (other) m.variant = other.id;
}

const agg = aggregate(trees);
const fonts = Object.entries(agg.fonts).map(([s, n]) => [Number(s), n]).sort((a, b) => a[0] - b[0]);
const colors = Object.entries(agg.colors).map(([hex, o]) => ({ hex, n: o.n, owner: o.owner })).sort((a, b) => b.n - a.n);
const cnt = { P: 0, D: 0, C: 0 };
metas.forEach((m) => cnt[m.cls]++);

const index = {
  generatedAt: D.generatedAt, source: D.source, splitAt: new Date().toISOString(),
  totals: { nodes: agg.nodes, trees: metas.length, comps: agg.comps.length, bundles: bundles.length, ...cnt,
    fonts: fonts.length, colors: colors.length },
  bundles, trees: metas,
};
fs.writeFileSync(idxFile, JSON.stringify(index));
fs.writeFileSync(path.join(DST, 'stats.json'), JSON.stringify({ comps: agg.comps, fonts, colors }));

console.log(`✓ 拆分完成 ${metas.length} 棵树 · ${agg.nodes} 节点 · ${agg.comps.length} 组件类 · P/D/C ${cnt.P}/${cnt.D}/${cnt.C}` +
  ` · 字号 ${fonts.length} 档 · 色 ${colors.length} 种 · 解析 ${tParse}ms · 总计 ${Date.now() - t0}ms`);
