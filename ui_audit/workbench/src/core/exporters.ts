/* 导出：① 当前页整页 PNG（html2canvas，1920×1080 原尺寸）② 选中子树 JSON ③ 选中子树 React 代码骨架 */
import { useWB } from '../store/useWorkbench.ts';
import { getModel } from '../data/loadTree.ts';
import type { TreeModel } from './treeOps.ts';

function download(name: string, blob: Blob) {
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = name;
  document.body.appendChild(a);
  a.click();
  setTimeout(() => { URL.revokeObjectURL(a.href); a.remove(); }, 1000);
}

/** 在屏外克隆画板（scale=1，无变换），交给 html2canvas */
export async function exportPng(): Promise<{ w: number; h: number; blob: Blob } | null> {
  const st = useWB.getState();
  const board = document.querySelector<HTMLElement>('[data-artboard]');
  if (!board) return null;
  const { default: html2canvas } = await import('html2canvas');
  const host = document.createElement('div');
  host.style.cssText = 'position:fixed;left:-30000px;top:0;width:1920px;height:1080px;overflow:hidden;';
  const clone = board.cloneNode(true) as HTMLElement;
  clone.classList.add('checking', 'clipboard');
  clone.style.position = 'relative';
  clone.querySelectorAll('.ixo, .backdrop').forEach((e) => e.remove());
  host.appendChild(clone);
  // 复制皮肤变量（画板 style + <style> 规则）
  const skin = document.querySelector('.stage style');
  if (skin) host.appendChild(skin.cloneNode(true));
  document.body.appendChild(host);
  try {
    const canvas = await html2canvas(clone, { width: 1920, height: 1080, scale: 1, backgroundColor: '#0b0a0a', logging: false, useCORS: true });
    const blob: Blob = await new Promise((r) => canvas.toBlob((b) => r(b!), 'image/png'));
    const page = getModel(st.pageId)?.meta.name || 'page';
    download(`${page}_1920x1080.png`, blob);
    st.toast(`已导出 PNG ${canvas.width}×${canvas.height}`, canvas.width === 1920 && canvas.height === 1080 ? 'ok' : 'err');
    (window as any).__rrLastPng = { w: canvas.width, h: canvas.height };
    return { w: canvas.width, h: canvas.height, blob };
  } finally {
    host.remove();
  }
}

function selModel(): { m: TreeModel; uid: number } | null {
  const st = useWB.getState();
  const ref = st.sel || { layer: 'page', uid: 0 };
  const l = st.layers.find((x) => x.key === ref.layer);
  const m = l && getModel(l.treeId);
  return m ? { m, uid: ref.uid } : null;
}

export function exportJson() {
  const s = selModel();
  if (!s) return;
  const n = s.m.nodes[s.uid];
  const out = { exportedAt: new Date().toISOString(), tree: s.m.meta.name, bundle: s.m.meta.bundle, rootRect: s.m.raw.root.rect, node: n.raw };
  download(`${n.raw.name.replace(/[^\w-]+/g, '_')}.json`, new Blob([JSON.stringify(out, null, 2)], { type: 'application/json' }));
  useWB.getState().toast(`已导出 JSON（${n.descendants + 1} 节点）`, 'ok');
}

const ident = (s: string) => {
  const t = s.replace(/[^A-Za-z0-9]+/g, ' ').trim().split(' ').map((w) => w[0]?.toUpperCase() + w.slice(1)).join('');
  return /^[A-Za-z]/.test(t) ? t : 'N' + t;
};
const r2 = (v: number) => Math.round(v * 100) / 100;

export function reactSkeleton(m: TreeModel, uid: number): string {
  const root = m.nodes[uid];
  const lines: string[] = [];
  const emit = (u: number, ind: number) => {
    const n = m.nodes[u];
    const p = u === uid ? { x: 0, y: 0 } : n.rel;
    const st: string[] = [`left: ${r2(p.x)}`, `top: ${r2(p.y)}`, `width: ${r2(n.box.w)}`, `height: ${r2(n.box.h)}`];
    if (n.fill && n.fill.a > 0.003) st.push(`background: '${n.fill.hex}${n.fill.a < 1 ? Math.round(n.fill.a * 255).toString(16).padStart(2, '0') : ''}'`);
    if (n.raw.active === false) st.push(`display: 'none'`);
    const pad = '  '.repeat(ind);
    const comps = (n.raw.components || []).filter((c) => c !== 'CanvasRenderer');
    lines.push(`${pad}{/* ${n.raw.name}${comps.length ? ' · ' + comps.join(', ') : ''} */}`);
    const open = `${pad}<div className="rr-${n.kind}" data-name=${JSON.stringify(n.raw.name)} style={{ position: 'absolute', ${st.join(', ')} }}>`;
    const txt = n.text?.s ? `${pad}  <span style={{ fontSize: ${n.text.size}, color: '${n.text.hex}' }}>{${JSON.stringify(n.text.s)}}</span>` : null;
    if (!n.children.length && !txt) { lines.push(open.replace(/>$/, ' />')); return; }
    lines.push(open);
    if (txt) lines.push(txt);
    for (const c of n.children) emit(c, ind + 1);
    lines.push(`${pad}</div>`);
  };
  emit(uid, 2);
  const name = ident(root.raw.name);
  return [
    `// 由 ROB RUN UI 工作台导出的骨架：${m.meta.name} / ${root.raw.name}（${root.descendants + 1} 节点）`,
    `// 坐标为相对父节点的绝对定位（1920×1080 参考分辨率）。颜色为实测值；精灵图缺失（见 KNOWN_GAPS.md）。`,
    `export function ${name}() {`,
    `  return (`,
    ...lines,
    `  );`,
    `}`,
    '',
  ].join('\n');
}

export function exportReact() {
  const s = selModel();
  if (!s) return;
  const n = s.m.nodes[s.uid];
  download(`${ident(n.raw.name)}.tsx`, new Blob([reactSkeleton(s.m, s.uid)], { type: 'text/plain' }));
  useWB.getState().toast(`已导出 React 骨架（${n.descendants + 1} 节点）`, 'ok');
}
