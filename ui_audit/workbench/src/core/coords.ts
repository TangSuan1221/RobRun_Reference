/* §3 坐标换算 —— 纯函数。Unity: 原点=Canvas 根矩形左下、Y 向上；Web: 原点左上、Y 向下。
   ✗ 不改写数据：这里只做"显示坐标"推导，node.rect 原值永远只读。 */

export type Rect4 = [number, number, number, number];
export type RootRect = { x: number; y: number; w: number; h: number };
export type ScreenBox = { x: number; y: number; w: number; h: number };

export function rootRectOf(rootRect: Rect4 | undefined | null): RootRect {
  const r = rootRect || [0, 0, 1920, 1080];
  return { x: r[0], y: r[1], w: r[2] || 1920, h: r[3] || 1080 };
}

/** 照抄规格公式：screenX = x - rr.x；screenY = rr.h - (y - rr.y) - h */
export function toScreen(rr: RootRect, rect: Rect4): ScreenBox {
  return { x: rect[0] - rr.x, y: rr.h - (rect[1] - rr.y) - rect[3], w: rect[2], h: rect[3] };
}

/** 负宽/负高（数据中 691 个节点）只能按"同一对边"规范化成正框来绘制；原值在检查器里原样展示。 */
export function normalizeBox(b: ScreenBox): ScreenBox & { flipped: boolean } {
  let { x, y, w, h } = b;
  let flipped = false;
  if (w < 0) { x += w; w = -w; flipped = true; }
  if (h < 0) { y += h; h = -h; flipped = true; }
  return { x, y, w, h, flipped };
}

export function screenBoxOf(rr: RootRect, rect: Rect4) {
  return normalizeBox(toScreen(rr, rect));
}

/** 屏幕百分比（相对根矩形，Web 方向） */
export function pctOf(rr: RootRect, b: ScreenBox) {
  return { x: (b.x / rr.w) * 100, y: (b.y / rr.h) * 100, w: (b.w / rr.w) * 100, h: (b.h / rr.h) * 100 };
}
