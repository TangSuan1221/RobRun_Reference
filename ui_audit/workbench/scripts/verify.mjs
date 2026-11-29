#!/usr/bin/env node
/* 无头校验（DOM 桩，参考 preview/smoke_test.js）
   1) 数据完整：每棵树 flatten 节点数 == 原始树节点数 → `data OK: 408 trees, 39509 nodes`
   2) 布局 1:1：用 core/render.ts 的 nodeCss 在 DOM 桩上嵌套定位，累加得到绝对框，与 §3 公式逐节点比对
   3) 规格断言：GlobalNotificationView 顶 210 / 底部读条 6px / 统计 616 类 / P·D·C = 46·100·262
   4) 页面流：从 KeyboardMouseBattleUi 出发可达弹窗数 ≥ 8（含"显示隐藏层"后的按钮）
   需要 Node ≥ 22.6（原生剥离 TS 类型）。 */
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const here = path.dirname(fileURLToPath(import.meta.url));
const WB = path.resolve(here, '..');
const imp = (p) => import(pathToFileURL(path.join(WB, p)).href);
const { flatten } = await imp('src/core/treeOps.ts');
const { nodeCss } = await imp('src/core/render.ts');
const { toScreen, normalizeBox, rootRectOf } = await imp('src/core/coords.ts');
const { reachable } = await imp('src/core/flowRules.ts');

const DATA = path.join(WB, 'public', 'data');
if (!fs.existsSync(path.join(DATA, 'index.json'))) {
  console.error('✗ public/data 不存在，先运行 npm run split');
  process.exit(1);
}
const I = JSON.parse(fs.readFileSync(path.join(DATA, 'index.json'), 'utf8'));
const S = JSON.parse(fs.readFileSync(path.join(DATA, 'stats.json'), 'utf8'));

/* ---------- 最小 DOM 桩 ---------- */
function mk() {
  return { style: {}, children: [], parent: null, appendChild(c) { c.parent = this; this.children.push(c); return c; } };
}
function absRect(el) {
  let x = 0, y = 0, e = el;
  while (e && e.style.left != null) { x += e.style.left; y += e.style.top; e = e.parent; }
  return { x, y, w: el.style.width, h: el.style.height };
}

const fails = [];
const assert = (ok, msg) => { if (!ok) fails.push(msg); };
const countRaw = (n) => 1 + (n.children || []).reduce((a, c) => a + countRaw(c), 0);

let trees = 0, nodes = 0, rendered = 0, maxDev = 0, over = 0;
const t0 = Date.now();
const models = new Map();
for (const meta of I.trees) {
  const raw = JSON.parse(fs.readFileSync(path.join(DATA, 'trees', meta.id + '.json'), 'utf8'));
  const m = flatten(meta, raw);
  models.set(meta.id, m);
  const nRaw = countRaw(raw.root);
  assert(m.nodes.length === nRaw && nRaw === meta.nodeCount, `${meta.name}: flatten ${m.nodes.length} ≠ raw ${nRaw} ≠ index ${meta.nodeCount}`);
  trees++; nodes += nRaw;

  // DOM 桩渲染
  const board = mk();
  board.style = {};
  const els = new Array(m.nodes.length);
  for (const n of m.nodes) {
    const el = mk();
    el.style = nodeCss(m, n.uid, 0);
    els[n.uid] = el;
    (n.parent >= 0 ? els[n.parent] : board).appendChild(el);
  }
  const rr = rootRectOf(raw.root.rect);
  for (const n of m.nodes) {
    rendered++;
    const got = absRect(els[n.uid]);
    const exp = normalizeBox(toScreen(rr, n.raw.rect));
    const dev = Math.max(Math.abs(got.x - exp.x), Math.abs(got.y - exp.y), Math.abs(got.w - exp.w), Math.abs(got.h - exp.h));
    if (dev > maxDev) maxDev = dev;
    if (dev > 0.5) over++;
  }
}

/* ---------- 规格断言 ---------- */
const T = I.totals;
assert(T.trees === 408, 'trees ' + T.trees);
assert(T.nodes === 39509, 'nodes ' + T.nodes);
assert(S.comps.length === 616 && T.comps === 616, 'comps ' + S.comps.length);
assert(T.P === 46 && T.D === 100 && T.C === 262, `P/D/C ${T.P}/${T.D}/${T.C}`);

const find = (root, nm) => [...models.get(I.trees.find((t) => t.name === root).id).nodes].find((n) => n.raw.name === nm);
const hud = models.get(I.trees.find((t) => t.name === 'KeyboardMouseBattleUi').id);
const hr = hud.raw.root.rect;
assert(hr[0] === 0 && hr[1] === 0 && hr[2] === 1920 && hr[3] === 1080, 'HUD 根 ≠ [0,0,1920,1080]');
assert(hud.nodes.length === 968, 'HUD 节点 ' + hud.nodes.length);
const gn = find('KeyboardMouseTopBattleUI', 'GlobalNotificationView');
assert(gn && Math.abs(gn.box.y - 210) < 1e-6 && gn.box.w === 1920 && gn.box.h === 64, 'GlobalNotificationView top ' + gn?.box.y);
const pb = find('KeyboardMouseInventoryItemCumulative', 'ProgressBar');
assert(pb && pb.box.w === 1920 && pb.box.h === 6 && Math.abs(pb.box.y + pb.box.h - 1073) < 1e-6, 'ProgressBar ' + JSON.stringify(pb?.box));

/* ---------- 页面流 ---------- */
const flow = JSON.parse(fs.readFileSync(path.join(WB, 'mock', 'flow-rules.json'), 'utf8'));
const roots = I.trees.map((r) => ({ ...r, buttons: [...r.buttons, ...r.buttonsHidden] }));
const reach = reachable(flow, I.trees.find((t) => t.name === 'KeyboardMouseBattleUi').id, roots);
const reachVisible = reachable(flow, I.trees.find((t) => t.name === 'KeyboardMouseBattleUi').id, I.trees);
assert(reach.size >= 8, 'HUD 可达弹窗 ' + reach.size);

const ms = Date.now() - t0;
console.log(`data OK: ${trees} trees, ${nodes} nodes`.replace(/^data OK/, fails.length ? 'data CHECK' : 'data OK'));
console.log(`layout ${over === 0 ? 'OK' : 'FAIL'}: rendered ${rendered}/${nodes} · max dev ${maxDev.toFixed(4)}px · over(>0.5px) ${over}`);
console.log(`stats: comps ${S.comps.length} · P/D/C ${T.P}/${T.D}/${T.C} · fonts ${S.fonts.length} · colors ${S.colors.length}`);
console.log(`spec: GlobalNotificationView top=${gn?.box.y} · ProgressBar ${pb?.box.w}×${pb?.box.h} bottom=${1080 - pb?.box.y - pb?.box.h}px`);
console.log(`flow: HUD → ${reach.size} 个可达弹窗（仅默认可见按钮 ${reachVisible.size}）`);
console.log(`(${ms}ms)`);
if (fails.length || over) {
  console.error('✗ ' + fails.length + ' 项失败：\n  ' + fails.slice(0, 20).join('\n  '));
  process.exit(1);
}
