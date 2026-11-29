/* 令牌视图：76 档字号 + 62 色实测，改 --rr-* 变量即时换肤（画布全部颜色/字号都经由 CSS 变量） */
import { useMemo, useState } from 'react';
import { useWB } from '../store/useWorkbench.ts';
import { getStats } from '../data/loadTree.ts';
import { RR_COLOR_TOKENS, RR_FONT_TOKENS, colorOverrideVar as colorVar, fontOverrideVar as fontVar } from '../core/render.ts';

const PRESETS: { name: string; v: Record<string, string> }[] = [
  { name: '原作', v: {} },
  { name: '霓虹品红', v: { '--rr-accent': '#ff2bd6', '--rr-accent-2': '#2bf0ff', '--rr-bone': '#f4e9ff', '--rr-ink': '#120a1c' } },
  { name: '冷钢蓝', v: { '--rr-accent': '#5ab8ff', '--rr-accent-2': '#ffb02e', '--rr-bone': '#dfe8ef', '--rr-ink': '#0d141a', '--rr-surface': '#1c2630' } },
  { name: '琥珀警戒', v: { '--rr-accent': '#ffb000', '--rr-accent-2': '#ff4d00', '--rr-bone': '#fff1d6', '--rr-danger': '#ff2020' } },
];

export function TokensView() {
  const stats = getStats()!;
  const skin = useWB((s) => s.skin);
  const [tab, setTab] = useState<'color' | 'font'>('color');
  const fsum = useMemo(() => stats.fonts.reduce((a, f) => a + f[1], 0), [stats]);
  const csum = useMemo(() => stats.colors.reduce((a, c) => a + c.n, 0), [stats]);
  const tokHex = new Map(RR_COLOR_TOKENS.map(([v, h]) => [h, v]));
  const set = (k: string, v: string | null) => useWB.getState().setSkin(k, v);

  return (
    <div className="tokens">
      <div className="tk-side">
        <h3>换肤令牌 <span className="est">kit/rr-tokens.css</span></h3>
        <p className="note">画布上每个颜色 / 字号都映射成 CSS 变量；实测色命中下列令牌时指向 <code>--rr-*</code>，改这里即全画布换肤。只作用于画板，工作台外壳不变。</p>
        <div className="presets">
          {PRESETS.map((p) => (
            <button key={p.name} onClick={() => { useWB.getState().resetSkin(); Object.entries(p.v).forEach(([k, v]) => set(k, v)); }}>{p.name}</button>
          ))}
        </div>
        {RR_COLOR_TOKENS.map(([v, hex, label]) => {
          const cur = skin[v] || hex;
          const uses = stats.colors.find((c) => c.hex === hex)?.n || 0;
          return (
            <div key={v} className={'tk-row' + (skin[v] ? ' mod' : '')}>
              <input type="color" value={cur} onChange={(e) => set(v, e.target.value)} />
              <div className="tk-n"><code>{v}</code><span>{label} · {uses} 处</span></div>
              <code className="tk-v">{cur}</code>
              {skin[v] && <button onClick={() => set(v, null)} title="还原">↺</button>}
            </div>
          );
        })}
        <h3>字号令牌</h3>
        {RR_FONT_TOKENS.map((f) => {
          const k = '--rr-fs-' + f;
          const cur = parseFloat(skin[k] || f + 'px');
          return (
            <div key={k} className={'tk-row' + (skin[k] ? ' mod' : '')}>
              <input type="range" min={Math.round(f * 0.5)} max={Math.round(f * 1.8)} value={cur} onChange={(e) => set(k, e.target.value + 'px')} />
              <div className="tk-n"><code>{k}</code><span>{stats.fonts.find((x) => x[0] === f)?.[1] || 0} 处</span></div>
              <code className="tk-v">{cur}px</code>
              {skin[k] && <button onClick={() => set(k, null)}>↺</button>}
            </div>
          );
        })}
        <button className="reset" onClick={() => useWB.getState().resetSkin()}>全部还原</button>
      </div>
      <div className="tk-main">
        <div className="seg">
          <button className={tab === 'color' ? 'on' : ''} onClick={() => setTab('color')}>色彩阶 · {stats.colors.length} 色</button>
          <button className={tab === 'font' ? 'on' : ''} onClick={() => setTab('font')}>字号阶 · {stats.fonts.length} 档</button>
          <button onClick={() => useWB.getState().setView('canvas')}>← 回画布看换肤效果</button>
        </div>
        {tab === 'color' ? (
          <div className="swatches">
            {stats.colors.map((c) => {
              const tk = tokHex.get(c.hex);
              const ov = skin[colorVar(c.hex)];
              return (
                <div key={c.hex} className="swc">
                  <label className="swb" style={{ background: ov || (tk && skin[tk]) || c.hex }}>
                    <input type="color" value={ov || (tk && skin[tk]) || c.hex} onChange={(e) => set(colorVar(c.hex), e.target.value)} />
                  </label>
                  <div className="swt">
                    <code>{c.hex}</code>{tk && <span className="tk">{tk}</span>}{ov && <button onClick={() => set(colorVar(c.hex), null)}>↺</button>}
                    <div>{c.n} · {((c.n / csum) * 100).toFixed(2)}% · {c.owner}</div>
                  </div>
                </div>
              );
            })}
          </div>
        ) : (
          <table className="fonts">
            <thead><tr><th className="num">字号</th><th>样例</th><th className="num">实例</th><th className="num">占比</th><th></th><th>覆盖</th></tr></thead>
            <tbody>
              {[...stats.fonts].sort((a, b) => b[1] - a[1]).map(([f, n]) => {
                const k = fontVar(f);
                return (
                  <tr key={f}>
                    <td className="num">{f}px</td>
                    <td><span style={{ fontSize: Math.min(40, Math.max(9, f / 1.6)) }}>Aa 抢劫</span></td>
                    <td className="num">{n}</td>
                    <td className="num">{((n / fsum) * 100).toFixed(1)}%</td>
                    <td><div className="bar"><i style={{ width: Math.min(100, (n / fsum) * 400) + '%' }} /></div></td>
                    <td><input type="number" step={1} value={parseFloat(skin[k] || '') || ''} placeholder={String(f)} onChange={(e) => set(k, e.target.value ? e.target.value + 'px' : null)} /></td>
                  </tr>
                );
              })}
            </tbody>
          </table>
        )}
      </div>
    </div>
  );
}
