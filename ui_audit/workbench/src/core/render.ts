/* 渲染规划（纯函数）：NodeBox 与 scripts/verify.mjs 共用同一份定位逻辑，保证"无头校验"与浏览器口径一致。 */
import type { FlatNode, TreeModel } from './treeOps.ts';

/** 节点在 DOM 中的 left/top/width/height（嵌套绝对定位：子节点相对父 box） */
export function nodeCss(m: TreeModel, uid: number, rootUid: number) {
  const n = m.nodes[uid];
  const pos = uid === rootUid ? { x: n.box.x, y: n.box.y } : n.rel;
  return { left: pos.x, top: pos.y, width: n.box.w, height: n.box.h };
}

/** 判断根是否"满屏页"（≈ 0,0,1920,1080） */
export function isFullscreenRoot(m: TreeModel) {
  const r = m.raw.root.rect;
  return Math.abs(r[0]) < 2 && Math.abs(r[1]) < 2 && Math.abs(r[2] - 1920) < 4 && Math.abs(r[3] - 1080) < 4;
}

/** 画板放置偏移（显示层偏移，不改数据）：非满屏根若可见内容大半落在画板外，则把内容包围盒居中。 */
export function autoPlacement(m: TreeModel, rootUid = 0): { dx: number; dy: number; reason: string } {
  if (rootUid === 0 && isFullscreenRoot(m)) return { dx: 0, dy: 0, reason: '满屏根，原位' };
  let x0 = Infinity, y0 = Infinity, x1 = -Infinity, y1 = -Infinity;
  const stack = [rootUid];
  while (stack.length) {
    const u = stack.pop()!;
    const n = m.nodes[u];
    if (!n.activeInHier) continue;
    if (n.box.w > 0 && n.box.h > 0 && n.box.w < 4000 && n.box.h < 4000) {
      x0 = Math.min(x0, n.box.x); y0 = Math.min(y0, n.box.y);
      x1 = Math.max(x1, n.box.x + n.box.w); y1 = Math.max(y1, n.box.y + n.box.h);
    }
    stack.push(...n.children);
  }
  if (!isFinite(x0)) return { dx: 0, dy: 0, reason: '无可见内容，原位' };
  const ix = Math.max(0, Math.min(1920, x1) - Math.max(0, x0));
  const iy = Math.max(0, Math.min(1080, y1) - Math.max(0, y0));
  const area = (x1 - x0) * (y1 - y0) || 1;
  if ((ix * iy) / area >= 0.6) return { dx: 0, dy: 0, reason: '内容已在画板内，原位' };
  const dx = Math.round(960 - (x0 + x1) / 2);
  const dy = Math.round(540 - (y0 + y1) / 2);
  return { dx, dy, reason: '非满屏根，内容包围盒居中' };
}

/* ---------- 换肤变量：颜色 / 字号都走 CSS 变量，令牌视图改一处即全画布生效 ---------- */
export const colorVar = (hex: string) => '--c-' + hex.slice(1);
export const fontVar = (size: number) => '--fs-' + String(Math.round(size * 100) / 100).replace('.', '_');

/** kit/rr-tokens.css 的色板令牌 → 实测色 */
export const RR_COLOR_TOKENS: [string, string, string][] = [
  ['--rr-ink', '#171514', '墨黑：深底 / 遮罩'],
  ['--rr-surface', '#262525', '面板深灰'],
  ['--rr-surface-2', '#3a3a37', '面板中灰'],
  ['--rr-line', '#4d4c4e', '分隔 / 描边'],
  ['--rr-bone', '#ede9e4', '骨白：面板 / 次级底'],
  ['--rr-white', '#ffffff', '文字主色'],
  ['--rr-dim', '#9a9894', '次级灰'],
  ['--rr-accent', '#c5fb31', '主强调（荧光绿）'],
  ['--rr-accent-2', '#fe1e7c', '次强调（品红）'],
  ['--rr-danger', '#ff4848', '伤害 / 危险'],
  ['--rr-gold', '#ffcb3e', '货币 / 奖励'],
  ['--rr-info', '#00a6ec', '信息'],
  ['--rr-warn', '#ff9635', '警示'],
];
export const RR_FONT_TOKENS = [12, 14, 16, 18, 24, 28, 40, 50];

/** 生成画板作用域的变量映射：命中令牌的颜色/字号指向 --rr-*，其余落到字面值。
    逐色覆盖用 --o-<hex>（令牌视图改单色时写入），优先级：单色覆盖 > 令牌 > 实测值 */
export function skinCss(colors: string[], fonts: number[]) {
  const tok = new Map(RR_COLOR_TOKENS.map(([v, hex]) => [hex, v]));
  const lines: string[] = [];
  for (const hex of colors) {
    const t = tok.get(hex);
    const o = '--o-' + hex.slice(1);
    lines.push(`${colorVar(hex)}:var(${o}, ${t ? `var(${t}, ${hex})` : hex});`);
  }
  for (const f of fonts) {
    const o = '--o' + fontVar(f).slice(1);
    const t = RR_FONT_TOKENS.includes(f) ? `var(--rr-fs-${f}, ${f}px)` : `${f}px`;
    lines.push(`${fontVar(f)}:var(${o}, ${t});`);
  }
  return `.artboard{${lines.join('')}}`;
}
export const colorOverrideVar = (hex: string) => '--o-' + hex.slice(1);
export const fontOverrideVar = (size: number) => '--o' + fontVar(size).slice(1);

/** 白色着色的大面积 Image：精灵未知（§7 缺口），用占位纹理呈现，避免整屏白块 */
export function isSpritePlaceholder(n: FlatNode) {
  if (!n.fill || n.fill.src === 'SlicedFilledImage') return false;
  const c = n.fill.hex;
  const nearWhite = parseInt(c.slice(1, 3), 16) > 225 && parseInt(c.slice(3, 5), 16) > 225 && parseInt(c.slice(5, 7), 16) > 225;
  return nearWhite && n.fill.a > 0.2 && n.box.w * n.box.h > 120000;
}

/** 建议圆角（spec/02 §8，建议值） */
export function suggestedRadius(n: FlatNode) {
  if (n.kind === 'dlg') return 12;
  if (n.kind === 'btn' || n.ix === 'input' || n.ix === 'dropdown') return 6;
  if (n.ix === 'bar' || n.ix === 'slider') return Math.min(n.box.h / 2, 8);
  if (n.box.w <= 64 && n.box.h <= 64) return 4;
  if (n.box.w * n.box.h > 1920 * 1080 * 0.6) return 0;
  return 8;
}
