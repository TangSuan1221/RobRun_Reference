/* Slider / SliderView / RtpcSoundSliderView 以及进度条（BarView / SlicedFilledImage / ProgressBar）：
   可拖拽，填充宽度 = 值。初值数据里没有 → 推定 0.5。 */
import { capture } from './capture.ts';
import { useRef } from 'react';
import type { IxProps } from './types.ts';
import { useWB } from '../../store/useWorkbench.ts';

export function SliderIx({ lk, n, k }: IxProps) {
  const v = useWB((s) => (s.ix[k] as number | undefined) ?? (n.ix === 'bar' ? 0.65 : 0.5));
  const ref = useRef<HTMLDivElement>(null);
  const set = (clientX: number) => {
    const r = ref.current!.getBoundingClientRect();
    const val = Math.max(0, Math.min(1, (clientX - r.left) / (r.width || 1)));
    useWB.getState().setIx(k, val);
  };
  const thumb = n.ix === 'slider';
  return (
    <div
      ref={ref}
      className="ixo"
      style={{ pointerEvents: 'auto', cursor: 'ew-resize' }}
      onPointerDown={(e) => {
        if (e.button !== 0) return;
        e.stopPropagation();
        capture(e);
        useWB.getState().setSel({ layer: lk, uid: n.uid });
        set(e.clientX);
      }}
      onPointerMove={(e) => { if (e.buttons & 1) set(e.clientX); }}
      onPointerUp={() => useWB.getState().logEvent(`${n.raw.name} = ${Math.round(v * 100)}%`, n.ix === 'bar' ? '进度条' : 'Slider')}
      onClick={(e) => e.stopPropagation()}
    >
      <div className="ixo-fill" style={{ width: v * 100 + '%' }} />
      {thumb && <div className="ixo-thumb" style={{ left: v * 100 + '%' }} />}
    </div>
  );
}
