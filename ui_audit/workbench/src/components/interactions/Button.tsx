/* 按钮 + 长按按钮（§4.3）
   Button：hover 加亮 / press 下移 1px（CSS :hover/:active 作用于 .nb.ixb）/ disabled 灰化；点击按 §4.4 跳转
   Hold：按住 600ms（推定值，数据里没有）进度 0→100%，到 100% 触发 */
import { capture } from './capture.ts';
import { useEffect, useRef, useState } from 'react';
import type { IxProps } from './types.ts';
import { useWB } from '../../store/useWorkbench.ts';
import { runFlow } from './flow.ts';

export const HOLD_MS = 600; // 推定

export function ButtonIx({ m, lk, n, k }: IxProps) {
  const disabled = useWB((s) => s.nodeState[k] === 'disabled');
  return (
    <div
      className="ixo"
      style={{ pointerEvents: 'auto' }}
      onClick={(e) => {
        e.stopPropagation();
        useWB.getState().setSel({ layer: lk, uid: n.uid });
        if (disabled) { useWB.getState().toast('按钮处于 disabled 态', 'warn'); return; }
        runFlow(m, lk, n);
      }}
    />
  );
}

export function HoldIx({ m, lk, n, k }: IxProps) {
  const [p, setP] = useState(0);
  const [done, setDone] = useState(false);
  const raf = useRef(0);
  const t0 = useRef(0);
  const disabled = useWB((s) => s.nodeState[k] === 'disabled');
  const ring = Math.abs(n.box.w - n.box.h) < 4 && n.box.w >= 40;

  const stop = () => { cancelAnimationFrame(raf.current); raf.current = 0; };
  useEffect(() => stop, []);

  const tick = () => {
    const v = Math.min(1, (performance.now() - t0.current) / HOLD_MS);
    setP(v);
    useWB.getState().setIx(k, v);
    if (v >= 1) {
      stop();
      setDone(true);
      const st = useWB.getState();
      st.logEvent(`${n.raw.name} 长按走满 100% → 触发`, '长按');
      st.toast(`长按完成：${n.raw.name}`, 'ok');
      if (n.kind === 'btn' || n.raw.components?.some((c) => /Button/.test(c))) runFlow(m, lk, n);
      setTimeout(() => { setP(0); setDone(false); useWB.getState().setIx(k, 0); }, 700);
      return;
    }
    raf.current = requestAnimationFrame(tick);
  };

  return (
    <div
      className={'ixo' + (ring ? '' : '')}
      style={{ pointerEvents: 'auto', ['--p' as string]: p }}
      onPointerDown={(e) => {
        if (e.button !== 0) return;
        e.stopPropagation();
        capture(e);
        useWB.getState().setSel({ layer: lk, uid: n.uid });
        if (disabled) return;
        setDone(false);
        t0.current = performance.now();
        stop();
        raf.current = requestAnimationFrame(tick);
      }}
      onPointerUp={() => { if (!done) { stop(); setP(0); useWB.getState().setIx(k, 0); } }}
      onPointerCancel={() => { stop(); setP(0); }}
      onClick={(e) => e.stopPropagation()}
    >
      {ring ? <div className="ixo-ring" /> : <div className="ixo-bar" />}
      {p > 0 && (
        <div className={'ixo-tag' + (done ? '' : ' warn')}>
          {done ? '100% · 触发' : `${Math.round(p * 100)}% · ${HOLD_MS}ms 推定`}
        </div>
      )}
    </div>
  );
}
