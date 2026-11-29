/* 世界空间标记（TargetHint / Sound / Compass / Scream / Grenade / Spectator / TimerMarker3D）：
   画布上自由拖动，位置显示为屏幕%（拖动只是显示层偏移，不写回 rect） */
import { capture } from './capture.ts';
import { useRef } from 'react';
import type { IxProps } from './types.ts';
import { useWB } from '../../store/useWorkbench.ts';

export function MarkerIx({ lk, n, k }: IxProps) {
  const off = useWB((s) => (s.ix[k] as { x: number; y: number } | undefined) ?? { x: 0, y: 0 });
  const zoom = useWB((s) => s.zoom);
  const drag = useRef<{ x: number; y: number; ox: number; oy: number } | null>(null);
  const cx = n.box.x + n.box.w / 2 + off.x, cy = n.box.y + n.box.h / 2 + off.y;
  return (
    <div className="ixo ix-drag" style={{ pointerEvents: 'auto', cursor: 'grab', outline: '2px dashed #ffcb3e', outlineOffset: 2 }}
      onPointerDown={(e) => {
        if (e.button !== 0) return;
        e.stopPropagation();
        capture(e);
        drag.current = { x: e.clientX, y: e.clientY, ox: off.x, oy: off.y };
        useWB.getState().setSel({ layer: lk, uid: n.uid });
      }}
      onPointerMove={(e) => {
        const d = drag.current;
        if (!d) return;
        useWB.getState().setIx(k, { x: d.ox + (e.clientX - d.x) / zoom, y: d.oy + (e.clientY - d.y) / zoom });
      }}
      onPointerUp={() => {
        if (drag.current) useWB.getState().logEvent(`${n.raw.name} 拖到屏幕 ${(cx / 19.2).toFixed(1)}% , ${(cy / 10.8).toFixed(1)}%`, '标记');
        drag.current = null;
      }}
      onClick={(e) => e.stopPropagation()}
    >
      <div className="ixo-marker">{(cx / 19.2).toFixed(1)}% · {(cy / 10.8).toFixed(1)}%</div>
    </div>
  );
}
