/* Zustand：当前页 / 图层栈 / 选中 / 缩放平移 / 模式 / 交互状态 */
import { create } from 'zustand';
import flowJson from '../../mock/flow-rules.json';
import type { FlowCfg } from '../core/flowRules.ts';
import { loadTree, getIndex, getModel } from '../data/loadTree.ts';

export type LayerRole = 'page' | 'compose' | 'tab' | 'modal' | 'insert';
export type Layer = {
  key: string;
  treeId: number;
  rootUid: number;
  role: LayerRole;
  dx: number;
  dy: number;
  label?: string;
};
export type SelRef = { layer: string; uid: number };
export type NodeState = 'normal' | 'hover' | 'press' | 'disabled' | 'selected';
export type View = 'canvas' | 'map' | 'tokens';
export type RenderMode = 'fill' | 'fill+outline' | 'struct';

export type CheckResult = {
  treeId: number;
  name: string;
  total: number;
  rendered: number;
  maxDev: number;
  over: number;
  pass: boolean;
  ms: number;
  bad: { uid: number; dev: number }[];
};

export type Opts = {
  mode: RenderMode;
  showHidden: boolean;
  grid: boolean;
  safe: boolean;
  rulers: boolean;
  clip: boolean;
  anim: boolean;
  round: boolean;
  imgOpacity: number;
  textScale: number;
  compose: boolean;
};

type Toast = { id: number; text: string; tone: 'ok' | 'warn' | 'err' | 'info' };

export type WB = {
  ready: boolean;
  error: string | null;
  flow: FlowCfg;
  pageId: number;
  history: number[];
  layers: Layer[];
  modelVer: number;
  sel: SelRef | null;
  hover: SelRef | null;
  view: View;
  zoom: number;
  panX: number;
  panY: number;
  opts: Opts;
  interactive: boolean;
  check: boolean;
  checkResult: CheckResult | null;
  batch: { running: boolean; done: number; total: number; results: CheckResult[] } | null;
  nodeState: Record<string, NodeState>;
  ix: Record<string, any>;
  vis: Record<string, boolean>;
  skin: Record<string, string>;
  perf: { switchMs: number; paintMs: number; checkMs: number };
  events: { t: number; text: string; rule: string }[];
  toasts: Toast[];
  drawer: boolean;
  activeLayer: string;
  ctxMenu: { x: number; y: number; ref: SelRef } | null;
  measure: { w: number; h: number };
  userView: boolean;

  setPage: (id: number, opts?: { keepHistory?: boolean; select?: number }) => Promise<void>;
  back: () => void;
  openModal: (treeId: number, label?: string) => Promise<void>;
  closeTop: (why?: string) => boolean;
  setTab: (treeId: number | null) => Promise<void>;
  insert: (treeId: number, uid: number) => Promise<void>;
  removeLayer: (key: string) => void;
  moveLayer: (key: string, dx: number, dy: number) => void;
  setSel: (s: SelRef | null) => void;
  setHover: (s: SelRef | null) => void;
  setView: (v: View) => void;
  setZoomPan: (z: number, x: number, y: number) => void;
  fit: () => void;
  setOpt: <K extends keyof Opts>(k: K, v: Opts[K]) => void;
  setInteractive: (v: boolean) => void;
  setCheck: (v: boolean) => void;
  setCheckResult: (r: CheckResult | null) => void;
  setBatch: (b: WB['batch']) => void;
  setNodeState: (key: string, s: NodeState) => void;
  setIx: (key: string, v: any) => void;
  setVis: (key: string, v: boolean | null) => void;
  setSkin: (k: string, v: string | null) => void;
  resetSkin: () => void;
  setPerf: (p: Partial<WB['perf']>) => void;
  logEvent: (text: string, rule: string) => void;
  toast: (text: string, tone?: Toast['tone']) => void;
  setDrawer: (v: boolean) => void;
  setActiveLayer: (k: string) => void;
  setCtx: (c: WB['ctxMenu']) => void;
  setMeasure: (w: number, h: number) => void;
  bump: () => void;
};

let toastSeq = 0;
let layerSeq = 0;
const FIT_PAD = 48;

function composeLayers(pageId: number, on: boolean, flow: FlowCfg): Layer[] {
  const idx = getIndex();
  if (!idx || !on) return [];
  const name = idx.trees[pageId]?.name;
  const extra = flow.compose[name] || [];
  return extra
    .map((nm) => idx.trees.find((t) => t.name === nm))
    .filter(Boolean)
    .map((t) => ({ key: 'compose:' + t!.id, treeId: t!.id, rootUid: 0, role: 'compose' as const, dx: 0, dy: 0, label: t!.name }));
}

export const useWB = create<WB>((set, get) => ({
  ready: false,
  error: null,
  flow: flowJson as unknown as FlowCfg,
  pageId: -1,
  history: [],
  layers: [],
  modelVer: 0,
  sel: null,
  hover: null,
  view: 'canvas',
  zoom: 0.5,
  panX: 0,
  panY: 0,
  opts: {
    mode: 'fill', showHidden: false, grid: false, safe: false, rulers: true, clip: true,
    anim: true, round: false, imgOpacity: 1, textScale: 1, compose: true,
  },
  interactive: false,
  check: false,
  checkResult: null,
  batch: null,
  nodeState: {},
  ix: {},
  vis: {},
  skin: {},
  perf: { switchMs: 0, paintMs: 0, checkMs: 0 },
  events: [],
  toasts: [],
  drawer: false,
  activeLayer: 'page',
  ctxMenu: null,
  measure: { w: 1200, h: 700 },
  userView: false,

  async setPage(id, o = {}) {
    const st = get();
    const t0 = performance.now();
    const compose = composeLayers(id, st.opts.compose, st.flow);
    await Promise.all([loadTree(id), ...compose.map((l) => loadTree(l.treeId))]);
    const history = o.keepHistory ? st.history : st.pageId >= 0 && st.pageId !== id ? [...st.history, st.pageId].slice(-50) : st.history;
    set({
      pageId: id,
      history,
      layers: [{ key: 'page', treeId: id, rootUid: 0, role: 'page', dx: 0, dy: 0 }, ...compose,
        ...st.layers.filter((l) => l.role === 'insert')],
      sel: o.select != null ? { layer: 'page', uid: o.select } : null,
      hover: null,
      checkResult: null,
      activeLayer: 'page',
      modelVer: st.modelVer + 1,
    });
    (window as any).__rrSwitchT0 = t0;
  },

  back() {
    const st = get();
    if (st.closeTop('返回')) return;
    const h = [...st.history];
    const prev = h.pop();
    if (prev == null) { st.toast('没有上一页', 'info'); return; }
    set({ history: h });
    void get().setPage(prev, { keepHistory: true });
  },

  async openModal(treeId, label) {
    await loadTree(treeId);
    const key = 'modal:' + ++layerSeq;
    set((s) => ({
      layers: [...s.layers, { key, treeId, rootUid: 0, role: 'modal', dx: 0, dy: 0, label: label || getIndex()!.trees[treeId].name }],
      activeLayer: key,
      sel: null,
      modelVer: s.modelVer + 1,
    }));
  },

  closeTop(why = '关闭') {
    const st = get();
    const top = [...st.layers].reverse().find((l) => l.role === 'modal');
    if (!top) {
      const tab = st.layers.find((l) => l.role === 'tab');
      if (tab && why !== '返回') return false;
      return false;
    }
    set((s) => ({
      layers: s.layers.filter((l) => l.key !== top.key),
      activeLayer: 'page',
      sel: s.sel?.layer === top.key ? null : s.sel,
    }));
    st.toast(why + '：' + (top.label || ''), 'info');
    return true;
  },

  async setTab(treeId) {
    if (treeId != null) await loadTree(treeId);
    set((s) => ({
      layers: [
        ...s.layers.filter((l) => l.role !== 'tab'),
        ...(treeId != null ? [{ key: 'tab:' + treeId, treeId, rootUid: 0, role: 'tab' as const, dx: 0, dy: 0, label: getIndex()!.trees[treeId].name }] : []),
      ],
      modelVer: s.modelVer + 1,
    }));
  },

  async insert(treeId, uid) {
    await loadTree(treeId);
    const key = 'insert:' + ++layerSeq;
    const m = getModel(treeId)!;
    set((s) => ({
      layers: [...s.layers, { key, treeId, rootUid: uid, role: 'insert', dx: 0, dy: 0, label: m.nodes[uid].raw.name }],
      sel: { layer: key, uid },
      activeLayer: key,
      modelVer: s.modelVer + 1,
    }));
  },

  removeLayer(key) {
    set((s) => ({
      layers: s.layers.filter((l) => l.key !== key),
      sel: s.sel?.layer === key ? null : s.sel,
      activeLayer: s.activeLayer === key ? 'page' : s.activeLayer,
    }));
  },

  moveLayer(key, dx, dy) {
    set((s) => ({ layers: s.layers.map((l) => (l.key === key ? { ...l, dx, dy } : l)) }));
  },

  setSel: (sel) => set({ sel, ctxMenu: null, ...(sel ? { activeLayer: sel.layer } : {}) }),
  setHover: (hover) => {
    const h = get().hover;
    if (h === hover || (h && hover && h.layer === hover.layer && h.uid === hover.uid)) return;
    set({ hover });
  },
  setView: (view) => set({ view }),
  setZoomPan: (zoom, panX, panY) => set({ zoom: Math.max(0.05, Math.min(4, zoom)), panX, panY, userView: true }),
  fit() {
    const { measure } = get();
    const pad = Math.min(FIT_PAD, measure.w * 0.06, measure.h * 0.06);
    const z = Math.max(0.05, Math.min(4, Math.min((measure.w - pad * 2) / 1920, (measure.h - pad * 2) / 1080)));
    set({ zoom: z, panX: (measure.w - 1920 * z) / 2, panY: (measure.h - 1080 * z) / 2, userView: false });
  },
  setOpt(k, v) {
    set((s) => ({ opts: { ...s.opts, [k]: v } }));
    if (k === 'compose') void get().setPage(get().pageId, { keepHistory: true });
  },
  setInteractive: (interactive) => set({ interactive }),
  setCheck: (check) => set({ check, ...(check ? {} : { checkResult: null }) }),
  setCheckResult: (checkResult) => set({ checkResult }),
  setBatch: (batch) => set({ batch }),
  setNodeState: (key, s) => set((st) => ({ nodeState: { ...st.nodeState, [key]: s } })),
  setIx: (key, v) => set((st) => ({ ix: { ...st.ix, [key]: v } })),
  setVis: (key, v) => set((st) => {
    const vis = { ...st.vis };
    if (v == null) delete vis[key]; else vis[key] = v;
    return { vis };
  }),
  setSkin: (k, v) => set((st) => {
    const skin = { ...st.skin };
    if (v == null) delete skin[k]; else skin[k] = v;
    return { skin };
  }),
  resetSkin: () => set({ skin: {} }),
  setPerf: (p) => set((st) => ({ perf: { ...st.perf, ...p } })),
  logEvent: (text, rule) => set((st) => ({ events: [{ t: Date.now(), text, rule }, ...st.events].slice(0, 30) })),
  toast(text, tone = 'info') {
    const id = ++toastSeq;
    set((s) => ({ toasts: [...s.toasts, { id, text, tone }].slice(-4) }));
    setTimeout(() => set((s) => ({ toasts: s.toasts.filter((t) => t.id !== id) })), 2600);
  },
  setDrawer: (drawer) => set({ drawer }),
  setActiveLayer: (activeLayer) => set({ activeLayer }),
  setCtx: (ctxMenu) => set({ ctxMenu }),
  setMeasure: (w, h) => set({ measure: { w, h } }),
  bump: () => set((s) => ({ modelVer: s.modelVer + 1 })),
}));

export const nodeKey = (layer: string, uid: number) => layer + ':' + uid;
(window as any).__rrStore = useWB;
