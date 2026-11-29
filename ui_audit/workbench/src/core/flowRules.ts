/* §4.4 页面流启发式（纯函数；浏览器与 Node 校验脚本共用） */

export type FlowCfg = {
  rules: { close: string; submit: string; open: string[]; tab: string };
  openFallback: boolean;
  compose: Record<string, string[]>;
  overrides: Record<string, Record<string, string>>;
  ruleNotes?: Record<string, string>;
};

export type RootRef = { id: number; name: string; bundle: string; cls: 'P' | 'D' | 'C' };

export type FlowAction =
  | { type: 'close'; rule: string }
  | { type: 'submit'; rule: string }
  | { type: 'open'; rule: string; target: number; targetName: string; word: string }
  | { type: 'tab'; rule: string; word: string }
  | { type: 'none'; rule: string };

export type Device = 'K' | 'T' | null;

export function deviceOf(name: string): Device {
  if (/^(KeyboardMouse|KeybordMouse|Keyboard)/.test(name)) return 'K';
  if (/^Touch/.test(name)) return 'T';
  return null;
}

type Compiled = { close: RegExp; submit: RegExp; open: RegExp[]; tab: RegExp };
const cache = new WeakMap<FlowCfg, Compiled>();
function compile(cfg: FlowCfg): Compiled {
  let c = cache.get(cfg);
  if (!c) {
    c = {
      close: new RegExp(cfg.rules.close, 'i'),
      submit: new RegExp(cfg.rules.submit, 'i'),
      open: cfg.rules.open.map((s) => new RegExp(s, 'i')),
      tab: new RegExp(cfg.rules.tab),
    };
    cache.set(cfg, c);
  }
  return c;
}

const isDialogName = (n: string) => /Dialog(View)?$/.test(n);

function findTarget(word: string, from: RootRef, roots: RootRef[], fallback: boolean) {
  const w = word.toLowerCase();
  const dev = deviceOf(from.name);
  const score = (r: RootRef) =>
    (deviceOf(r.name) === dev ? 8 : 0) + (r.bundle === from.bundle ? 2 : 0) - r.name.length / 100;
  const hits = roots.filter((r) => r.id !== from.id && r.name.toLowerCase().includes(w));
  const dlg = hits.filter((r) => isDialogName(r.name)).sort((a, b) => score(b) - score(a));
  if (dlg.length) return { r: dlg[0], rule: '3' };
  if (!fallback) return null;
  const pd = hits.filter((r) => r.cls !== 'C').sort((a, b) => score(b) - score(a));
  return pd.length ? { r: pd[0], rule: '3b' } : null;
}

export function resolveAction(cfg: FlowCfg, btn: string, from: RootRef, roots: RootRef[]): FlowAction {
  const ov = cfg.overrides?.[from.name]?.[btn];
  if (ov) {
    if (ov === 'close' || ov === 'submit') return { type: ov, rule: '人工' };
    if (ov === 'none') return { type: 'none', rule: '人工' };
    if (ov.startsWith('tab:')) return { type: 'tab', rule: '人工', word: ov.slice(4) };
    const t = roots.find((r) => r.name === ov);
    if (t) return { type: 'open', rule: '人工', target: t.id, targetName: t.name, word: ov };
  }
  const c = compile(cfg);
  if (c.close.test(btn)) return { type: 'close', rule: '1' };
  if (c.submit.test(btn)) return { type: 'submit', rule: '2' };
  for (const re of c.open) {
    const m = re.exec(btn);
    if (m && m[1]) {
      const t = findTarget(m[1], from, roots, cfg.openFallback);
      if (t) return { type: 'open', rule: t.rule, target: t.r.id, targetName: t.r.name, word: m[1] };
    }
  }
  if (c.tab.test(btn)) {
    const w = btn.replace(/.*?(Tab|Page|Step)[_ ]?/, '') || btn;
    return { type: 'tab', rule: '4', word: w };
  }
  return { type: 'none', rule: '6' };
}

/** 页面图：按钮名 → open 边（去重） */
export function linksOf(cfg: FlowCfg, from: RootRef & { buttons: string[] }, roots: RootRef[]) {
  const out = new Map<number, string>();
  for (const b of from.buttons) {
    const a = resolveAction(cfg, b, from, roots);
    if (a.type === 'open' && !out.has(a.target)) out.set(a.target, b);
  }
  return [...out].map(([target, btn]) => ({ target, btn }));
}

/** BFS：从某页出发可达的不同弹窗（每一跳都可按 Esc/关闭返回） */
export function reachable(cfg: FlowCfg, startId: number, roots: (RootRef & { buttons: string[] })[]) {
  const byId = new Map(roots.map((r) => [r.id, r]));
  const seen = new Map<number, number[]>();
  const q: number[][] = [[startId]];
  seen.set(startId, [startId]);
  while (q.length) {
    const path = q.shift()!;
    const cur = byId.get(path[path.length - 1]);
    if (!cur) continue;
    for (const l of linksOf(cfg, cur, roots)) {
      if (seen.has(l.target)) continue;
      const p = [...path, l.target];
      seen.set(l.target, p);
      q.push(p);
    }
  }
  seen.delete(startId);
  return seen;
}
