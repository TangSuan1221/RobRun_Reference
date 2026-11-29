/* 左栏②：图层树（缩进 / 折叠 / 组件类图标 / 搜索过滤 / 双向同步选中 / 显示隐藏 active=false）
   虚拟列表：2456 节点的页面也只渲染可视行 */
import { useEffect, useMemo, useRef, useState, type CSSProperties } from 'react';
import { useWB, nodeKey } from '../store/useWorkbench.ts';
import { getModel } from '../data/loadTree.ts';
import { filterTree, type TreeModel } from '../core/treeOps.ts';
import { IX_LABEL, KIND_LABEL } from '../core/kinds.ts';

const ROW = 22;

function Glyph({ kind }: { kind: string }) {
  const p: Record<string, JSX.Element> = {
    btn: <rect x="2" y="4" width="10" height="6" rx="1.5" />,
    txt: <path d="M3 3h8M7 3v8" />,
    img: <><rect x="2" y="2.5" width="10" height="9" rx="1" /><path d="M2.5 10l3-3 2 2 2-2.5 2.5 3" /></>,
    panel: <><rect x="2" y="2" width="10" height="10" rx="1" /><path d="M2 6h10" /></>,
    dlg: <><rect x="1.5" y="3" width="11" height="8" rx="1.5" /><path d="M1.5 5.5h11" /></>,
    misc: <rect x="3" y="3" width="8" height="8" rx="1" strokeDasharray="2 1.5" />,
  };
  return <svg className={'gl g-' + kind} viewBox="0 0 14 14" width="14" height="14" fill="none" stroke="currentColor" strokeWidth="1.3">{p[kind]}</svg>;
}

export function LayerTree({ q }: { q: string }) {
  const layers = useWB((s) => s.layers);
  const active = useWB((s) => s.activeLayer);
  const sel = useWB((s) => s.sel);
  const showHidden = useWB((s) => s.opts.showHidden);
  const forced = useWB((s) => s.vis);
  const ver = useWB((s) => s.modelVer);
  const layer = layers.find((l) => l.key === active) || layers[0];
  const m: TreeModel | null = layer ? getModel(layer.treeId) : null;
  const [collapsed, setCollapsed] = useState<Set<number>>(new Set());
  const [scrollTop, setScrollTop] = useState(0);
  const [h, setH] = useState(400);
  const box = useRef<HTMLDivElement>(null);

  // 默认折叠深度 ≥ 3 的有子节点项（大页面可读性）
  useEffect(() => {
    if (!m) return;
    const s = new Set<number>();
    for (const n of m.nodes) if (n.depth >= 2 && n.children.length && m.nodes.length > 120) s.add(n.uid);
    setCollapsed(s);
  }, [m, layer?.key, ver]);

  // 选中时展开祖先并滚动到可见
  useEffect(() => {
    if (!m || !sel || sel.layer !== layer?.key) return;
    let u = m.nodes[sel.uid]?.parent ?? -1;
    let changed = false;
    const next = new Set(collapsed);
    while (u >= 0) { if (next.delete(u)) changed = true; u = m.nodes[u].parent; }
    if (changed) setCollapsed(next);
  }, [sel?.uid, sel?.layer]);

  const { hits, keep } = useMemo(() => (m ? filterTree(m, q) : { hits: new Set<number>(), keep: new Set<number>() }), [m, q]);

  const rows = useMemo(() => {
    if (!m || !layer) return [] as number[];
    const out: number[] = [];
    const filtering = q.trim().length > 0;
    const go = (u: number) => {
      const n = m.nodes[u];
      if (filtering && !keep.has(u)) return;
      if (!showHidden && n.raw.active === false && u !== layer.rootUid && forced[nodeKey(layer.key, u)] !== true) return;
      out.push(u);
      if (!filtering && collapsed.has(u)) return;
      for (const c of n.children) go(c);
    };
    go(layer.rootUid);
    return out;
  }, [m, layer, collapsed, q, keep, showHidden, forced]);

  useEffect(() => {
    if (!sel || sel.layer !== layer?.key || !box.current) return;
    const i = rows.indexOf(sel.uid);
    if (i < 0) return;
    const el = box.current;
    if (i * ROW < el.scrollTop || (i + 1) * ROW > el.scrollTop + el.clientHeight) el.scrollTop = i * ROW - el.clientHeight / 2;
  }, [sel?.uid, rows]);

  useEffect(() => {
    const el = box.current;
    if (!el) return;
    const ro = new ResizeObserver(() => setH(el.clientHeight));
    ro.observe(el);
    return () => ro.disconnect();
  }, []);

  if (!m || !layer) return <div className="empty">无图层</div>;
  const start = Math.max(0, Math.floor(scrollTop / ROW) - 10);
  const end = Math.min(rows.length, Math.ceil((scrollTop + h) / ROW) + 10);
  const base = m.nodes[layer.rootUid].depth;

  return (
    <div className="ltree-wrap">
      {layers.length > 1 && (
        <div className="ltabs">
          {layers.map((l) => (
            <button key={l.key} className={l.key === layer.key ? 'on' : ''} onClick={() => useWB.getState().setActiveLayer(l.key)} title={l.label}>
              {l.role === 'page' ? '页面' : l.role === 'compose' ? '叠加' : l.role === 'modal' ? '弹窗' : l.role === 'tab' ? 'Tab' : '插入'}
              <span>{(l.label || getModel(l.treeId)?.meta.name || '').replace(/^(KeyboardMouse|Touch|Keyboard)/, '')}</span>
            </button>
          ))}
        </div>
      )}
      <div className="ltree-meta">
        {q ? <>命中 <b>{hits.size}</b> · </> : null}
        <b>{rows.length}</b> 行 / {layer.rootUid ? m.nodes[layer.rootUid].descendants + 1 : m.nodes.length} 节点
        <button onClick={() => setCollapsed(new Set())}>全展开</button>
        <button onClick={() => setCollapsed(new Set(m.nodes.filter((n) => n.children.length && n.uid !== layer.rootUid).map((n) => n.uid)))}>全折叠</button>
      </div>
      <div className="ltree" ref={box} onScroll={(e) => setScrollTop((e.target as HTMLElement).scrollTop)} tabIndex={0} data-ltree>
        <div style={{ height: rows.length * ROW, position: 'relative' }}>
          {rows.slice(start, end).map((u, i) => {
            const n = m.nodes[u];
            const isSel = sel?.layer === layer.key && sel.uid === u;
            const hid = n.raw.active === false;
            const fv = forced[nodeKey(layer.key, u)];
            const style: CSSProperties = { top: (start + i) * ROW, paddingLeft: 6 + (n.depth - base) * 12 };
            return (
              <div key={u} className={'lrow' + (isSel ? ' sel' : '') + (hid && fv !== true ? ' off' : '') + (hits.has(u) ? ' hit' : '')} style={style}
                onClick={() => useWB.getState().setSel({ layer: layer.key, uid: u })}
                onMouseEnter={() => useWB.getState().setHover({ layer: layer.key, uid: u })}
                onMouseLeave={() => useWB.getState().setHover(null)}
                onContextMenu={(e) => { e.preventDefault(); useWB.getState().setSel({ layer: layer.key, uid: u }); useWB.getState().setCtx({ x: e.clientX, y: e.clientY, ref: { layer: layer.key, uid: u } }); }}
                title={`${n.raw.name}\n${KIND_LABEL[n.kind]}${n.ix ? ' · ' + IX_LABEL[n.ix] : ''}\n${(n.raw.components || []).join(', ')}`}>
                <span className={'tw' + (n.children.length ? '' : ' leaf') + (collapsed.has(u) ? '' : ' open')}
                  onClick={(e) => {
                    e.stopPropagation();
                    if (!n.children.length) return;
                    const s = new Set(collapsed);
                    if (e.altKey) {
                      const close = !s.has(u);
                      for (let x = u; x <= u + n.descendants; x++) if (m.nodes[x].children.length) close ? s.add(x) : s.delete(x);
                    } else if (s.has(u)) s.delete(u); else s.add(u);
                    setCollapsed(s);
                  }} />
                <Glyph kind={n.kind} />
                <span className="ln">{n.raw.name}</span>
                {n.ix && <span className="ixt">{IX_LABEL[n.ix]}</span>}
                {n.state && <span className="stt" title="State* 状态机">S</span>}
                <span className="eye" title={hid ? '默认隐藏（active=false）· 点击强制显示/恢复' : '点击强制隐藏/恢复'}
                  onClick={(e) => {
                    e.stopPropagation();
                    const k = nodeKey(layer.key, u);
                    const cur = forced[k];
                    useWB.getState().setVis(k, cur === undefined ? (hid ? true : false) : null);
                  }}>
                  {fv === true ? '◉' : fv === false ? '◌' : hid ? '◌' : '○'}
                </span>
              </div>
            );
          })}
        </div>
      </div>
    </div>
  );
}
