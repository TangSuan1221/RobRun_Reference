/* InputFieldView / InputFieldWithErrorView / InputFieldCultureCurrencyView：真实 <input>，空值失焦 → 错误态 */
import { useState } from 'react';
import type { IxProps } from './types.ts';
import { useWB } from '../../store/useWorkbench.ts';

export function TextFieldIx({ lk, n, k }: IxProps) {
  const val = useWB((s) => (s.ix[k] as string | undefined) ?? '');
  const [err, setErr] = useState(false);
  const currency = n.raw.components?.includes('InputFieldCultureCurrencyView');
  const fs = Math.max(14, Math.min(28, n.box.h * 0.42));
  return (
    <div className="ixo" style={{ pointerEvents: 'auto' }} onClick={(e) => e.stopPropagation()}>
      <input
        className={'ixo-input' + (err ? ' err' : '')}
        style={{ fontSize: fs }}
        value={val}
        inputMode={currency ? 'decimal' : undefined}
        placeholder={currency ? '0.00' : n.raw.name}
        onFocus={() => { setErr(false); useWB.getState().setSel({ layer: lk, uid: n.uid }); }}
        onPointerDown={(e) => e.stopPropagation()}
        onKeyDown={(e) => e.stopPropagation()}
        onChange={(e) => {
          const v = currency ? e.target.value.replace(/[^\d.,]/g, '') : e.target.value;
          useWB.getState().setIx(k, v);
        }}
        onBlur={() => {
          const empty = !val.trim();
          setErr(empty);
          useWB.getState().logEvent(`${n.raw.name} ${empty ? '空值 → 错误态' : '= ' + val}`, '输入框');
        }}
      />
      {err && <div className="ixo-err">此项不能为空（错误态 · 文案推定）</div>}
    </div>
  );
}
