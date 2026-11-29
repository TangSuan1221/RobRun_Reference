/* 顶栏：项目名 · 页面选择器 · 设备切换(KM/Touch) · 缩放% · 模式切换 · 交互预览 · 1:1 校验 · 导出 */
import { useState, useRef, useEffect } from 'react';
import { useWB, type RenderMode } from '../store/useWorkbench.ts';
import { getIndex } from '../data/loadTree.ts';
import { deviceOf } from '../core/flowRules.ts';
import { exportPng, exportJson, exportReact } from '../core/exporters.ts';

function PagePicker() {
  const idx = getIndex()!;
  const pageId = useWB((s) => s.pageId);
  const [open, setOpen] = useState(false);
  const [q, setQ] = useState('');
  const ref = useRef<HTMLDivElement>(null);
  useEffect(() => {
    const h = (e: MouseEvent) => { if (!ref.current?.contains(e.target as Node)) setOpen(false); };
    window.addEventListener('mousedown', h);
    return () => window.removeEventListener('mousedown', h);
  }, []);
  const cur = idx.trees[pageId];
  const list = idx.trees.filter((t) => t.cls === 'P' && (!q || t.name.toLowerCase().includes(q.toLowerCase()))).sort((a, b) => b.nodeCount - a.nodeCount);
  return (
    <div className="picker" ref={ref}>
      <button className="pk-btn" onClick={() => setOpen(!open)} title="页面选择器（46 个页面级）">
        <span className={'cls cls-' + (cur?.cls || 'P')}>{cur?.cls}</span>
        <span className="pk-name">{cur?.name || '—'}</span>
        <span className="chev">▾</span>
      </button>
      {open && (
        <div className="pk-pop">
          <input autoFocus placeholder="筛选 46 个页面级…" value={q} onChange={(e) => setQ(e.target.value)} onKeyDown={(e) => e.stopPropagation()} />
          <div className="pk-list">
            {list.map((t) => (
              <div key={t.id} className={'pk-item' + (t.id === pageId ? ' on' : '')} onClick={() => { void useWB.getState().setPage(t.id); setOpen(false); }}>
                <span className="nm">{t.name}</span><span className="b">{t.bundle.replace(/_.*$/, '')}</span><span className="c">{t.nodeCount}</span>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
}

function Toggle({ on, onClick, children, title, accent }: { on: boolean; onClick: () => void; children: React.ReactNode; title?: string; accent?: string }) {
  return <button className={'tg' + (on ? ' on' : '') + (accent ? ' ' + accent : '')} onClick={onClick} title={title} aria-pressed={on}>{children}</button>;
}

export function TopBar() {
  const idx = getIndex()!;
  const pageId = useWB((s) => s.pageId);
  const zoom = useWB((s) => s.zoom);
  const view = useWB((s) => s.view);
  const opts = useWB((s) => s.opts);
  const interactive = useWB((s) => s.interactive);
  const check = useWB((s) => s.check);
  const checkResult = useWB((s) => s.checkResult);
  const history = useWB((s) => s.history);
  const [exp, setExp] = useState(false);
  const cur = idx.trees[pageId];
  const dev = cur ? deviceOf(cur.name) : null;
  const variant = cur?.variant != null ? idx.trees[cur.variant] : null;
  const st = useWB.getState();
  const T = idx.totals;

  const swapDevice = (want: 'K' | 'T') => {
    if (!variant || dev === want) return;
    void st.setPage(variant.id);
    st.logEvent(`设备切换 ${cur.name} → ${variant.name}`, '5');
  };

  return (
    <header className="topbar">
      <div className="brand"><i className="dot" /><h1>ROB RUN</h1><span className="tag">UI 工作台</span></div>
      <div className="stats" title="运行时从数据聚合">
        <span>节点 <b>{T.nodes.toLocaleString('en-US')}</b></span>
        <span>UI 根 <b>{T.trees}</b></span>
        <span>组件类 <b>{T.comps}</b></span>
      </div>
      <div className="sep" />
      <button className="ib" disabled={!history.length} onClick={() => st.back()} title="返回上一页">←</button>
      <PagePicker />
      <div className="seg dev" title="设备切换：KeyboardMouse* ↔ Touch*（规则 5）">
        <button className={dev === 'K' ? 'on' : ''} disabled={!variant && dev !== 'K'} onClick={() => swapDevice('K')}>KM</button>
        <button className={dev === 'T' ? 'on' : ''} disabled={!variant && dev !== 'T'} onClick={() => swapDevice('T')}>Touch</button>
      </div>
      <div className="seg views">
        <button className={view === 'canvas' ? 'on' : ''} onClick={() => st.setView('canvas')}>画布</button>
        <button className={view === 'map' ? 'on' : ''} onClick={() => st.setView('map')}>页面地图</button>
        <button className={view === 'tokens' ? 'on' : ''} onClick={() => st.setView('tokens')}>令牌</button>
      </div>
      <div className="grow" />
      <div className="seg mode" title="渲染模式">
        {([['fill', '真实色'], ['fill+outline', '色+框'], ['struct', '结构框']] as [RenderMode, string][]).map(([k, l]) => (
          <button key={k} className={opts.mode === k ? 'on' : ''} onClick={() => st.setOpt('mode', k)}>{l}</button>
        ))}
      </div>
      <Toggle on={interactive} onClick={() => { st.setInteractive(!interactive); st.toast(!interactive ? '交互预览：开（组件按真实行为可操作）' : '交互预览：关（设计态）', 'info'); }} accent="ix" title="交互预览总开关（默认关）">
        <i className="led" />交互预览
      </Toggle>
      <Toggle on={check} onClick={() => st.setCheck(!check)} accent={check && checkResult ? (checkResult.pass ? 'pass' : 'fail') : ''} title="1:1 校验：getBoundingClientRect 反算 vs node.rect">
        1:1 校验{check && checkResult ? <b>{checkResult.pass ? ' PASS' : ' FAIL'}</b> : null}
      </Toggle>
      <div className="zoom">
        <button onClick={() => { const z = Math.max(0.05, zoom / 1.25); const m = st.measure; st.setZoomPan(z, m.w / 2 - (m.w / 2 - st.panX) * (z / zoom), m.h / 2 - (m.h / 2 - st.panY) * (z / zoom)); }}>−</button>
        <span onClick={() => st.fit()} title="适应窗口（Ctrl+0）">{Math.round(zoom * 100)}%</span>
        <button onClick={() => { const z = Math.min(4, zoom * 1.25); const m = st.measure; st.setZoomPan(z, m.w / 2 - (m.w / 2 - st.panX) * (z / zoom), m.h / 2 - (m.h / 2 - st.panY) * (z / zoom)); }}>+</button>
        <button onClick={() => { const m = st.measure; st.setZoomPan(1, (m.w - 1920) / 2, (m.h - 1080) / 2); }} title="100%">1:1</button>
      </div>
      <div className="exp">
        <button className="primary" onClick={() => setExp(!exp)}>导出 ▾</button>
        {exp && (
          <div className="exp-pop" onMouseLeave={() => setExp(false)}>
            <div onClick={() => { setExp(false); void exportPng(); }}><b>整页 PNG</b><span>1920×1080 · html2canvas</span></div>
            <div onClick={() => { setExp(false); exportJson(); }}><b>选中子树 JSON</b><span>原始数据，未改写</span></div>
            <div onClick={() => { setExp(false); exportReact(); }}><b>选中子树 React 骨架</b><span>.tsx · 绝对定位</span></div>
          </div>
        )}
      </div>
    </header>
  );
}
