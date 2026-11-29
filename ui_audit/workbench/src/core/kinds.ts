/* 组件类 → 语义（图层色）与交互类型。正则照抄规格 §3 与 §4.3。 */

export type Kind = 'btn' | 'txt' | 'img' | 'panel' | 'dlg' | 'misc';
export type IxKind =
  | 'hold' | 'toggle' | 'slider' | 'input' | 'dropdown' | 'scroll'
  | 'marker' | 'notify' | 'vignette' | 'bar' | 'button' | 'modal';
export type AnimKind = 'rotate' | 'fade' | 'pulse' | null;

const BTN = /Button|PointerButton|ClickButton|HoldPointer|OnScreen|Toggle|Composite/;
const TXT = /Text|Label|LocalizeString/;
const IMG = /Image|Sprite|Icon|Graphic/;
const PANEL = /Layout|CanvasGroup|Mask|Fitter|State/;
const DLG = /Dialog|Popup|Tooltip|Screen$/;

export function kindOf(name: string, comps: string[]): Kind {
  const c = comps.join(' ');
  if (DLG.test(name)) return 'dlg';
  if (BTN.test(c)) return 'btn';
  if (TXT.test(c)) return 'txt';
  if (IMG.test(c)) return 'img';
  if (PANEL.test(c)) return 'panel';
  return 'misc';
}

const has = (comps: string[], re: RegExp) => comps.some((c) => re.test(c));

export const IX_RULES: { kind: IxKind; re: RegExp; label: string }[] = [
  { kind: 'modal', re: /^ModalDialogView$/, label: '模态弹窗' },
  { kind: 'hold', re: /^(HoldPointerButtonView|HoldPointerButtonProgressUpdater|GlobalInputHoldView|InputHoldView)$/, label: '长按' },
  { kind: 'toggle', re: /^(Toggle|ToggleStateView)$/, label: '开关' },
  { kind: 'slider', re: /^(Slider|SliderView|RtpcSoundSliderView)$/, label: '滑条' },
  { kind: 'input', re: /^(InputFieldView|InputFieldWithErrorView|InputFieldCultureCurrencyView|TMP_InputField)$/, label: '输入框' },
  { kind: 'dropdown', re: /^(DropdownView|TMP_Dropdown)$/, label: '下拉' },
  { kind: 'scroll', re: /^ScrollRect$/, label: '滚动区' },
  { kind: 'marker', re: /^(TargetHintMarkerView|SoundMarkerView|CompassMarkerView|ScreamMarkerView|GrenadeMarkerView|SpectatorMarkerView|TimerMarker3DView)$/, label: '世界标记' },
  { kind: 'notify', re: /^GlobalNotificationView$/, label: '顶部通知条' },
  { kind: 'vignette', re: /^VignetteView$/, label: '受伤暗角' },
  { kind: 'bar', re: /^(BarView|SlicedFilledImage)$/, label: '进度条' },
  { kind: 'button', re: /^(PointerButtonView|ClickButtonView|CompositeButtonView|ChosenCompositeButtonView|ButtonView|Button|OnScreenButton)$|ButtonView$/, label: '按钮' },
];
export const IX_LABEL: Record<IxKind, string> = Object.fromEntries(IX_RULES.map((r) => [r.kind, r.label])) as Record<IxKind, string>;

export function ixOf(name: string, comps: string[], w: number, h: number): IxKind | null {
  for (const r of IX_RULES) if (has(comps, r.re)) return r.kind;
  // 进度条命名启发式：名为 ProgressBar 且横向细条
  if (/^ProgressBar$/.test(name) && w > h * 3 && h > 0) return 'bar';
  return null;
}

export function animOf(comps: string[]): AnimKind {
  if (has(comps, /^RotateTweenAnimation$/)) return 'rotate';
  if (has(comps, /^(AlphaCanvasGroupTweenAnimation|AlphaTextTweenAnimation)$/)) return 'fade';
  if (has(comps, /^(Animator|TweenGroup)$/)) return 'pulse';
  return null;
}

export const STATE_RE = /^(StateGroup|StateGameObject|StateGameObjectMultiple|StateGraphicColor|StateImage|StateRectTransform|StateTextMeshProColor|StateLayoutElement)$/;
export const hasState = (comps: string[]) => has(comps, STATE_RE);
export const hasPalette = (comps: string[]) => comps.includes('GraphicsPalette');
export const hasBlur = (comps: string[]) => comps.includes('UIBlurReceiver');
export const hasMask = (comps: string[]) => has(comps, /^(RectMask2D|Mask)$/);

export const KIND_LABEL: Record<Kind, string> = {
  btn: '按钮', txt: '文本', img: '图形', panel: '容器', dlg: '弹窗', misc: '其它',
};
