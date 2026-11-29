/* 右栏①②④：属性检查器 / 组件信息 / 层级路径面包屑 / 事件映射 */
import { useWB, nodeKey } from '../store/useWorkbench.ts';
import { getModel, getIndex } from '../data/loadTree.ts';
import { findPath, selectorPath, type FlatNode, type TreeModel } from '../core/treeOps.ts';
import { pctOf } from '../core/coords.ts';
import { IX_LABEL, KIND_LABEL, kindOf } from '../core/kinds.ts';
import { StateSwitch } from './StateSwitch.tsx';
import { AlignReport } from './AlignReport.tsx';
import { describeAction } from './interactions/flow.ts';
import { HOLD_MS } from './interactions/Button.tsx';
import { layerOffset } from './Canvas.tsx';

const f1 = (v: number) => (Math.round(v * 100) / 100).toLocaleString('en-US');
const arr = (a?: number[]) => (a ? '[' + a.map((x) => f1(x)).join(', ') + ']' : '—');

function KV({ k, v, mono = true }: { k: string; v: React.ReactNode; mono?: boolean }) {
  return <tr><td>{k}</td><td className={mono ? 'mono' : ''}>{v}</td></tr>;
}

function copy(text: string, what: string) {
  void navigator.clipboard?.writeText(text).then(() => useWB.getState().toast('已复制' + what, 'ok'), () => useWB.getState().toast(text, 'info'));
}

function FlowInfo({ m, n }: { m: TreeModel; n: FlatNode }) {
  const isBtn = n.kind === 'btn' || n.ix === 'button' || n.ix === 'hold';
  if (!isBtn) return null;
  const a = describeAction(m, n.raw.name);
  if (!a) return null;
  const notes = useWB.getState().flow.ruleNotes || {};
  const label =
    a.type === 'open' ? <>打开 <b className="link" onClick={() => void useWB.getState().openModal(a.target)}>{a.targetName}</b></> :
    a.type === 'close' ? '关闭当前弹窗 / 返回上一页' :
    a.type === 'submit' ? '提交并关闭' :
    a.type === 'tab' ? `切换页内面板（${a.word}）` : <span className="warn">未映射事件</span>;
  return (
    <section className="sec">
      <h4>事件映射 <span className="est">启发式</span></h4>
      <table className="kv"><tbody>
        <KV k="点击行为" v={label} mono={false} />
        <KV k="命中规则" v={`规则 ${a.rule}`} />
        {n.ix === 'hold' && <KV k="长按时长" v={<>{HOLD_MS}ms <span className="est">推定</span></>} />}
      </tbody></table>
      <p className="note">{notes[a.rule] || ''}　数据中没有 onClick 绑定，规则写在 <code>mock/flow-rules.json</code>，可人工修正。</p>
    </section>
  );
}

export function Inspector() {
  const sel = useWB((s) => s.sel);
  const layers = useWB((s) => s.layers);
  const ix = useWB((s) => s.ix);
  const events = useWB((s) => s.events);
  const pageId = useWB((s) => s.pageId);
  useWB((s) => s.modelVer);
  const idx = getIndex();
  const layer = sel ? layers.find((l) => l.key === sel.layer) : null;
  const m = layer ? getModel(layer.treeId) : null;
  const n = m && sel ? m.nodes[sel.uid] : null;

  if (!n || !m || !layer) {
    const page = idx && pageId >= 0 ? idx.trees[pageId] : null;
    const pm = page ? getModel(page.id) : null;
    return (
      <div className="inspector">
        <AlignReport />
        {page && pm && (
          <section className="sec">
            <div className="ihead"><div className="iname">{page.name}</div><div className="isub">{page.bundle} · {page.cls} 级 · {page.nodeCount} 节点</div></div>
            <table className="kv"><tbody>
              <KV k="根 rect" v={arr(pm.raw.root.rect)} />
              <KV k="画布" v={pm.raw.canvas.canvasSize.join(' × ')} />
              <KV k="Canvas" v={page.isCanvas ? page.canvasName || '是' : '非 Canvas（prefab 根）'} mono={false} />
              <KV k="renderMode / sorting" v={`${page.renderMode ?? '—'} / ${page.sortingOrder ?? '—'}`} />
              <KV k="画板放置" v={layerOffset(layers.find((l) => l.key === 'page')!).reason} mono={false} />
              <KV k="设备变体" v={page.variant != null ? idx!.trees[page.variant].name : '—'} mono={false} />
            </tbody></table>
            <p className="note">点画布或图层树中的任一节点查看属性。非满屏根的"画板放置"只是显示偏移，<b>rect 原值不改写</b>。</p>
          </section>
        )}
        <EventLog events={events} />
      </div>
    );
  }

  const o = layerOffset(layer);
  const pc = pctOf(m.rr, n.box);
  const path = findPath(m, n.uid);
  const st = n.raw.style || {};
  const k = nodeKey(layer.key, n.uid);

  return (
    <div className="inspector">
      <AlignReport />
      <section className="sec">
        <div className="ihead">
          <div className="iname">{n.raw.name}</div>
          <div className="isub">
            <span className={'kchip k-' + n.kind}>{KIND_LABEL[n.kind]}</span>
            {n.ix && <span className="kchip ix">{IX_LABEL[n.ix]}</span>}
            {n.raw.active === false && <span className="kchip off">active=false</span>}
            {n.flipped && <span className="kchip warn" title="原 rect 宽/高为负，绘制时按对边规范化">负尺寸</span>}
          </div>
        </div>
        <div className="dims">
          <div><b>{f1(n.box.w)}</b><span>W px</span></div>
          <div><b>{f1(n.box.h)}</b><span>H px</span></div>
          <div><b>{pc.w.toFixed(2)}</b><span>W %</span></div>
          <div><b>{pc.h.toFixed(2)}</b><span>H %</span></div>
        </div>
        <table className="kv"><tbody>
          <KV k="pathID" v={<span className="sel-text">{n.raw.id}</span>} />
          <KV k="go" v={n.raw.go} />
          <KV k="depth / uid" v={`${n.raw.depth} / #${n.uid}`} />
          <KV k="屏幕 @(x,y)" v={`${f1(n.box.x)}, ${f1(n.box.y)}`} />
          <KV k="屏幕 %" v={`${pc.x.toFixed(2)}%, ${pc.y.toFixed(2)}%`} />
          <KV k="右 / 下边界" v={`${f1(n.box.x + n.box.w)} / ${f1(n.box.y + n.box.h)}`} />
          {(o.dx || o.dy) ? <KV k="画板偏移" v={`${o.dx}, ${o.dy}（显示用）`} /> : null}
        </tbody></table>
      </section>

      <section className="sec">
        <h4>RectTransform（只读）</h4>
        <table className="kv"><tbody>
          <KV k="rect" v={arr(n.raw.rect)} />
          <KV k="sizeDelta" v={arr(n.raw.sizeDelta)} />
          <KV k="anchorMin" v={arr(n.raw.anchorMin)} />
          <KV k="anchorMax" v={arr(n.raw.anchorMax)} />
          <KV k="pivot" v={arr(n.raw.pivot)} />
          {n.raw.pct && <KV k="pct（Y 自下）" v={arr(n.raw.pct)} />}
        </tbody></table>
      </section>

      <section className="sec">
        <h4>组件（{(n.raw.components || []).length}）</h4>
        <div className="tags">
          {(n.raw.components || []).map((c, i) => <span key={i} className={'pill k-' + kindOf('', [c])}>{c}</span>)}
          {!(n.raw.components || []).length && <span className="empty">无组件（纯 RectTransform）</span>}
        </div>
        {n.palette && <p className="note">由调色板驱动：<code>GraphicsPalette</code> 不单独记录颜色、不渲染；换肤时同步改游戏内调色板条目。</p>}
      </section>

      {Object.keys(st).length > 0 && (
        <section className="sec">
          <h4>颜色 / 文本实测</h4>
          {Object.entries(st).map(([cls, v]) => (
            <div key={cls} className="style-blk">
              <div className="sb-h">{cls}</div>
              <table className="kv"><tbody>
                {v.color && <KV k="color" v={<><span className="sw" style={{ background: `rgba(${v.color.slice(0, 3).map((x) => Math.round(x * 255)).join(',')},${v.color[3]})` }} />{'#' + v.color.slice(0, 3).map((x) => ('0' + Math.round(x * 255).toString(16)).slice(-2)).join('')} · α {f1(v.color[3])}</>} />}
                {v.fontSize != null && <KV k="fontSize" v={`${v.fontSize}px${v.autoSize ? ` · auto ${v.fontMin}–${v.fontMax}` : ''}`} />}
                {v.text != null && <KV k="text" v={<span className="txtv">“{v.text}”</span>} mono={false} />}
              </tbody></table>
            </div>
          ))}
        </section>
      )}

      <StateSwitch lk={layer.key} n={n} />
      <FlowInfo m={m} n={n} />
      {n.ix && ix[k] !== undefined && (
        <section className="sec"><h4>交互值</h4><code className="ixv">{JSON.stringify(ix[k])}</code></section>
      )}

      <section className="sec">
        <h4>层级路径</h4>
        <div className="crumbs">
          {path.map((p, i) => (
            <span key={p.uid}>
              <a onClick={() => useWB.getState().setSel({ layer: layer.key, uid: p.uid })} className={p.uid === n.uid ? 'cur' : ''}>{p.raw.name}</a>
              {i < path.length - 1 && <i>/</i>}
            </span>
          ))}
        </div>
        <div className="row-btns">
          <button onClick={() => copy(selectorPath(m, n.uid), '选择器路径')}>复制选择器路径</button>
          <button onClick={() => copy(n.raw.id, ' pathID')}>复制 pathID</button>
        </div>
      </section>

      {n.children.length > 0 && (
        <section className="sec">
          <h4>子节点（{n.children.length}）</h4>
          <table className="kv clickable"><tbody>
            {n.children.slice(0, 40).map((c) => {
              const cn = m.nodes[c];
              return <tr key={c} onClick={() => useWB.getState().setSel({ layer: layer.key, uid: c })}><td>{cn.raw.name}</td><td className="mono">{f1(cn.box.w)}×{f1(cn.box.h)}</td></tr>;
            })}
          </tbody></table>
        </section>
      )}
      <EventLog events={events} />
    </div>
  );
}

function EventLog({ events }: { events: { t: number; text: string; rule: string }[] }) {
  if (!events.length) return null;
  return (
    <section className="sec">
      <h4>事件日志</h4>
      <div className="evlog">
        {events.slice(0, 12).map((e, i) => (
          <div key={i}><span className="r">{e.rule}</span>{e.text}</div>
        ))}
      </div>
    </section>
  );
}
