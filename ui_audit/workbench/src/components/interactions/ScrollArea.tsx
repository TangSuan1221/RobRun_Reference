/* ScrollRect + RectMask2D：真正可滚动（滚轮由 Canvas 的原生 wheel 监听分发到 data-scroll） */
import type { IxProps } from './types.ts';
import { useWB } from '../../store/useWorkbench.ts';
import { scrollInfo } from '../../core/scroll.ts';

export function ScrollAreaIx({ m, lk, n, k }: IxProps) {
  const off = useWB((s) => (s.ix[k] as number | undefined) ?? 0);
  const info = scrollInfo(m, n.uid);
  if (!info) return <div className="ixo" data-scroll={k} />;
  const size = info.dir === 'v' ? n.box.h : n.box.w;
  const total = size + info.max;
  const thumb = Math.max(24, (size / (total || 1)) * size);
  const pos = info.max ? (off / info.max) * (size - thumb) : 0;
  return (
    <div className="ixo" data-scroll={k} data-scroll-max={info.max} data-scroll-dir={info.dir}
      style={{ pointerEvents: 'auto' }}
      onClick={(e) => { e.stopPropagation(); useWB.getState().setSel({ layer: lk, uid: n.uid }); }}>
      {info.max > 0 && (info.dir === 'v'
        ? <div className="ixo-sbar" style={{ top: pos, height: thumb }} />
        : <div className="ixo-sbar" style={{ left: pos, width: thumb, top: 'auto', bottom: 2, right: 'auto', height: 6 }} />)}
    </div>
  );
}
