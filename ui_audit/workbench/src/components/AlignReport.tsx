/* 右栏：1:1 校验汇总 + 批量校验（46 个页面级） */
import { useWB } from '../store/useWorkbench.ts';
import { getIndex, getModel } from '../data/loadTree.ts';

export async function runBatch(ids: number[]) {
  const st = useWB.getState();
  const start = st.pageId;
  const results: any[] = [];
  st.setBatch({ running: true, done: 0, total: ids.length, results });
  for (const id of ids) {
    await useWB.getState().setPage(id, { keepHistory: true });
    await new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(r)));
    const r = await (window as any).__rrRunCheck();
    if (r) results.push({ ...r, bad: r.bad.slice(0, 5) });
    useWB.getState().setBatch({ running: true, done: results.length, total: ids.length, results: [...results] });
  }
  useWB.getState().setBatch({ running: false, done: results.length, total: ids.length, results });
  await useWB.getState().setPage(start, { keepHistory: true });
  return results;
}
(window as any).__rrRunBatch = runBatch;

export function AlignReport() {
  const check = useWB((s) => s.check);
  const r = useWB((s) => s.checkResult);
  const batch = useWB((s) => s.batch);
  const perf = useWB((s) => s.perf);
  const idx = getIndex();
  if (!check && !batch) return null;
  const pass = batch && !batch.running ? batch.results.filter((x) => x.pass).length : 0;
  return (
    <section className="sec align">
      <h4>1:1 校验</h4>
      {r ? (
        <div className={'verdict ' + (r.pass ? 'pass' : 'fail')} data-testid="align-verdict">
          <div className="v-line">
            总节点 <b>{r.total}</b> · 已渲染 <b>{r.rendered}</b> · 最大偏差 <b>{r.maxDev.toFixed(2)}px</b> · 超差(&gt;0.5px) <b>{r.over}</b> · 状态 <b className="st">{r.pass ? 'PASS' : 'FAIL'}</b>
          </div>
          <div className="v-sub">{r.name} · 测量 {r.ms.toFixed(0)}ms · getBoundingClientRect ÷ zoom → 1920 坐标，对比 §3 公式</div>
          {!r.pass && r.bad.slice(0, 8).map((b) => {
            const m = getModel(r.treeId);
            return (
              <div key={b.uid} className="badrow" onClick={() => useWB.getState().setSel({ layer: 'page', uid: b.uid })}>
                {m?.nodes[b.uid].raw.name} <span>{isFinite(b.dev) ? b.dev.toFixed(2) + 'px' : '未渲染'}</span>
              </div>
            );
          })}
        </div>
      ) : <div className="empty">测量中…</div>}
      <div className="row-btns">
        <button disabled={!!batch?.running} onClick={() => void runBatch(idx!.trees.filter((t) => t.cls === 'P').map((t) => t.id))}>批量校验 46 个页面级</button>
        <button disabled={!!batch?.running} onClick={() => void runBatch(idx!.trees.map((t) => t.id))}>全部 408 根</button>
      </div>
      {batch && (
        <div className="batch">
          <div className="v-line">
            {batch.running ? <>进行中 {batch.done}/{batch.total}…</> : <>完成 {batch.total} 页 · PASS <b>{pass}</b> · FAIL <b>{batch.total - pass}</b> · 最大偏差 <b>{Math.max(0, ...batch.results.map((x) => x.maxDev)).toFixed(3)}px</b> · 节点 {batch.results.reduce((a, x) => a + x.rendered, 0)}/{batch.results.reduce((a, x) => a + x.total, 0)}</>}
          </div>
          <div className="bars">
            {batch.results.map((x) => (
              <i key={x.treeId} className={x.pass ? 'p' : 'f'} title={`${x.name} · ${x.total} 节点 · max ${x.maxDev.toFixed(3)}px`} onClick={() => void useWB.getState().setPage(x.treeId)} />
            ))}
          </div>
        </div>
      )}
      <div className="v-sub">性能：切换页面 {perf.switchMs.toFixed(0)}ms · 首绘 {perf.paintMs.toFixed(0)}ms</div>
    </section>
  );
}
