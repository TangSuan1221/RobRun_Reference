/* 页面地图：46 个页面级 + 跳转可达的弹窗，力导向布局（纯 SVG，自写迭代） */
import { useEffect, useMemo, useRef, useState } from 'react';
import { useWB } from '../store/useWorkbench.ts';
import { getIndex } from '../data/loadTree.ts';
import { linksOf, reachable } from '../core/flowRules.ts';
import type { TreeMeta } from '../data/types.ts';

type N = { id: number; x: number; y: number; vx: number; vy: number; t: TreeMeta };

export function PageMap() {
  const idx = getIndex()!;
  const flow = useWB((s) => s.flow);
  const pageId = useWB((s) => s.pageId);
  const [withHidden, setWithHidden] = useState(true);
  const [hover, setHover] = useState<number | null>(null);
  const wrap = useRef<HTMLDivElement>(null);
  const [size, setSize] = useState({ w: 1000, h: 700 });

  const roots = useMemo(() => idx.trees.map((t) => ({ ...t, buttons: withHidden ? [...t.buttons, ...t.buttonsHidden] : t.buttons })), [idx, withHidden]);
  const graph = useMemo(() => {
    const ids = new Set(idx.trees.filter((t) => t.cls === 'P').map((t) => t.id));
    const edges: { s: number; t: number; btn: string }[] = [];
    // 从全部 P 出发 + 一跳目标
    for (const id of [...ids]) for (const l of linksOf(flow, roots[id], roots)) { edges.push({ s: id, t: l.target, btn: l.btn }); ids.add(l.target); }
    for (const id of [...ids]) if (!idx.trees[id] || idx.trees[id].cls === 'P') continue; else for (const l of linksOf(flow, roots[id], roots)) { if (ids.has(l.target)) edges.push({ s: id, t: l.target, btn: l.btn }); }
    // 设备变体边
    const vEdges: { s: number; t: number }[] = [];
    for (const id of ids) { const v = idx.trees[id].variant; if (v != null && ids.has(v) && id < v) vEdges.push({ s: id, t: v }); }
    return { ids: [...ids], edges, vEdges };
  }, [idx, flow, roots]);

  const reach = useMemo(() => reachable(flow, pageId, roots), [flow, pageId, roots]);

  const [nodes, setNodes] = useState<N[]>([]);
  useEffect(() => {
    const el = wrap.current!;
    const ro = new ResizeObserver(() => setSize({ w: el.clientWidth, h: el.clientHeight }));
    ro.observe(el);
    return () => ro.disconnect();
  }, []);
  useEffect(() => {
    const W = size.w, H = size.h;
    const ns: N[] = graph.ids.map((id, i) => {
      const a = (i / graph.ids.length) * Math.PI * 2;
      const t = idx.trees[id];
      const kx = /^Touch/.test(t.name) ? 0.25 : 0.75;
      return { id, x: W * kx + Math.cos(a) * 120, y: H / 2 + Math.sin(a) * H * 0.35, vx: 0, vy: 0, t };
    });
    const at = new Map(ns.map((n) => [n.id, n]));
    for (let it = 0; it < 360; it++) {
      const alpha = 1 - it / 360;
      for (let i = 0; i < ns.length; i++) for (let j = i + 1; j < ns.length; j++) {
        const a = ns[i], b = ns[j];
        let dx = b.x - a.x, dy = b.y - a.y;
        const d2 = dx * dx + dy * dy || 1;
        const f = 2600 / d2;
        const d = Math.sqrt(d2);
        dx /= d; dy /= d;
        a.vx -= dx * f; a.vy -= dy * f; b.vx += dx * f; b.vy += dy * f;
      }
      for (const e of [...graph.edges, ...graph.vEdges]) {
        const a = at.get(e.s), b = at.get(e.t);
        if (!a || !b) continue;
        const dx = b.x - a.x, dy = b.y - a.y;
        const d = Math.hypot(dx, dy) || 1;
        const f = (d - 110) * 0.012;
        a.vx += (dx / d) * f; a.vy += (dy / d) * f; b.vx -= (dx / d) * f; b.vy -= (dy / d) * f;
      }
      for (const n of ns) {
        n.vx += (W / 2 - n.x) * 0.0016; n.vy += (H / 2 - n.y) * 0.0022;
        n.x += n.vx * alpha; n.y += n.vy * alpha; n.vx *= 0.6; n.vy *= 0.6;
        n.x = Math.max(70, Math.min(W - 70, n.x)); n.y = Math.max(30, Math.min(H - 30, n.y));
      }
    }
    setNodes(ns);
  }, [graph, size, idx]);

  const at = new Map(nodes.map((n) => [n.id, n]));
  const hl = hover ?? pageId;
  const short = (s: string) => s.replace(/^(KeyboardMouse|KeybordMouse|Keyboard)/, 'KM·').replace(/^Touch/, 'T·').replace(/Dialog(View)?$/, '');

  return (
    <div className="pmap" ref={wrap}>
      <div className="pmap-bar">
        <b>页面地图</b>
        <span>{graph.ids.length} 节点（46 页面级 + 跳转目标）· {graph.edges.length} 条跳转 · {graph.vEdges.length} 对 KM↔Touch 变体</span>
        <label><input type="checkbox" checked={withHidden} onChange={(e) => setWithHidden(e.target.checked)} /> 含默认隐藏按钮</label>
        <span className="reach">当前页可达 <b>{reach.size}</b> 个弹窗</span>
        <span className="legend"><i className="lg-p" />P 页面级 <i className="lg-d" />D 弹窗级 <i className="lg-c" />C 组件级 <i className="lg-v" />设备变体</span>
      </div>
      <svg width={size.w} height={size.h}>
        <defs>
          <marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#6b6866" /></marker>
          <marker id="arrh" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#c5fb31" /></marker>
        </defs>
        {graph.vEdges.map((e, i) => {
          const a = at.get(e.s), b = at.get(e.t);
          if (!a || !b) return null;
          return <line key={'v' + i} x1={a.x} y1={a.y} x2={b.x} y2={b.y} className="pe-v" />;
        })}
        {graph.edges.map((e, i) => {
          const a = at.get(e.s), b = at.get(e.t);
          if (!a || !b) return null;
          const on = e.s === hl || e.t === hl;
          const dx = b.x - a.x, dy = b.y - a.y, d = Math.hypot(dx, dy) || 1;
          return (
            <g key={i}>
              <line x1={a.x} y1={a.y} x2={b.x - (dx / d) * 10} y2={b.y - (dy / d) * 10} className={'pe' + (on ? ' on' : '')} markerEnd={on ? 'url(#arrh)' : 'url(#arr)'} />
              {on && <text x={(a.x + b.x) / 2} y={(a.y + b.y) / 2 - 4} className="pe-l">{e.btn}</text>}
            </g>
          );
        })}
        {nodes.map((n) => {
          const isCur = n.id === pageId;
          const isReach = reach.has(n.id);
          return (
            <g key={n.id} transform={`translate(${n.x},${n.y})`} className={'pn cls-' + n.t.cls + (isCur ? ' cur' : '') + (isReach ? ' reach' : '')}
              onMouseEnter={() => setHover(n.id)} onMouseLeave={() => setHover(null)}
              onClick={() => { void useWB.getState().setPage(n.id); useWB.getState().setView('canvas'); }}>
              <circle r={4 + Math.sqrt(n.t.nodeCount) / 3.2} />
              <text y={-8 - Math.sqrt(n.t.nodeCount) / 3.2}>{short(n.t.name)}</text>
            </g>
          );
        })}
      </svg>
    </div>
  );
}
