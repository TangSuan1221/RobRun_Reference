/* 按 §4.4 执行按钮的启发式跳转。永远标注"启发式"，不假装是真实逻辑。 */
import { resolveAction } from '../../core/flowRules.ts';
import type { TreeModel, FlatNode } from '../../core/treeOps.ts';
import { getIndex } from '../../data/loadTree.ts';
import { useWB, nodeKey } from '../../store/useWorkbench.ts';

export function describeAction(m: TreeModel, name: string) {
  const idx = getIndex();
  if (!idx) return null;
  return resolveAction(useWB.getState().flow, name, idx.trees[m.meta.id], idx.trees);
}

function applyTab(m: TreeModel, lk: string, n: FlatNode, word: string) {
  const st = useWB.getState();
  const idx = getIndex()!;
  // 同排兄弟按钮 → 高亮切换
  const parent = n.parent >= 0 ? m.nodes[n.parent] : null;
  if (parent) for (const s of parent.children) st.setNodeState(nodeKey(lk, s), s === n.uid ? 'selected' : 'normal');
  if (word.length >= 3) {
    const dev = /^Touch/.test(m.meta.name) ? /^Touch/ : /^(KeyboardMouse|Keyboard|KeybordMouse)/;
    const stem = m.meta.name.replace(/^(KeyboardMouse|KeybordMouse|Keyboard|Touch)/, '').replace(/Dialog$/, '');
    const root = idx.trees.find((t) => dev.test(t.name) && t.name.includes(word) && /Tab$/.test(t.name) && t.name.includes(stem)) ||
      idx.trees.find((t) => dev.test(t.name) && t.name.toLowerCase().includes(word.toLowerCase()) && /Tab$/.test(t.name));
    if (root) {
      void st.setTab(root.id);
      st.logEvent(`${n.raw.name} → 切换到面板 ${root.name}`, '4');
      st.toast('切换面板 → ' + root.name, 'ok');
      return;
    }
    const w = word.toLowerCase();
    const hit = m.nodes.find((x) => x.uid !== n.uid && x.kind !== 'btn' && x.raw.name.toLowerCase().includes(w) &&
      !(x.uid > n.uid && x.uid <= n.uid + n.descendants));
    if (hit) {
      const p = hit.parent >= 0 ? m.nodes[hit.parent] : null;
      if (p) for (const s of p.children) if (s !== hit.uid && st.vis[nodeKey(lk, s)] === true) st.setVis(nodeKey(lk, s), false);
      st.setVis(nodeKey(lk, hit.uid), true);
      st.logEvent(`${n.raw.name} → 显示页内面板 ${hit.raw.name}`, '4');
      st.toast('切换页内面板 → ' + hit.raw.name, 'ok');
      return;
    }
  }
  st.logEvent(`${n.raw.name} → Tab 高亮（未找到对应面板）`, '4');
  st.toast('Tab 切换（仅高亮，未找到面板）', 'warn');
}

export function runFlow(m: TreeModel, lk: string, n: FlatNode) {
  const st = useWB.getState();
  const a = describeAction(m, n.raw.name);
  if (!a) return;
  const nm = n.raw.name;
  switch (a.type) {
    case 'close':
    case 'submit': {
      const verb = a.type === 'close' ? '关闭' : '提交并关闭';
      st.logEvent(`${nm} → ${verb}`, a.rule);
      if (st.closeTop(verb)) return;
      if (st.layers.some((l) => l.role === 'tab') && lk.startsWith('tab:')) { void st.setTab(null); return; }
      if (st.history.length) { st.toast(verb + ' → 返回上一页', 'info'); st.back(); return; }
      st.toast(verb + '（已是栈底，无可返回）', 'warn');
      return;
    }
    case 'open':
      st.logEvent(`${nm} → 打开 ${a.targetName}`, a.rule);
      st.toast(`打开 ${a.targetName}（规则 ${a.rule}）`, 'ok');
      void st.openModal(a.target);
      return;
    case 'tab':
      applyTab(m, lk, n, a.word);
      return;
    default:
      st.logEvent(`${nm} → 未映射事件`, '6');
      st.toast(`未映射事件：${nm}`, 'warn');
  }
}
