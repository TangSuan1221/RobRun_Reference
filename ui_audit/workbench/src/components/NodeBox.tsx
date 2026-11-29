/* 节点渲染：嵌套 DOM 绝对定位（父先于子 = 前序绘制顺序；同级按 children 顺序）。
   定位一律取 core/render.ts 的 nodeCss —— 与 scripts/verify.mjs 同一口径。 */
import { memo, type CSSProperties, type ReactNode } from 'react';
import { isButtonNode, type TreeModel, type FlatNode } from '../core/treeOps.ts';
import { nodeCss, colorVar, fontVar, isSpritePlaceholder, suggestedRadius } from '../core/render.ts';
import { scrollInfo } from '../core/scroll.ts';
import { useWB, nodeKey, type Opts } from '../store/useWorkbench.ts';
import { IxOverlay } from './interactions/index.tsx';

export type RenderCtx = {
  m: TreeModel;
  lk: string;
  rootUid: number;
  vis: Uint8Array;
  opts: Opts;
  interactive: boolean;
  nodeState: Record<string, string>;
  forced: Record<string, boolean>;
  ver: number;
  isClone?: boolean;
};

const stripTags = (s: string) => s.replace(/<[^>]+>/g, '');

function textEl(n: FlatNode, scale: number) {
  const t = n.text!;
  if (!t.s) return null;
  const style: CSSProperties = {
    left: '50%', top: '50%', transform: 'translate(-50%,-50%)', textAlign: 'center',
    fontSize: `calc(var(${fontVar(t.size)}, ${t.size}px) * ${scale})`,
    color: `var(${colorVar(t.hex)}, ${t.hex})`,
    opacity: t.a,
  };
  return <span className="tx" style={style}>{stripTags(t.s)}</span>;
}

type Props = { c: RenderCtx; uid: number; clone?: number };

export const NodeBox = memo(function NodeBox({ c, uid, clone }: Props): ReactNode {
  const { m, lk, opts, interactive } = c;
  const n = m.nodes[uid];
  const k = nodeKey(lk, uid);
  // 滚动：本节点若是某 ScrollRect 的内容节点，订阅其偏移
  const owner = m.scrollOwner.get(uid);
  const scrollOff = useWB((s) => (owner != null && interactive ? ((s.ix[nodeKey(lk, owner)] as number) ?? 0) : 0));
  const markerOff = useWB((s) => (n.ix === 'marker' && interactive ? (s.ix[k] as { x: number; y: number } | undefined) : undefined));
  const vigOn = useWB((s) => (n.ix === 'vignette' && interactive ? (s.ix[k] as number) ?? 0 : 0));

  const css = nodeCss(m, uid, c.rootUid);
  const visible = c.vis[uid] === 1;
  const rawHidden = n.raw.active === false;
  const st = c.nodeState[k];
  const style: Record<string, string | number> = { left: css.left, top: css.top, width: css.width, height: css.height };
  let cls = 'nb';
  if (!visible) cls += ' hid';
  else if ((rawHidden || !n.activeInHier) && opts.showHidden && c.forced[k] !== true) cls += ' hid-show';
  if (opts.mode !== 'fill') cls += ' o k-' + n.kind;
  if (opts.mode !== 'struct') {
    if (n.fill && n.fill.a > 0.003) {
      if (isSpritePlaceholder(n)) { cls += ' ph'; style['--f'] = n.fill.hex; }
      else {
        cls += ' f';
        style['--f'] = `var(${colorVar(n.fill.hex)}, ${n.fill.hex})`;
        style['--fa'] = n.fill.a * (n.kind === 'img' || n.fill.src !== 'Image' ? opts.imgOpacity : 1);
      }
    }
  }
  if (opts.round && (n.fill || n.kind === 'btn')) style.borderRadius = suggestedRadius(n);
  if (opts.clip && n.mask && opts.mode !== 'struct') cls += ' clip';
  if (st && st !== 'normal') cls += ' st-' + st;
  if (interactive && opts.anim && n.anim) cls += ' an-' + n.anim;
  const clickable = !!n.ix || isButtonNode(n);
  if (interactive && clickable) cls += n.ix === 'hold' ? ' ix-hold' : ' ixb';

  const tf: string[] = [];
  if (scrollOff) {
    const info = scrollInfo(m, owner!);
    if (info) tf.push(info.dir === 'v' ? `translateY(${-scrollOff * info.sign}px)` : `translateX(${-scrollOff * info.sign}px)`);
  }
  if (markerOff) tf.push(`translate(${markerOff.x}px, ${markerOff.y}px)`);
  if (clone) {
    const info = scrollInfo(m, m.scrollOwner.get(n.parent)!);
    if (info) tf.push(info.dir === 'v' ? `translateY(${info.pitch * info.sign * clone}px)` : `translateX(${info.pitch * info.sign * clone}px)`);
  }
  if (tf.length) style.transform = tf.join(' ');

  const kids: ReactNode[] = [];
  for (const ch of n.children) kids.push(<NodeBox key={ch} c={c} uid={ch} />);
  // 滚动区补足假数据：克隆同构子节点（只在交互预览中出现，设计态保持"一个不多一个不少"）
  if (owner != null && interactive && visible) {
    const info = scrollInfo(m, owner);
    if (info && info.clones > 0 && info.template >= 0) {
      for (let i = 1; i <= info.clones; i++) kids.push(<CloneBox key={'clone' + i} c={c} uid={info.template} i={i} />);
    }
  }

  return (
    <div className={cls} style={style as CSSProperties} data-u={c.isClone ? undefined : uid} data-clone={clone || undefined}>
      {n.text && opts.mode !== 'struct' ? textEl(n, opts.textScale) : null}
      {kids}
      {n.ix === 'vignette' && interactive && vigOn > 0 ? <IxOverlay m={m} lk={lk} n={n} k={k} /> : null}
      {interactive && visible && !c.isClone && clickable && n.ix !== 'vignette' ? <IxOverlay m={m} lk={lk} n={n} k={k} /> : null}
    </div>
  );
});

/** 克隆子树：只读复用原节点外观，不带 data-u（不进入 1:1 校验） */
const CloneBox = memo(function CloneBox({ c, uid, i }: { c: RenderCtx; uid: number; i: number }): ReactNode {
  return <NodeBox c={{ ...c, interactive: false, isClone: true }} uid={uid} clone={i} />;
});
