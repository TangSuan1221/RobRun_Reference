/* 数据加载：index / stats / 单树按需 fetch + flatten 缓存 */
import { flatten, type TreeModel } from '../core/treeOps.ts';
import type { IndexData, RawTree, Stats } from './types.ts';

const BASE = import.meta.env.BASE_URL + 'data/';
const models = new Map<number, TreeModel>();
const pending = new Map<number, Promise<TreeModel>>();

let INDEX: IndexData | null = null;
let STATS: Stats | null = null;

export async function loadIndex(): Promise<IndexData> {
  if (INDEX) return INDEX;
  const r = await fetch(BASE + 'index.json');
  if (!r.ok) throw new Error('index.json 加载失败（先运行 npm run split）：HTTP ' + r.status);
  INDEX = (await r.json()) as IndexData;
  return INDEX;
}

export async function loadStats(): Promise<Stats> {
  if (STATS) return STATS;
  const r = await fetch(BASE + 'stats.json');
  STATS = (await r.json()) as Stats;
  return STATS;
}

export const getIndex = () => INDEX;
export const getStats = () => STATS;
export const getModel = (id: number) => models.get(id) || null;

export function loadTree(id: number): Promise<TreeModel> {
  const hit = models.get(id);
  if (hit) return Promise.resolve(hit);
  const p = pending.get(id);
  if (p) return p;
  const meta = INDEX!.trees[id];
  const job = fetch(BASE + 'trees/' + id + '.json')
    .then((r) => {
      if (!r.ok) throw new Error('树 ' + id + ' 加载失败 HTTP ' + r.status);
      return r.json() as Promise<RawTree>;
    })
    .then((raw) => {
      const m = flatten(meta, raw);
      models.set(id, m);
      pending.delete(id);
      return m;
    });
  pending.set(id, job);
  return job;
}
