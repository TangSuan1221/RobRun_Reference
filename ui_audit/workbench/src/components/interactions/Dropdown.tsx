/* DropdownView / TMP_Dropdown：点击展开浮层。选项取子树中的真实文本；不足时标"推定" */
import { useMemo } from 'react';
import type { IxProps } from './types.ts';
import { useWB } from '../../store/useWorkbench.ts';

export function DropdownIx({ m, lk, n, k }: IxProps) {
  const st = useWB((s) => (s.ix[k] as { open: boolean; v: number } | undefined) ?? { open: false, v: 0 });
  const opts = useMemo(() => {
    const out: string[] = [];
    for (let u = n.uid + 1; u <= n.uid + n.descendants; u++) {
      const t = m.nodes[u].text?.s?.replace(/<[^>]+>/g, '').trim();
      if (t && !out.includes(t)) out.push(t);
    }
    return out;
  }, [m, n]);
  const list = opts.length >= 2 ? opts : [...opts, '选项 A', '选项 B', '选项 C'].slice(0, Math.max(3, opts.length));
  const guessed = opts.length < 2;
  return (
    <div
      className="ixo"
      style={{ pointerEvents: 'auto', cursor: 'pointer' }}
      onClick={(e) => {
        e.stopPropagation();
        useWB.getState().setSel({ layer: lk, uid: n.uid });
        useWB.getState().setIx(k, { ...st, open: !st.open });
      }}
    >
      {st.v > 0 || !opts.length ? <div className="ixo-val" style={{ background: '#171514', padding: '0 6px' }}>{list[st.v]}</div> : null}
      {st.open && (
        <div className="ixo-dd" onClick={(e) => e.stopPropagation()}>
          {list.map((o, i) => (
            <div
              key={i}
              className={i === st.v ? 'on' : ''}
              onClick={() => {
                useWB.getState().setIx(k, { open: false, v: i });
                useWB.getState().logEvent(`${n.raw.name} 选中「${o}」`, '下拉');
              }}
            >
              {o}
            </div>
          ))}
          {guessed && <div className="est">选项文本数据缺失，后几项为推定占位</div>}
        </div>
      )}
    </div>
  );
}
