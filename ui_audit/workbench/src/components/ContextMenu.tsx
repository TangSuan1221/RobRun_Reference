/* 节点右键菜单：跳到所在页面 / 复制选择器路径 / 显隐 / 导出 */
import { useEffect } from 'react';
import { useWB, nodeKey } from '../store/useWorkbench.ts';
import { getModel } from '../data/loadTree.ts';
import { selectorPath } from '../core/treeOps.ts';
import { exportJson, exportReact } from '../core/exporters.ts';

export function ContextMenu() {
  const ctx = useWB((s) => s.ctxMenu);
  const layers = useWB((s) => s.layers);
  useEffect(() => {
    if (!ctx) return;
    const close = () => useWB.getState().setCtx(null);
    window.addEventListener('mousedown', close);
    window.addEventListener('blur', close);
    return () => { window.removeEventListener('mousedown', close); window.removeEventListener('blur', close); };
  }, [ctx]);
  if (!ctx) return null;
  const l = layers.find((x) => x.key === ctx.ref.layer);
  const m = l && getModel(l.treeId);
  if (!l || !m) return null;
  const n = m.nodes[ctx.ref.uid];
  const st = useWB.getState();
  const k = nodeKey(l.key, n.uid);
  const items: [string, () => void, string?][] = [
    ['跳到所在页面', () => { void st.setPage(m.meta.id, { select: n.uid }); }, m.meta.name],
    ['复制选择器路径', () => { const p = selectorPath(m, n.uid); void navigator.clipboard?.writeText(p); st.toast('已复制：' + p.slice(-60), 'ok'); }],
    ['复制 pathID', () => { void navigator.clipboard?.writeText(n.raw.id); st.toast('已复制 pathID ' + n.raw.id, 'ok'); }],
    [st.vis[k] === undefined ? (n.raw.active === false ? '强制显示' : '强制隐藏') : '恢复默认显隐', () => st.setVis(k, st.vis[k] === undefined ? n.raw.active === false : null)],
    ['选中父节点', () => n.parent >= 0 && st.setSel({ layer: l.key, uid: n.parent })],
    ['导出子树 JSON', exportJson],
    ['导出子树 React 骨架', exportReact],
  ];
  if (l.role === 'insert' || l.role === 'modal' || l.role === 'tab') items.push(['移除此图层', () => st.removeLayer(l.key), l.label]);
  return (
    <div className="ctx" style={{ left: ctx.x, top: ctx.y }} onMouseDown={(e) => e.stopPropagation()}>
      <div className="ctx-h">{n.raw.name}</div>
      {items.map(([label, fn, sub]) => (
        <div key={label} className="ctx-i" onClick={() => { fn(); st.setCtx(null); }}>
          {label}{sub && <span>{sub}</span>}
        </div>
      ))}
    </div>
  );
}
