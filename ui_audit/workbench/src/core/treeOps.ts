/* 树操作：flatten / walk / findPath / filter。
   内部索引一律用前序自增 uid（pathID 只读展示）。这里不改写任何 rect —— 只推导显示坐标。 */
import { rootRectOf, screenBoxOf, type RootRect, type ScreenBox } from './coords.ts';
import { kindOf, ixOf, animOf, hasState, hasPalette, hasMask, hasBlur, type Kind, type IxKind, type AnimKind } from './kinds.ts';
import type { RawNode, RawTree, TreeMeta } from '../data/types.ts';

export type Fill = { hex: string; a: number; src: string };
export type TextSpec = { s: string; size: number; hex: string; a: number; min?: number; max?: number; auto: boolean; src: string };

export type FlatNode = {
  uid: number;
  parent: number;
  depth: number;
  idx: number;            // 在父节点 children 中的序号
  raw: RawNode;
  children: number[];
  box: ScreenBox;         // 层（画板）坐标，已规范化为正宽高
  rel: { x: number; y: number }; // 相对父 box
  flipped: boolean;       // 原 rect 宽/高为负
  kind: Kind;
  ix: IxKind | null;
  anim: AnimKind;
  state: boolean;
  palette: boolean;
  mask: boolean;
  blur: boolean;
  activeInHier: boolean;
  fill: Fill | null;
  text: TextSpec | null;
  descendants: number;
};

export type TreeModel = {
  meta: TreeMeta;
  rr: RootRect;
  nodes: FlatNode[];
  raw: RawTree;
  scrollOwner: Map<number, number>; // contentUid → scrollRectUid
};

const FILL_KEYS = ['Image', 'ImageExtend', 'SlicedFilledImage', 'RawImage'];
const TEXT_KEYS = ['TextMeshProUGUI', 'Text', 'TextLabel'];

export function hexOf(c: number[]) {
  return '#' + c.slice(0, 3).map((x) => ('0' + Math.round(Math.max(0, Math.min(1, x)) * 255).toString(16)).slice(-2)).join('');
}

export function flatten(meta: TreeMeta, raw: RawTree): TreeModel {
  const rr = rootRectOf(raw.root.rect);
  const nodes: FlatNode[] = [];
  const walk = (n: RawNode, parent: number, idx: number, parentActive: boolean) => {
    const uid = nodes.length;
    const comps = n.components || [];
    const sb = screenBoxOf(rr, n.rect);
    const pb = parent >= 0 ? nodes[parent].box : { x: 0, y: 0 };
    const st = n.style || {};
    let fill: Fill | null = null;
    let text: TextSpec | null = null;
    for (const k of FILL_KEYS) {
      const v = st[k];
      if (v && v.color && !fill) fill = { hex: hexOf(v.color), a: v.color[3] ?? 1, src: k };
    }
    for (const k of TEXT_KEYS) {
      const v = st[k];
      if (v && !text && (v.text != null || v.fontSize)) {
        const c = v.color || [1, 1, 1, 1];
        text = { s: v.text ?? '', size: v.fontSize || 16, hex: hexOf(c), a: c[3] ?? 1, min: v.fontMin, max: v.fontMax, auto: !!v.autoSize, src: k };
      }
    }
    const active = parentActive && n.active !== false;
    const fn: FlatNode = {
      uid, parent, depth: n.depth ?? (parent >= 0 ? nodes[parent].depth + 1 : 0), idx, raw: n, children: [],
      box: { x: sb.x, y: sb.y, w: sb.w, h: sb.h },
      rel: { x: sb.x - pb.x, y: sb.y - pb.y },
      flipped: sb.flipped,
      kind: kindOf(n.name, comps),
      ix: ixOf(n.name, comps, sb.w, sb.h),
      anim: animOf(comps),
      state: hasState(comps), palette: hasPalette(comps), mask: hasMask(comps), blur: hasBlur(comps),
      activeInHier: active, fill, text, descendants: 0,
    };
    nodes.push(fn);
    if (parent >= 0) nodes[parent].children.push(uid);
    (n.children || []).forEach((c, i) => walk(c, uid, i, active));
    fn.descendants = nodes.length - uid - 1;
  };
  walk(raw.root, -1, 0, true);
  const m: TreeModel = { meta, rr, nodes, raw, scrollOwner: new Map() };
  for (const n of nodes) {
    if (n.ix === 'scroll') {
      const c = scrollContentOf(m, n.uid);
      if (c != null) m.scrollOwner.set(c, n.uid);
    }
  }
  return m;
}

/** 前序遍历 */
export function walk(m: TreeModel, fn: (n: FlatNode) => void | false, from = 0) {
  const go = (u: number) => {
    const n = m.nodes[u];
    if (fn(n) === false) return;
    n.children.forEach(go);
  };
  go(from);
}

/** 祖先链（含自身），根在前 */
export function findPath(m: TreeModel, uid: number): FlatNode[] {
  const out: FlatNode[] = [];
  let u = uid;
  while (u >= 0) { out.unshift(m.nodes[u]); u = m.nodes[u].parent; }
  return out;
}

/** 选择器路径：同名兄弟用 :nth(i) 消歧 */
export function selectorPath(m: TreeModel, uid: number): string {
  return findPath(m, uid).map((n) => {
    if (n.parent < 0) return n.raw.name;
    const sib = m.nodes[n.parent].children.map((c) => m.nodes[c]);
    const same = sib.filter((s) => s.raw.name === n.raw.name);
    return same.length > 1 ? `${n.raw.name}:nth(${same.indexOf(n)})` : n.raw.name;
  }).join(' > ');
}

/** 过滤：返回命中节点 + 祖先（用于图层树搜索） */
export function filterTree(m: TreeModel, q: string): { hits: Set<number>; keep: Set<number> } {
  const hits = new Set<number>();
  const keep = new Set<number>();
  const s = q.trim().toLowerCase();
  if (!s) return { hits, keep };
  for (const n of m.nodes) {
    const hay = n.raw.name.toLowerCase() + ' ' + (n.raw.components || []).join(' ').toLowerCase() + ' ' + (n.text?.s || '').toLowerCase();
    if (hay.includes(s)) {
      hits.add(n.uid);
      let u = n.uid;
      while (u >= 0 && !keep.has(u)) { keep.add(u); u = m.nodes[u].parent; }
    }
  }
  return { hits, keep };
}

export function isButtonNode(n: FlatNode) {
  return n.kind === 'btn' || n.ix === 'button' || n.ix === 'hold' || /^(Bt|bt|Btn)[A-Z_]|^Button[A-Z_]|Button$/.test(n.raw.name);
}

export function buttonNames(m: TreeModel) {
  return [...new Set(m.nodes.filter(isButtonNode).map((n) => n.raw.name))];
}

/** ScrollRect → 内容节点（Viewport/Content 优先，否则第一个有子节点的子级） */
export function scrollContentOf(m: TreeModel, uid: number): number | null {
  const n = m.nodes[uid];
  const kids = n.children.map((c) => m.nodes[c]);
  const vp = kids.find((k) => /viewport/i.test(k.raw.name)) || kids.find((k) => k.mask);
  const pool = vp ? vp.children.map((c) => m.nodes[c]) : kids;
  const c = pool.find((k) => /content/i.test(k.raw.name)) || pool.find((k) => k.children.length > 0);
  return c ? c.uid : null;
}
