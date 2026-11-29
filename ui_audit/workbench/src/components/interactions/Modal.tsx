/* ModalDialogView + UIBlurReceiver：弹窗遮罩，Esc / 点遮罩关闭；
   另含 HUD 专项：顶部通知条（GlobalNotificationView）可出现可消失、受伤暗角（VignetteView）可切换 */
import { useEffect, useMemo } from 'react';
import type { IxProps } from './types.ts';
import { useWB } from '../../store/useWorkbench.ts';

export function Backdrop({ blur }: { blur: boolean }) {
  return (
    <div
      className={'backdrop' + (blur ? ' blur' : '')}
      title="点遮罩关闭（Esc 同效）"
      onPointerDown={(e) => e.stopPropagation()}
      onClick={(e) => { e.stopPropagation(); useWB.getState().closeTop('点遮罩关闭'); }}
    />
  );
}

export function NotifyIx({ m, lk, n, k }: IxProps) {
  const on = useWB((s) => !!(s.ix[k] as any)?.on);
  const seq = useWB((s) => (s.ix[k] as any)?.seq ?? 0);
  const text = useMemo(() => {
    for (let u = n.uid + 1; u <= n.uid + n.descendants; u++) {
      const t = m.nodes[u].text?.s?.replace(/<[^>]+>/g, '').trim();
      if (t) return { s: t, real: true };
    }
    return { s: '全局通知（文案推定）', real: false };
  }, [m, n]);
  useEffect(() => {
    if (!on) return;
    const id = setTimeout(() => useWB.getState().setIx(k, { on: false, seq }), 4200);
    return () => clearTimeout(id);
  }, [on, seq, k]);
  return (
    <div className={'ixo ixo-notify' + (on ? ' on' : '')} style={{ pointerEvents: 'auto', cursor: 'pointer' }}
      title="点击：出现 / 消失（4.2s 自动消失，推定）"
      onClick={(e) => {
        e.stopPropagation();
        const st = useWB.getState();
        st.setSel({ layer: lk, uid: n.uid });
        st.setIx(k, { on: !on, seq: seq + 1 });
        st.logEvent(`${n.raw.name} ${!on ? '出现' : '消失'}`, '通知条');
      }}>
      <div><span><em>●</em>{text.s}</span></div>
    </div>
  );
}

export function VignetteIx({ k }: IxProps) {
  const v = useWB((s) => (s.ix[k] as number | undefined) ?? 0);
  return (
    <div className="ixo-vig" style={{
      opacity: v,
      background: 'radial-gradient(ellipse at center, transparent 42%, rgba(122,24,20,.55) 72%, rgba(122,24,20,.92) 100%)',
    }} />
  );
}
