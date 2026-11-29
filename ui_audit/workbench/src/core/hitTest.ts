/* 可见性 + 命中测试（Figma 式：取包含该点的最小可见节点；同面积取绘制顺序靠后者） */
import type { TreeModel } from './treeOps.ts';

export type VisCtx = { showHidden: boolean; forced: Record<string, any> };

/** 有效可见性数组（前序一次遍历）。forced[key] === true 强制显示 / false 强制隐藏 */
export function visArray(m: TreeModel, lk: string, rootUid: number, ctx: VisCtx): Uint8Array {
  const out = new Uint8Array(m.nodes.length);
  const end = rootUid + m.nodes[rootUid].descendants;
  for (let u = rootUid; u <= end; u++) {
    const n = m.nodes[u];
    const f = ctx.forced[lk + ':' + u];
    const own = f === true || (f !== false && (n.raw.active !== false || ctx.showHidden || u === rootUid));
    const parentOk = u === rootUid ? 1 : out[n.parent];
    out[u] = parentOk && own ? 1 : 0;
  }
  return out;
}

export type HitLayer = { key: string; m: TreeModel; rootUid: number; dx: number; dy: number; vis: Uint8Array; extra?: (uid: number) => { x: number; y: number } };

/** x,y 为画板坐标（1920 空间）。从上层到下层查找。 */
export function hitTest(layers: HitLayer[], x: number, y: number): { layer: string; uid: number } | null {
  for (let i = layers.length - 1; i >= 0; i--) {
    const L = layers[i];
    const lx = x - L.dx, ly = y - L.dy;
    let best = -1, bestA = Infinity;
    const end = L.rootUid + L.m.nodes[L.rootUid].descendants;
    for (let u = L.rootUid; u <= end; u++) {
      if (!L.vis[u]) continue;
      const b = L.m.nodes[u].box;
      if (b.w <= 0 || b.h <= 0) continue;
      const off = L.extra ? L.extra(u) : null;
      const bx = b.x + (off ? off.x : 0), by = b.y + (off ? off.y : 0);
      if (lx < bx || ly < by || lx > bx + b.w || ly > by + b.h) continue;
      const a = b.w * b.h;
      if (a <= bestA) { bestA = a; best = u; }
    }
    if (best >= 0) return { layer: L.key, uid: best };
  }
  return null;
}
