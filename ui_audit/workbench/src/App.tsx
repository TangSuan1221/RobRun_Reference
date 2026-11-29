/* 四区布局 + 全局快捷键 + 启动 */
import { useEffect, useRef, useState } from 'react';
import { useWB } from './store/useWorkbench.ts';
import { loadIndex, loadStats, getIndex, getModel } from './data/loadTree.ts';
import { TopBar } from './components/TopBar.tsx';
import { PageList } from './components/PageList.tsx';
import { LayerTree } from './components/LayerTree.tsx';
import { Canvas } from './components/Canvas.tsx';
import { Inspector } from './components/Inspector.tsx';
import { LibraryDrawer } from './components/LibraryDrawer.tsx';
import { PageMap } from './components/PageMap.tsx';
import { TokensView } from './components/TokensView.tsx';
import { ContextMenu } from './components/ContextMenu.tsx';

function CanvasToolbar() {
  const opts = useWB((s) => s.opts);
  const layers = useWB((s) => s.layers);
  const st = useWB.getState();
  const T = (k: keyof typeof opts, label: string, title?: string) => (
    <button className={opts[k] ? 'on' : ''} onClick={() => st.setOpt(k, !opts[k] as never)} title={title}>{label}</button>
  );
  const extra = layers.filter((l) => l.role !== 'page');
  return (
    <div className="ctool">
      {T('showHidden', '显示隐藏层', '显示 active=false 节点（半透明虚线）')}
      {T('grid', '网格 8px')}
      {T('safe', '安全区 3.5%')}
      {T('rulers', '标尺')}
      {T('clip', '遮罩裁切', 'RectMask2D / Mask 裁切子节点')}
      {T('anim', '动效', 'Animator / Tween → CSS 关键帧伪动效（交互预览开时）')}
      {T('round', '建议圆角', 'spec/02 §8 建议值，非实测')}
      {T('compose', '叠加 Top 层', 'KeyboardMouseBattleUi 同屏叠加 KeyboardMouseTopBattleUI（通知条/长按环）')}
      <button onClick={() => st.fit()} title="Ctrl+0">适应窗口</button>
      {extra.length > 0 && (
        <div className="lchips">
          {extra.map((l) => (
            <span key={l.key} className={'lchip r-' + l.role}>
              {l.role === 'compose' ? '叠加' : l.role === 'modal' ? '弹窗' : l.role === 'tab' ? 'Tab' : '插入'} · {(l.label || '').replace(/^(KeyboardMouse|Touch)/, '')}
              {l.role !== 'compose' && <i onClick={() => st.removeLayer(l.key)}>×</i>}
            </span>
          ))}
        </div>
      )}
    </div>
  );
}

function Toasts() {
  const toasts = useWB((s) => s.toasts);
  return <div className="toasts">{toasts.map((t) => <div key={t.id} className={'toast ' + t.tone}>{t.text}</div>)}</div>;
}

function LeftPanel() {
  const [tab, setTab] = useState<'pages' | 'layers'>('layers');
  const [q, setQ] = useState('');
  const searchRef = useRef<HTMLInputElement>(null);
  useEffect(() => {
    const h = (e: KeyboardEvent) => {
      if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'f') { e.preventDefault(); searchRef.current?.focus(); searchRef.current?.select(); }
    };
    window.addEventListener('keydown', h);
    return () => window.removeEventListener('keydown', h);
  }, []);
  return (
    <aside className="left">
      <div className="ltop">
        <div className="seg full">
          <button className={tab === 'pages' ? 'on' : ''} onClick={() => setTab('pages')}>页面</button>
          <button className={tab === 'layers' ? 'on' : ''} onClick={() => setTab('layers')}>图层</button>
        </div>
        <div className="search">
          <input ref={searchRef} value={q} placeholder={tab === 'pages' ? '搜索 408 个 UI 根…  Ctrl+F' : '搜索节点名 / 组件 / 文本…  Ctrl+F'}
            onChange={(e) => setQ(e.target.value)} onKeyDown={(e) => { if (e.key === 'Escape') { setQ(''); (e.target as HTMLElement).blur(); } e.stopPropagation(); }} />
          {q && <i onClick={() => setQ('')}>×</i>}
        </div>
      </div>
      {tab === 'pages' ? <PageList q={q} /> : <LayerTree q={q} />}
    </aside>
  );
}

function useHotkeys() {
  useEffect(() => {
    const h = (e: KeyboardEvent) => {
      if ((e.target as HTMLElement)?.closest?.('input,textarea,select,[contenteditable]')) return;
      const st = useWB.getState();
      if ((e.ctrlKey || e.metaKey) && e.key === '0') { e.preventDefault(); st.fit(); return; }
      if ((e.ctrlKey || e.metaKey) && (e.key === '=' || e.key === '+')) { e.preventDefault(); st.setZoomPan(st.zoom * 1.25, st.panX, st.panY); return; }
      if (e.key === 'Escape') {
        if (st.ctxMenu) { st.setCtx(null); return; }
        if (st.closeTop('Esc 关闭')) return;
        if (st.sel) { st.setSel(null); return; }
        return;
      }
      if (e.key === 'ArrowUp' || e.key === 'ArrowDown' || e.key === 'ArrowLeft' || e.key === 'ArrowRight') {
        const sel = st.sel;
        if (!sel) return;
        const l = st.layers.find((x) => x.key === sel.layer);
        const m = l && getModel(l.treeId);
        if (!m) return;
        e.preventDefault();
        const n = m.nodes[sel.uid];
        const visible = (u: number) => st.opts.showHidden || m.nodes[u].activeInHier;
        let next = -1;
        if (e.key === 'ArrowDown') { for (let u = sel.uid + 1; u <= l!.rootUid + m.nodes[l!.rootUid].descendants; u++) if (visible(u)) { next = u; break; } }
        else if (e.key === 'ArrowUp') { for (let u = sel.uid - 1; u >= l!.rootUid; u--) if (visible(u)) { next = u; break; } }
        else if (e.key === 'ArrowLeft') next = n.uid > l!.rootUid ? n.parent : -1;
        else if (e.key === 'ArrowRight') next = n.children.find(visible) ?? -1;
        if (next >= 0) st.setSel({ layer: sel.layer, uid: next });
        return;
      }
      if (e.key === 'Backspace' && st.history.length) { st.back(); return; }
      if (e.key.toLowerCase() === 'i' && !e.ctrlKey) st.setInteractive(!st.interactive);
      if (e.key.toLowerCase() === 'h' && !e.ctrlKey) st.setOpt('showHidden', !st.opts.showHidden);
    };
    window.addEventListener('keydown', h);
    return () => window.removeEventListener('keydown', h);
  }, []);
}

export function App() {
  const ready = useWB((s) => s.ready);
  const error = useWB((s) => s.error);
  const view = useWB((s) => s.view);
  const drawer = useWB((s) => s.drawer);
  useHotkeys();

  useEffect(() => {
    (async () => {
      try {
        const t0 = performance.now();
        const idx = await loadIndex();
        await loadStats();
        const q = new URLSearchParams(location.search).get('page');
        const start = idx.trees.find((t) => t.name === q) || idx.trees.find((t) => t.name === 'KeyboardMouseBattleUi') || idx.trees[0];
        await useWB.getState().setPage(start.id);
        useWB.setState({ ready: true });
        console.info(`[workbench] boot ${Math.round(performance.now() - t0)}ms · ${idx.totals.nodes} nodes / ${idx.totals.trees} roots / ${idx.totals.comps} comps`);
      } catch (e) {
        useWB.setState({ error: String((e as Error).message || e) });
      }
    })();
  }, []);

  if (error) return <div className="boot"><div className="boot-card"><b className="err">加载失败</b><span>{error}</span><code>cd ui_audit/workbench && npm run split</code></div></div>;
  if (!ready || !getIndex()) return <div className="boot"><div className="boot-card"><b>ROB RUN · UI 工作台</b><span>载入 408 个 UI 根索引…</span></div></div>;

  return (
    <div className={'app' + (drawer ? ' drawer-open' : '')}>
      <TopBar />
      <main className="main">
        <LeftPanel />
        <section className="center">
          {view === 'canvas' && <><CanvasToolbar /><Canvas /></>}
          {view === 'map' && <PageMap />}
          {view === 'tokens' && <TokensView />}
        </section>
        <aside className="right"><Inspector /></aside>
      </main>
      <LibraryDrawer />
      <ContextMenu />
      <Toasts />
    </div>
  );
}
