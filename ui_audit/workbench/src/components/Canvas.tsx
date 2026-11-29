/* 中间画布：无限画布（平移/缩放）+ 1920×1080 画板 + 多图层（页面 / 叠加 / Tab / 弹窗 / 插入件）
   - 滚轮缩放（0.05×–4×，以光标为中心）；空格拖拽 / 中键拖拽 / 左键拖空白处 平移
   - 命中测试 Figma 式：最小可见节点；悬停/选中框画在世界坐标层，线宽不随缩放变粗 */
import { memo, useCallback, useEffect, useLayoutEffect, useMemo, useRef, useState, type CSSProperties } from 'react';
import { useWB, nodeKey, type Layer } from '../store/useWorkbench.ts';
import { getModel, getStats, getIndex } from '../data/loadTree.ts';
import { visArray, hitTest, type HitLayer } from '../core/hitTest.ts';
import { autoPlacement, skinCss } from '../core/render.ts';
import { measureLayer } from '../core/alignCheck.ts';
import { pctOf } from '../core/coords.ts';
import { NodeBox, type RenderCtx } from './NodeBox.tsx';
import { Backdrop } from './interactions/Modal.tsx';
import { Rulers } from './Rulers.tsx';

export function layerOffset(l: Layer) {
  const m = getModel(l.treeId);
  if (!m) return { dx: l.dx, dy: l.dy, reason: '' };
  const a = autoPlacement(m, l.rootUid);
  return { dx: l.dx + a.dx, dy: l.dy + a.dy, reason: a.reason };
}

const LayerView = memo(function LayerView({ layer, idx }: { layer: Layer; idx: number }) {
  const m = getModel(layer.treeId)!;
  const opts = useWB((s) => s.opts);
  const interactive = useWB((s) => s.interactive);
  const nodeState = useWB((s) => s.nodeState);
  const forced = useWB((s) => s.vis);
  const ver = useWB((s) => s.modelVer);
  const vis = useMemo(() => visArray(m, layer.key, layer.rootUid, { showHidden: opts.showHidden, forced }), [m, layer.key, layer.rootUid, opts.showHidden, forced]);
  const c: RenderCtx = useMemo(
    () => ({ m, lk: layer.key, rootUid: layer.rootUid, vis, opts, interactive, nodeState, forced, ver }),
    [m, layer.key, layer.rootUid, vis, opts, interactive, nodeState, forced, ver],
  );
  const off = layerOffset(layer);
  const blur = layer.role === 'modal' && m.nodes.some((n) => n.blur);
  return (
    <div className="layer" data-layer={layer.key} data-role={layer.role} style={{ transform: `translate(${off.dx}px, ${off.dy}px)`, zIndex: idx }}>
      {layer.role === 'modal' && <Backdrop blur={blur} />}
      <NodeBox c={c} uid={layer.rootUid} />
    </div>
  );
});

function SelOverlay() {
  const sel = useWB((s) => s.sel);
  const hover = useWB((s) => s.hover);
  const layers = useWB((s) => s.layers);
  const zoom = useWB((s) => s.zoom);
  const checkResult = useWB((s) => s.checkResult);
  const check = useWB((s) => s.check);
  const markers = useWB((s) => s.ix);
  const boxOf = (ref: { layer: string; uid: number }) => {
    const l = layers.find((x) => x.key === ref.layer);
    if (!l) return null;
    const m = getModel(l.treeId);
    const n = m?.nodes[ref.uid];
    if (!n) return null;
    const o = layerOffset(l);
    const mo = n.ix === 'marker' ? (markers[nodeKey(l.key, n.uid)] as { x: number; y: number } | undefined) : undefined;
    return { n, m: m!, l, x: n.box.x + o.dx + (mo?.x || 0), y: n.box.y + o.dy + (mo?.y || 0), w: n.box.w, h: n.box.h };
  };
  const hv = hover && !(sel && hover.layer === sel.layer && hover.uid === sel.uid) ? boxOf(hover) : null;
  const sb = sel ? boxOf(sel) : null;
  const pageLayer = layers.find((l) => l.key === 'page');
  const pm = pageLayer ? getModel(pageLayer.treeId) : null;
  const po = pageLayer ? layerOffset(pageLayer) : { dx: 0, dy: 0 };
  return (
    <>
      {check && checkResult && pm && checkResult.treeId === pm.meta.id &&
        checkResult.bad.slice(0, 300).map((b) => {
          const n = pm.nodes[b.uid];
          return <div key={'bad' + b.uid} className="ov bad" style={{ left: n.box.x + po.dx, top: n.box.y + po.dy, width: Math.max(n.box.w, 2), height: Math.max(n.box.h, 2) }} />;
        })}
      {hv && (
        <div className="ov hover" style={{ left: hv.x, top: hv.y, width: Math.max(hv.w, 1), height: Math.max(hv.h, 1) }}>
          <div className="lb">{hv.n.raw.name} · {r1(hv.w)}×{r1(hv.h)}</div>
        </div>
      )}
      {sb && (
        <SelBox b={sb} zoom={zoom} />
      )}
    </>
  );
}
const r1 = (v: number) => Math.round(v * 10) / 10;

function SelBox({ b, zoom }: { b: { n: any; l: Layer; x: number; y: number; w: number; h: number }; zoom: number }) {
  const movable = b.l.role === 'insert' && b.n.uid === b.l.rootUid;
  const drag = useRef<{ x: number; y: number; dx: number; dy: number } | null>(null);
  const hs = [[0, 0], [0.5, 0], [1, 0], [1, 0.5], [1, 1], [0.5, 1], [0, 1], [0, 0.5]];
  return (
    <div
      className={'ov sel' + (movable ? ' movable' : '')}
      style={{ left: b.x, top: b.y, width: Math.max(b.w, 1), height: Math.max(b.h, 1) }}
      onPointerDown={movable ? (e) => {
        e.stopPropagation();
        (e.target as HTMLElement).setPointerCapture(e.pointerId);
        drag.current = { x: e.clientX, y: e.clientY, dx: b.l.dx, dy: b.l.dy };
      } : undefined}
      onPointerMove={movable ? (e) => {
        const d = drag.current;
        if (!d) return;
        useWB.getState().moveLayer(b.l.key, Math.round(d.dx + (e.clientX - d.x) / zoom), Math.round(d.dy + (e.clientY - d.y) / zoom));
      } : undefined}
      onPointerUp={() => { drag.current = null; }}
      title={movable ? '插入件：拖动可移动（只是显示偏移）' : '只读复刻：rect 不可改写'}
    >
      <div className="lb">{b.n.raw.name}</div>
      <div className="dim">{r1(b.w)} × {r1(b.h)}</div>
      {hs.map(([x, y], i) => <div key={i} className="hd" style={{ left: x * 100 + '%', top: y * 100 + '%' }} />)}
    </div>
  );
}

export function Canvas() {
  const stageRef = useRef<HTMLDivElement>(null);
  const boardRef = useRef<HTMLDivElement>(null);
  const layers = useWB((s) => s.layers);
  const zoom = useWB((s) => s.zoom);
  const panX = useWB((s) => s.panX);
  const panY = useWB((s) => s.panY);
  const opts = useWB((s) => s.opts);
  const interactive = useWB((s) => s.interactive);
  const check = useWB((s) => s.check);
  const ver = useWB((s) => s.modelVer);
  const skin = useWB((s) => s.skin);
  const pageId = useWB((s) => s.pageId);
  const forced = useWB((s) => s.vis);
  const [space, setSpace] = useState(false);
  const [panning, setPanning] = useState(false);
  const [checking, setChecking] = useState(false);
  const [hud, setHud] = useState('');

  /* ---------- 尺寸 ---------- */
  useLayoutEffect(() => {
    const el = stageRef.current!;
    const ro = new ResizeObserver(() => {
      if (!el.clientWidth || !el.clientHeight) return;
      useWB.getState().setMeasure(el.clientWidth, el.clientHeight);
      // 用户未手动缩放/平移前，尺寸变化一律重新适应窗口
      if (!useWB.getState().userView) useWB.getState().fit();
    });
    ro.observe(el);
    return () => ro.disconnect();
  }, []);

  /* ---------- 皮肤变量（全部颜色/字号 → CSS 变量） ---------- */
  const skinStyle = useMemo(() => {
    const s = getStats();
    if (!s) return '';
    return skinCss(s.colors.map((c) => c.hex), s.fonts.map((f) => f[0]));
  }, [ver > 0]);

  /* ---------- 命中层 ---------- */
  const hitLayers = useMemo<HitLayer[]>(() => layers.map((l) => {
    const m = getModel(l.treeId)!;
    const o = layerOffset(l);
    return { key: l.key, m, rootUid: l.rootUid, dx: o.dx, dy: o.dy, vis: visArray(m, l.key, l.rootUid, { showHidden: opts.showHidden, forced }) };
  }), [layers, opts.showHidden, forced, ver]);

  const toBoard = useCallback((cx: number, cy: number) => {
    const r = stageRef.current!.getBoundingClientRect();
    const { zoom: z, panX: px, panY: py } = useWB.getState();
    return { x: (cx - r.left - px) / z, y: (cy - r.top - py) / z };
  }, []);

  const pick = useCallback((cx: number, cy: number) => {
    const p = toBoard(cx, cy);
    const top = [...hitLayers].reverse();
    const modalIdx = top.findIndex((l) => useWB.getState().layers.find((x) => x.key === l.key)?.role === 'modal');
    // 有弹窗时只命中弹窗层及其之上
    const pool = modalIdx >= 0 ? top.slice(0, modalIdx + 1).reverse() : hitLayers;
    return { p, hit: hitTest(pool, p.x, p.y) };
  }, [hitLayers, toBoard]);

  /* ---------- 指针 ---------- */
  const down = useRef<{ x: number; y: number; px: number; py: number; pan: boolean; moved: boolean } | null>(null);
  const onPointerDown = (e: React.PointerEvent) => {
    const panBtn = e.button === 1 || (e.button === 0 && space);
    if (e.button !== 0 && !panBtn) return;
    const st = useWB.getState();
    down.current = { x: e.clientX, y: e.clientY, px: st.panX, py: st.panY, pan: panBtn, moved: false };
    if (panBtn) { e.preventDefault(); setPanning(true); }
    (e.currentTarget as HTMLElement).setPointerCapture(e.pointerId);
  };
  const onPointerMove = (e: React.PointerEvent) => {
    const d = down.current;
    if (d) {
      const mx = e.clientX - d.x, my = e.clientY - d.y;
      if (!d.moved && Math.hypot(mx, my) > 4) { d.moved = true; if (!d.pan) { d.pan = true; setPanning(true); } }
      if (d.pan && d.moved) { useWB.getState().setZoomPan(useWB.getState().zoom, d.px + mx, d.py + my); return; }
    }
    if (d?.pan) return;
    const { p, hit } = pick(e.clientX, e.clientY);
    useWB.getState().setHover(hit);
    if (hit) {
      const l = hitLayers.find((x) => x.key === hit.layer)!;
      const n = l.m.nodes[hit.uid];
      const pc = pctOf(l.m.rr, n.box);
      setHud(`${n.raw.name} · ${r1(n.box.w)}×${r1(n.box.h)} px · ${pc.w.toFixed(2)}%×${pc.h.toFixed(2)}% · @(${r1(n.box.x)},${r1(n.box.y)})`);
    } else setHud(`@(${Math.round(p.x)}, ${Math.round(p.y)})`);
  };
  const onPointerUp = (e: React.PointerEvent) => {
    const d = down.current;
    down.current = null;
    setPanning(false);
    if (!d || d.moved || d.pan) return;
    const { hit } = pick(e.clientX, e.clientY);
    useWB.getState().setSel(hit);
  };
  const onContext = (e: React.MouseEvent) => {
    e.preventDefault();
    const { hit } = pick(e.clientX, e.clientY);
    if (hit) { useWB.getState().setSel(hit); useWB.getState().setCtx({ x: e.clientX, y: e.clientY, ref: hit }); }
  };

  /* ---------- 滚轮：缩放 / 交互态下滚动 ScrollRect ---------- */
  useEffect(() => {
    const el = stageRef.current!;
    const onWheel = (e: WheelEvent) => {
      e.preventDefault();
      const st = useWB.getState();
      if (st.interactive && !e.ctrlKey) {
        const sc = (e.target as HTMLElement).closest?.('[data-scroll]') as HTMLElement | null;
        const max = sc ? +(sc.dataset.scrollMax || 0) : 0;
        if (sc && max > 0) {
          const k = sc.dataset.scroll!;
          const cur = (st.ix[k] as number) ?? 0;
          const d = sc.dataset.scrollDir === 'h' ? (e.deltaX || e.deltaY) : e.deltaY;
          st.setIx(k, Math.max(0, Math.min(max, cur + d)));
          return;
        }
      }
      const r = el.getBoundingClientRect();
      const cx = e.clientX - r.left, cy = e.clientY - r.top;
      const k = Math.exp(-e.deltaY * (e.ctrlKey ? 0.01 : 0.0018));
      const z = Math.max(0.05, Math.min(4, st.zoom * k));
      const f = z / st.zoom;
      st.setZoomPan(z, cx - (cx - st.panX) * f, cy - (cy - st.panY) * f);
    };
    el.addEventListener('wheel', onWheel, { passive: false });
    return () => el.removeEventListener('wheel', onWheel);
  }, []);

  /* ---------- 空格平移 ---------- */
  useEffect(() => {
    const kd = (e: KeyboardEvent) => {
      if (e.code === 'Space' && !(e.target as HTMLElement)?.closest?.('input,textarea,[contenteditable]')) { e.preventDefault(); setSpace(true); }
    };
    const ku = (e: KeyboardEvent) => { if (e.code === 'Space') setSpace(false); };
    window.addEventListener('keydown', kd);
    window.addEventListener('keyup', ku);
    return () => { window.removeEventListener('keydown', kd); window.removeEventListener('keyup', ku); };
  }, []);

  /* ---------- 首绘计时 ---------- */
  useLayoutEffect(() => {
    const t0 = (window as any).__rrSwitchT0;
    if (!t0) return;
    requestAnimationFrame(() => {
      const paint = performance.now() - t0;
      useWB.getState().setPerf({ paintMs: paint });
      (window as any).__rrSwitchT0 = 0;
    });
  }, [pageId, ver]);

  /* ---------- 1:1 校验 ---------- */
  const runCheck = useCallback(() => {
    const st = useWB.getState();
    const l = st.layers.find((x) => x.key === 'page');
    if (!l || !boardRef.current) return null;
    const m = getModel(l.treeId)!;
    const el = boardRef.current.querySelector<HTMLElement>('[data-layer="page"]');
    if (!el) return null;
    const o = layerOffset(l);
    const r = measureLayer(m, 0, el, boardRef.current, st.zoom, o.dx, o.dy);
    const res = { treeId: m.meta.id, name: m.meta.name, total: r.total, rendered: r.rendered, maxDev: r.maxDev, over: r.over, pass: r.over === 0 && r.rendered === r.total && r.maxDev < 0.5, ms: r.ms, bad: r.bad };
    st.setCheckResult(res);
    st.setPerf({ checkMs: r.ms });
    return res;
  }, []);
  (window as any).__rrRunCheck = async () => {
    setChecking(true);
    await new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(r)));
    const r = runCheck();
    setChecking(false);
    return r;
  };

  useEffect(() => {
    if (!check) return;
    let alive = true;
    setChecking(true);
    requestAnimationFrame(() => requestAnimationFrame(() => {
      if (!alive) return;
      runCheck();
      setChecking(false);
    }));
    return () => { alive = false; };
  }, [check, pageId, ver, opts.showHidden, opts.clip, forced]);

  const idx = getIndex();
  const page = idx && pageId >= 0 ? idx.trees[pageId] : null;
  const skinVars = Object.fromEntries(Object.entries(skin)) as CSSProperties;
  const worldStyle: CSSProperties = { transform: `translate(${panX}px, ${panY}px) scale(${zoom})`, ['--iz' as string]: 1 / zoom };

  return (
    <div
      ref={stageRef}
      className={'stage' + (space ? ' space' : '') + (panning ? ' panning' : '')}
      onPointerDown={onPointerDown}
      onPointerMove={onPointerMove}
      onPointerUp={onPointerUp}
      onPointerLeave={() => useWB.getState().setHover(null)}
      onContextMenu={onContext}
    >
      <style>{skinStyle}</style>
      <div className="world" style={worldStyle}>
        <div
          ref={boardRef}
          className={'artboard' + (opts.grid ? ' grid' : '') + (interactive ? ' ix' : '') + (checking ? ' checking' : '') + (opts.clip ? ' clipboard' : '')}
          style={skinVars}
          data-artboard
        >
          {layers.filter((l) => getModel(l.treeId)).map((l, i) => <LayerView key={l.key} layer={l} idx={i} />)}
          {opts.safe && <div className="safe-zone"><span>安全区 3.5%</span></div>}
        </div>
        {page && (
          <div className="artboard-title" style={{ left: 0, top: 0, bottom: 'auto', transform: 'translateY(-100%)' }}>
            <b>{page.name}</b><i>{page.cls} · {page.nodeCount} 节点 · 1920×1080</i>
          </div>
        )}
        <SelOverlay />
      </div>
      {opts.rulers && <Rulers />}
      <div className="stage-hud">{hud || '悬停查看 名称 · W×H · 屏幕% · @(x,y)'}</div>
    </div>
  );
}
