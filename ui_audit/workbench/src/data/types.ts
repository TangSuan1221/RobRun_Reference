/* 数据契约（严格按规格 §2；pathID 在拆分脚本里已转成字符串） */
import type { Rect4 } from '../core/coords.ts';

export type StyleEntry = {
  color?: number[];
  fontSize?: number;
  autoSize?: unknown;
  fontMin?: number;
  fontMax?: number;
  text?: string;
};

export type RawNode = {
  id: string;
  go: string;
  name: string;
  active: boolean;
  depth: number;
  rect: Rect4;
  sizeDelta: [number, number];
  anchorMin: [number, number];
  anchorMax: [number, number];
  pivot: [number, number];
  components?: string[];
  pct?: number[];
  style?: Record<string, StyleEntry>;
  children?: RawNode[];
};

export type RawTree = {
  canvas: {
    bundle: string;
    rootName: string;
    isCanvas: boolean;
    canvasSize: [number, number];
    renderMode: number | null;
    sortingOrder: number | null;
    canvasName?: string;
    scaler?: unknown;
  };
  root: RawNode;
};

export type PageClass = 'P' | 'D' | 'C';

export type TreeMeta = {
  id: number;
  bundle: string;
  name: string;
  nodeCount: number;
  cls: PageClass;
  canvasSize: [number, number];
  rootRect: Rect4;
  isCanvas: boolean;
  renderMode: number | null;
  sortingOrder: number | null;
  canvasName: string | null;
  variant: number | null;
  buttons: string[];
  buttonsHidden: string[];
};

export type BundleMeta = {
  key: string;
  file: string;
  sizeMB: number;
  nodeCount: number;
  trees: number;
  canvases: { canvas: string; go: string; name: string; renderMode: number; sortingOrder: number }[];
  typeCounts: Record<string, number>;
};

export type IndexData = {
  generatedAt: string;
  source: string;
  splitAt: string;
  totals: { nodes: number; trees: number; comps: number; bundles: number; P: number; D: number; C: number; fonts: number; colors: number };
  bundles: BundleMeta[];
  trees: TreeMeta[];
};

export type CompStat = {
  name: string;
  n: number;
  w50: number; h50: number;
  w5: number; w95: number; h5: number; h95: number;
  anchor: string;
  anchorShare: number;
  sample: string[];
  ref: { treeId: number; uid: number; cls: PageClass; degenerate?: boolean } | null;
};

export type Stats = {
  comps: CompStat[];
  fonts: [number, number][];
  colors: { hex: string; n: number; owner: string }[];
};
