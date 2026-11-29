/* 左栏①：页面列表（408 根，按 P/D/C 三类 + 包分组，可搜索） */
import { useMemo, useState } from 'react';
import { useWB } from '../store/useWorkbench.ts';
import { getIndex } from '../data/loadTree.ts';
import type { PageClass } from '../data/types.ts';

const CLS_LABEL: Record<PageClass, string> = { P: '页面级', D: '弹窗级', C: '组件级' };

export function PageList({ q }: { q: string }) {
  const idx = getIndex()!;
  const pageId = useWB((s) => s.pageId);
  const [cls, setCls] = useState<PageClass | 'all'>('P');
  const [sort, setSort] = useState<'size' | 'name'>('size');
  const list = useMemo(() => {
    const s = q.trim().toLowerCase();
    return idx.trees
      .filter((t) => (cls === 'all' || t.cls === cls) && (!s || t.name.toLowerCase().includes(s) || t.bundle.includes(s)))
      .sort((a, b) => (sort === 'size' ? b.nodeCount - a.nodeCount : a.name.localeCompare(b.name)));
  }, [q, cls, sort, idx]);
  const counts = idx.totals;
  return (
    <div className="pagelist">
      <div className="seg">
        {(['P', 'D', 'C', 'all'] as const).map((c) => (
          <button key={c} className={cls === c ? 'on' : ''} onClick={() => setCls(c)} title={c === 'all' ? '全部 408 根' : CLS_LABEL[c]}>
            {c === 'all' ? '全部' : c}<b>{c === 'all' ? counts.trees : counts[c]}</b>
          </button>
        ))}
        <button className="sort" onClick={() => setSort(sort === 'size' ? 'name' : 'size')} title="排序">{sort === 'size' ? '节点↓' : 'A–Z'}</button>
      </div>
      <div className="plist" role="listbox">
        {list.map((t) => (
          <div key={t.id} role="option" aria-selected={t.id === pageId} className={'pitem' + (t.id === pageId ? ' sel' : '')}
            onClick={() => void useWB.getState().setPage(t.id)} title={`${t.name}\n${t.bundle}\n${t.nodeCount} 节点 · ${CLS_LABEL[t.cls]}`}>
            <span className={'cls cls-' + t.cls}>{t.cls}</span>
            <span className="nm">{t.name}</span>
            {t.variant != null && <span className="dev" title="存在 KM/Touch 变体">{/^Touch/.test(t.name) ? 'T' : 'K'}</span>}
            <span className="cnt">{t.nodeCount}</span>
          </div>
        ))}
        {!list.length && <div className="empty">无匹配根节点</div>}
      </div>
    </div>
  );
}
