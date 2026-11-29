/* ScrollRect 模型：内容节点、方向、条目间距、补足克隆数、最大滚动量（纯推导，不改数据） */
import type { TreeModel } from './treeOps.ts';

export type ScrollInfo = {
  owner: number;
  content: number;
  dir: 'v' | 'h';
  pitch: number;       // 条目间距（px，绝对值）
  sign: 1 | -1;        // 条目排列方向（+1 = 向下/向右）
  template: number;    // 用于克隆的子节点 uid
  clones: number;      // 补足到 8 条所需克隆数
  max: number;         // 最大滚动量
  pitchGuessed: boolean;
};

const cache = new WeakMap<TreeModel, Map<number, ScrollInfo | null>>();
export const MIN_ITEMS = 8;

export function scrollInfo(m: TreeModel, owner: number): ScrollInfo | null {
  let mm = cache.get(m);
  if (!mm) { mm = new Map(); cache.set(m, mm); }
  if (mm.has(owner)) return mm.get(owner)!;
  let content = -1;
  for (const [c, o] of m.scrollOwner) if (o === owner) { content = c; break; }
  if (content < 0) { mm.set(owner, null); return null; }
  const C = m.nodes[content];
  const O = m.nodes[owner];
  const kids = C.children.map((u) => m.nodes[u]);
  let dir: 'v' | 'h' = O.box.w > O.box.h * 1.5 ? 'h' : 'v';
  if (kids.length >= 2) {
    const dx = Math.abs(kids[1].box.x - kids[0].box.x), dy = Math.abs(kids[1].box.y - kids[0].box.y);
    if (dx > dy) dir = 'h'; else if (dy > dx) dir = 'v';
  }
  let pitch = 0, guessed = false, sign: 1 | -1 = 1;
  if (kids.length >= 2) pitch = dir === 'v' ? kids[1].box.y - kids[0].box.y : kids[1].box.x - kids[0].box.x;
  if (!pitch || Math.abs(pitch) < 4) {
    const t = kids[kids.length - 1];
    pitch = t ? (dir === 'v' ? t.box.h : t.box.w) + 8 : 48;
    guessed = true;
  }
  if (pitch < 0) sign = -1;
  pitch = Math.abs(pitch);
  const template = kids.length ? kids[kids.length - 1].uid : -1;
  const clones = template >= 0 ? Math.max(0, MIN_ITEMS - kids.length) : 0;
  // 内容范围：真实子孙包围盒 + 克隆延伸
  let lo = Infinity, hi = -Infinity;
  for (let u = content + 1; u <= content + C.descendants; u++) {
    const b = m.nodes[u].box;
    if (b.w <= 0 && b.h <= 0) continue;
    lo = Math.min(lo, dir === 'v' ? b.y : b.x);
    hi = Math.max(hi, dir === 'v' ? b.y + b.h : b.x + b.w);
  }
  if (!isFinite(lo)) { lo = dir === 'v' ? O.box.y : O.box.x; hi = lo; }
  hi += clones * pitch;
  const vpLo = dir === 'v' ? O.box.y : O.box.x;
  const vpSize = dir === 'v' ? O.box.h : O.box.w;
  const max = Math.max(0, hi - Math.max(lo, vpLo) - vpSize);
  const info: ScrollInfo = { owner, content, dir, pitch, sign, template, clones, max, pitchGuessed: guessed };
  mm.set(owner, info);
  return info;
}
