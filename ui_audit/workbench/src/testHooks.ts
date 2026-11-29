/* 测试钩子（仅调试/自测用）：按节点名在指定图层上点击其交互覆盖层，返回点击后的图层栈 */
import { useWB } from './store/useWorkbench.ts';
import { getModel } from './data/loadTree.ts';

function findEl(layerKey: string, name: string): HTMLElement | null {
  const st = useWB.getState();
  const l = st.layers.find((x) => x.key === layerKey) || [...st.layers].reverse().find((x) => x.role === layerKey);
  if (!l) return null;
  const m = getModel(l.treeId)!;
  const host = document.querySelector<HTMLElement>(`[data-layer="${l.key}"]`);
  if (!host) return null;
  for (const n of m.nodes) {
    if (n.raw.name !== name) continue;
    const el = host.querySelector<HTMLElement>(`[data-u="${n.uid}"] > .ixo`);
    if (el) return el;
  }
  return null;
}

(window as any).__rrTest = {
  click(layer: string, name: string) {
    const el = findEl(layer, name);
    if (!el) return { ok: false, why: 'no overlay for ' + name + ' (默认隐藏？)' };
    el.click();
    return { ok: true };
  },
  async hold(layer: string, name: string, ms = 700) {
    const el = findEl(layer, name);
    if (!el) return { ok: false, why: 'no overlay for ' + name };
    el.dispatchEvent(new PointerEvent('pointerdown', { bubbles: true, button: 0, pointerId: 1 }));
    await new Promise((r) => setTimeout(r, ms));
    el.dispatchEvent(new PointerEvent('pointerup', { bubbles: true, pointerId: 1 }));
    return { ok: true };
  },
  layers: () => useWB.getState().layers.map((l) => `${l.role}:${l.label || getModel(l.treeId)?.meta.name}`),
  events: (n = 5) => useWB.getState().events.slice(0, n).map((e) => `[${e.rule}] ${e.text}`),
};
