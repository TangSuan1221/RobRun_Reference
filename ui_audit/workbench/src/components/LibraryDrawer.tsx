/* 底部抽屉：组件库 616 类（运行时聚合 = scripts/lib/aggregate.mjs，照抄 buildComp()）
   搜索 / 按实例数·尺寸排序 / 尺寸筛选 / 点击 → 以真实尺寸插入预览实例（可拖拽、可改状态） */
import { useMemo, useState } from 'react';
import { useWB } from '../store/useWorkbench.ts';
import { getStats, getIndex } from '../data/loadTree.ts';
import { kindOf } from '../core/kinds.ts';
import type { CompStat } from '../data/types.ts';

type SortKey = 'n' | 'w50' | 'h50' | 'area' | 'name';

export function LibraryDrawer() {
  const open = useWB((s) => s.drawer);
  const [q, setQ] = useState('');
  const [sort, setSort] = useState<SortKey>('n');
  const [band, setBand] = useState<'all' | 's' | 'm' | 'l' | 'full'>('all');
  const stats = getStats();
  const total = getIndex()?.totals.comps ?? 0;
  const rows = useMemo(() => {
    if (!stats) return [] as CompStat[];
    const s = q.trim().toLowerCase();
    const inBand = (c: CompStat) => {
      const a = Math.max(c.w50, c.h50);
      return band === 'all' || (band === 's' && a <= 64) || (band === 'm' && a > 64 && a <= 400) ||
        (band === 'l' && a > 400 && a < 1900) || (band === 'full' && a >= 1900);
    };
    return stats.comps
      .filter((c) => (!s || c.name.toLowerCase().includes(s) || c.sample.some((x) => x.toLowerCase().includes(s))) && inBand(c))
      .sort((a, b) => sort === 'name' ? a.name.localeCompare(b.name) : sort === 'area' ? b.w50 * b.h50 - a.w50 * a.h50 : (b[sort] as number) - (a[sort] as number));
  }, [stats, q, sort, band]);
  const max = stats?.comps[0]?.n || 1;

  return (
    <div className={'drawer' + (open ? ' open' : '')}>
      <div className="dr-head" onClick={() => useWB.getState().setDrawer(!open)}>
        <b>组件库</b><span>{total} 类 · 运行时聚合</span>
        {open && (
          <div className="dr-tools" onClick={(e) => e.stopPropagation()}>
            <input placeholder="搜索类名 / 典型节点名…" value={q} onChange={(e) => setQ(e.target.value)} />
            <select value={band} onChange={(e) => setBand(e.target.value as any)} title="按 W/H 中位筛选">
              <option value="all">全部尺寸</option><option value="s">≤ 64px</option><option value="m">64–400px</option>
              <option value="l">400–1900px</option><option value="full">满屏 ≥1900</option>
            </select>
            <select value={sort} onChange={(e) => setSort(e.target.value as SortKey)}>
              <option value="n">按实例数</option><option value="w50">按 W 中位</option><option value="h50">按 H 中位</option>
              <option value="area">按面积</option><option value="name">按名称</option>
            </select>
            <span className="cnt">{rows.length} 项</span>
          </div>
        )}
        <span className="chev">{open ? '▾' : '▴'}</span>
      </div>
      {open && (
        <div className="dr-body">
          <table className="lib">
            <thead><tr><th>组件类</th><th className="num">实例</th><th></th><th className="num">W×H 中位</th><th className="num">W 5–95%</th><th className="num">H 5–95%</th><th>主导锚点</th><th>典型节点名</th><th></th></tr></thead>
            <tbody>
              {rows.slice(0, 400).map((c) => {
                const kd = kindOf('', [c.name]);
                return (
                  <tr key={c.name} onClick={() => c.ref && void useWB.getState().insert(c.ref.treeId, c.ref.uid).then(() => useWB.getState().toast(`插入 ${c.name} 样本：${c.sample[0]}`, 'ok'))}>
                    <td><span className={'dot k-' + kd} /><code>{c.name}</code></td>
                    <td className="num">{c.n.toLocaleString()}</td>
                    <td><div className="bar"><i style={{ width: (c.n / max) * 100 + '%' }} /></div></td>
                    <td className="num">{c.w50}×{c.h50}</td>
                    <td className="num dim">{c.w5}–{c.w95}</td>
                    <td className="num dim">{c.h5}–{c.h95}</td>
                    <td className="dim">{c.anchor} <span className="faint">{c.anchorShare}%</span></td>
                    <td className="dim">{c.sample.slice(0, 3).join('；')}</td>
                    <td><button className="ins" disabled={!c.ref}>插入</button></td>
                  </tr>
                );
              })}
            </tbody>
          </table>
          {rows.length > 400 && <div className="empty">仅显示前 400 项，请搜索缩小范围</div>}
        </div>
      )}
    </div>
  );
}
