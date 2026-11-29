/* 右栏③：状态机选择器 —— 选中任一 State* 节点，可切 normal/hover/press/disabled/selected，即时反映到画布（整棵子树） */
import { useWB, nodeKey, type NodeState } from '../store/useWorkbench.ts';
import type { FlatNode } from '../core/treeOps.ts';

const STATES: { k: NodeState; label: string }[] = [
  { k: 'normal', label: 'normal' },
  { k: 'hover', label: 'hover' },
  { k: 'press', label: 'press' },
  { k: 'disabled', label: 'disabled' },
  { k: 'selected', label: 'selected' },
];

export function StateSwitch({ lk, n }: { lk: string; n: FlatNode }) {
  const k = nodeKey(lk, n.uid);
  const cur = useWB((s) => s.nodeState[k] || 'normal');
  const comps = (n.raw.components || []).filter((c) => /^State/.test(c));
  const applicable = n.state || n.kind === 'btn' || n.ix === 'toggle';
  if (!applicable) return null;
  return (
    <section className="sec">
      <h4>状态机{n.state ? '' : '（按钮通用态）'}</h4>
      <div className="states">
        {STATES.map((s) => (
          <button key={s.k} className={cur === s.k ? 'on' : ''} data-state={s.k}
            onClick={() => { useWB.getState().setNodeState(k, s.k); useWB.getState().logEvent(`${n.raw.name} → ${s.k}`, '状态机'); }}>
            {s.label}
          </button>
        ))}
      </div>
      {comps.length > 0 && <div className="tags">{comps.map((c, i) => <span key={i} className="pill st">{c}</span>)}</div>}
      <p className="note">数据只记录了 State* 组件的存在，未序列化各态的具体取值；画布用统一视觉（加亮 / 压暗下移 / 灰化 / 强调描边）示意，<b>推定</b>。</p>
    </section>
  );
}
