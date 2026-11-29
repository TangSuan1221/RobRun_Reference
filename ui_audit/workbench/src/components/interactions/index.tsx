/* 交互分发：按 §4.3 组件语义挑选覆盖层 */
import type { IxProps } from './types.ts';
import { ButtonIx, HoldIx } from './Button.tsx';
import { ToggleIx } from './Toggle.tsx';
import { SliderIx } from './Slider.tsx';
import { TextFieldIx } from './TextField.tsx';
import { DropdownIx } from './Dropdown.tsx';
import { ScrollAreaIx } from './ScrollArea.tsx';
import { MarkerIx } from './Marker.tsx';
import { NotifyIx, VignetteIx } from './Modal.tsx';
import { useWB } from '../../store/useWorkbench.ts';

function BlurCloseIx({ n, lk }: IxProps) {
  return (
    <div className="ixo" style={{ pointerEvents: 'auto' }} title="UIBlurReceiver：点遮罩关闭"
      onClick={(e) => {
        e.stopPropagation();
        const st = useWB.getState();
        st.logEvent(`${n.raw.name}（UIBlurReceiver）→ 点遮罩关闭`, '遮罩');
        if (!st.closeTop('点遮罩关闭')) { st.setSel({ layer: lk, uid: n.uid }); st.toast('遮罩点击：当前不是弹窗层，无可关闭', 'info'); }
      }} />
  );
}

export function IxOverlay(p: IxProps) {
  const { n } = p;
  if (n.blur && (n.kind === 'btn' || n.ix === 'button')) return <BlurCloseIx {...p} />;
  switch (n.ix) {
    case 'hold': return <HoldIx {...p} />;
    case 'toggle': return <ToggleIx {...p} />;
    case 'slider':
    case 'bar': return <SliderIx {...p} />;
    case 'input': return <TextFieldIx {...p} />;
    case 'dropdown': return <DropdownIx {...p} />;
    case 'scroll': return <ScrollAreaIx {...p} />;
    case 'marker': return <MarkerIx {...p} />;
    case 'notify': return <NotifyIx {...p} />;
    case 'vignette': return <VignetteIx {...p} />;
    case 'button': return <ButtonIx {...p} />;
    default:
      return <ButtonIx {...p} />; // kind=btn 或仅命名像按钮（Bt*/Button*/*Button）
  }
}
