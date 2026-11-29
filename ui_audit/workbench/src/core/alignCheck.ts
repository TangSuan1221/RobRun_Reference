/* 1:1 校验（§4.6）：对当前页每个节点 getBoundingClientRect() 反算回 1920 坐标系，与 node.rect（§3 公式）逐个比对 */
import { screenBoxOf } from './coords.ts';
import type { TreeModel } from './treeOps.ts';

export type AlignOut = { total: number; rendered: number; maxDev: number; over: number; bad: { uid: number; dev: number }[]; ms: number };

/**
 * @param layerEl 该层根 DOM（.layer）
 * @param boardEl 画板 DOM（坐标原点）
 * @param zoom 当前缩放
 */
export function measureLayer(m: TreeModel, rootUid: number, layerEl: HTMLElement, boardEl: HTMLElement, zoom: number, dx: number, dy: number): AlignOut {
  const t0 = performance.now();
  const b = boardEl.getBoundingClientRect();
  const els = layerEl.querySelectorAll<HTMLElement>('[data-u]');
  const seen = new Uint8Array(m.nodes.length);
  let rendered = 0, maxDev = 0, over = 0;
  const bad: { uid: number; dev: number }[] = [];
  const end = rootUid + m.nodes[rootUid].descendants;
  for (const el of els) {
    const uid = +el.dataset.u!;
    if (uid < rootUid || uid > end || seen[uid]) continue;
    seen[uid] = 1;
    rendered++;
    const r = el.getBoundingClientRect();
    const x = (r.left - b.left) / zoom - dx;
    const y = (r.top - b.top) / zoom - dy;
    const w = r.width / zoom, h = r.height / zoom;
    const e = screenBoxOf(m.rr, m.nodes[uid].raw.rect);
    const dev = Math.max(Math.abs(x - e.x), Math.abs(y - e.y), Math.abs(w - e.w), Math.abs(h - e.h));
    if (dev > maxDev) maxDev = dev;
    if (dev > 0.5) { over++; if (bad.length < 500) bad.push({ uid, dev }); }
  }
  // 漏渲染的节点也算超差
  for (let u = rootUid; u <= end; u++) if (!seen[u]) { over++; if (bad.length < 500) bad.push({ uid: u, dev: Infinity }); }
  bad.sort((a, b2) => b2.dev - a.dev);
  return { total: end - rootUid + 1, rendered, maxDev, over, bad, ms: performance.now() - t0 };
}
