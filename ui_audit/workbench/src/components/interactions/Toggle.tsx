/* Toggle / ToggleStateView：点击切换 on/off，同步 data-state */
import type { IxProps } from './types.ts';
import { useWB, nodeKey } from '../../store/useWorkbench.ts';

export function ToggleIx({ lk, n, k }: IxProps) {
  const on = useWB((s) => !!s.ix[k]);
  return (
    <div
      className={'ixo ' + (on ? 'ixo-on' : 'ixo-off')}
      data-state={on ? 'on' : 'off'}
      style={{ pointerEvents: 'auto' }}
      onClick={(e) => {
        e.stopPropagation();
        const st = useWB.getState();
        st.setIx(k, !on);
        st.setNodeState(nodeKey(lk, n.uid), !on ? 'selected' : 'normal');
        st.setSel({ layer: lk, uid: n.uid });
        st.logEvent(`${n.raw.name} → ${!on ? 'on' : 'off'}`, 'Toggle');
      }}
    />
  );
}
