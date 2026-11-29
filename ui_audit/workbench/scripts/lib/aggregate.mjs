// @ts-check
/* 数据聚合（纯函数，Node 拆分脚本与浏览器共用同一份逻辑）。
   逻辑照抄 preview/app.js 的 buildComp() / renderTokens()，只是输出为可序列化结构。
   ✗ 不手抄 report_*.md 的任何数字，一律从树数据实时聚合。 */

export const BTN_RE = /Button|PointerButton|ClickButton|HoldPointer|OnScreen|Toggle|Composite/;
export const TXT_RE = /Text|Label|LocalizeString/;
export const IMG_RE = /Image|Sprite|Icon|Graphic/;
export const PANEL_RE = /Layout|CanvasGroup|Mask|Fitter|State/;
export const DLG_RE = /Dialog|Popup|Tooltip|Screen$/;

/** @param {any} n */
export function countNodes(n) {
  let c = 1;
  for (const x of n.children || []) c += countNodes(x);
  return c;
}

/** @param {number} c */
export function classOf(c) {
  return c >= 200 ? 'P' : c >= 50 ? 'D' : 'C';
}

const median = (/** @type {number[]} */ a) => {
  if (!a.length) return 0;
  const s = [...a].sort((x, y) => x - y);
  return s[Math.floor((s.length - 1) / 2)];
};
const quant = (/** @type {number[]} */ a, /** @type {number} */ p) => {
  if (!a.length) return 0;
  const s = [...a].sort((x, y) => x - y);
  return s[Math.min(s.length - 1, Math.max(0, Math.round((s.length - 1) * p)))];
};
const r1 = (/** @type {number} */ v) => Math.round(v * 10) / 10;

/** 0..1 浮点色 → #rrggbb */
export function hexOf(/** @type {number[]} */ c) {
  return '#' + c.slice(0, 3).map((x) => ('0' + Math.round(Math.max(0, Math.min(1, x)) * 255).toString(16)).slice(-2)).join('');
}

/**
 * @param {{treeId:number, cls:string, root:any}[]} trees  已带 treeId 的树列表
 */
export function aggregate(trees) {
  /** @type {Record<string, any>} */
  const C = {};
  /** @type {Record<string, number>} */
  const fonts = {};
  /** @type {Record<string, {n:number, owner:string}>} */
  const colors = {};
  let nodes = 0;

  for (const t of trees) {
    let uid = 0;
    /** @param {any} n */
    const walk = (n) => {
      const myUid = uid++;
      nodes++;
      const w = n.rect[2], h = n.rect[3];
      for (const c of n.components || []) {
        const o = C[c] || (C[c] = { n: 0, w: [], h: [], anc: {}, sample: [], ref: null });
        o.n++;
        if (o.w.length < 6000) { o.w.push(w); o.h.push(h); }
        const a = '[' + n.anchorMin + ']→[' + n.anchorMax + ']';
        o.anc[a] = (o.anc[a] || 0) + 1;
        if (o.sample.length < 6 && !o.sample.includes(n.name)) o.sample.push(n.name);
        // 插入预览用的样本实例：优先取 P/D 级页面里宽高都 > 0 的第一个
        const good = w > 0 && h > 0;
        if (good && (!o.ref || (o.ref.cls === 'C' && t.cls !== 'C'))) {
          o.ref = { treeId: t.treeId, uid: myUid, cls: t.cls };
        } else if (!o.ref) {
          o.ref = { treeId: t.treeId, uid: myUid, cls: t.cls, degenerate: true };
        }
      }
      for (const v of Object.values(n.style || {})) {
        if (v.fontSize && v.fontSize >= 4 && v.fontSize <= 200) fonts[v.fontSize] = (fonts[v.fontSize] || 0) + 1;
        if (v.color && v.color[3] > 0.02) {
          const hx = hexOf(v.color);
          const e = colors[hx] || (colors[hx] = { n: 0, owner: n.name });
          e.n++;
        }
      }
      for (const ch of n.children || []) walk(ch);
    };
    walk(t.root);
  }

  const comps = Object.entries(C)
    .map(([name, o]) => {
      const anc = Object.entries(o.anc).sort((a, b) => /** @type {number} */ (b[1]) - /** @type {number} */ (a[1]))[0];
      return {
        name,
        n: o.n,
        w50: r1(median(o.w)),
        h50: r1(median(o.h)),
        w5: r1(quant(o.w, 0.05)),
        w95: r1(quant(o.w, 0.95)),
        h5: r1(quant(o.h, 0.05)),
        h95: r1(quant(o.h, 0.95)),
        anchor: anc ? anc[0] : '—',
        anchorShare: anc ? r1((/** @type {number} */ (anc[1]) / o.n) * 100) : 0,
        sample: o.sample,
        ref: o.ref,
      };
    })
    .sort((a, b) => b.n - a.n);

  return { nodes, comps, fonts, colors };
}
