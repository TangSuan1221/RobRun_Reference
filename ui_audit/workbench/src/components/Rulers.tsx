/* 标尺：屏幕空间的上/左刻度（画板坐标），跟随缩放平移；高亮选中节点的范围 */
import { useEffect, useRef } from 'react';
import { useWB } from '../store/useWorkbench.ts';
import { getModel } from '../data/loadTree.ts';
import { layerOffset } from './Canvas.tsx';

const SZ = 20;
const STEPS = [1, 2, 5, 10, 20, 50, 100, 200, 500, 1000];

export function Rulers() {
  const top = useRef<HTMLCanvasElement>(null);
  const left = useRef<HTMLCanvasElement>(null);
  const zoom = useWB((s) => s.zoom);
  const panX = useWB((s) => s.panX);
  const panY = useWB((s) => s.panY);
  const measure = useWB((s) => s.measure);
  const sel = useWB((s) => s.sel);
  const layers = useWB((s) => s.layers);

  useEffect(() => {
    let range: { x0: number; x1: number; y0: number; y1: number } | null = null;
    if (sel) {
      const l = layers.find((x) => x.key === sel.layer);
      const n = l && getModel(l.treeId)?.nodes[sel.uid];
      if (l && n) { const o = layerOffset(l); range = { x0: n.box.x + o.dx, x1: n.box.x + o.dx + n.box.w, y0: n.box.y + o.dy, y1: n.box.y + o.dy + n.box.h }; }
    }
    const step = STEPS.find((s) => s * zoom >= 56) || 1000;
    const dpr = window.devicePixelRatio || 1;
    const draw = (cv: HTMLCanvasElement | null, horiz: boolean) => {
      if (!cv) return;
      const len = horiz ? measure.w : measure.h;
      cv.width = (horiz ? len : SZ) * dpr;
      cv.height = (horiz ? SZ : len) * dpr;
      cv.style.width = (horiz ? len : SZ) + 'px';
      cv.style.height = (horiz ? SZ : len) + 'px';
      const g = cv.getContext('2d')!;
      g.scale(dpr, dpr);
      g.fillStyle = '#1b1918';
      g.fillRect(0, 0, horiz ? len : SZ, horiz ? SZ : len);
      const pan = horiz ? panX : panY;
      // 画板范围
      const a0 = pan, a1 = pan + (horiz ? 1920 : 1080) * zoom;
      g.fillStyle = '#262525';
      if (horiz) g.fillRect(a0, 0, a1 - a0, SZ); else g.fillRect(0, a0, SZ, a1 - a0);
      if (range) {
        const r0 = pan + (horiz ? range.x0 : range.y0) * zoom, r1 = pan + (horiz ? range.x1 : range.y1) * zoom;
        g.fillStyle = '#c5fb3133';
        if (horiz) g.fillRect(r0, 0, r1 - r0, SZ); else g.fillRect(0, r0, SZ, r1 - r0);
      }
      g.strokeStyle = '#4d4c4e';
      g.fillStyle = '#9a9894';
      g.font = '9px Consolas, monospace';
      const v0 = Math.floor(-pan / zoom / step) * step;
      const v1 = (len - pan) / zoom;
      g.beginPath();
      for (let v = v0; v <= v1; v += step / 5) {
        const p = Math.round(pan + v * zoom) + 0.5;
        const major = Math.abs(v / step - Math.round(v / step)) < 1e-6;
        const h = major ? SZ : 5;
        if (horiz) { g.moveTo(p, SZ); g.lineTo(p, SZ - h); } else { g.moveTo(SZ, p); g.lineTo(SZ - h, p); }
        if (major) {
          if (horiz) g.fillText(String(Math.round(v)), p + 3, 9);
          else { g.save(); g.translate(9, p + 3); g.rotate(-Math.PI / 2); g.fillText(String(Math.round(v)), 0, 0); g.restore(); }
        }
      }
      g.stroke();
      g.strokeStyle = '#333130';
      g.beginPath();
      if (horiz) { g.moveTo(0, SZ - 0.5); g.lineTo(len, SZ - 0.5); } else { g.moveTo(SZ - 0.5, 0); g.lineTo(SZ - 0.5, len); }
      g.stroke();
    };
    draw(top.current, true);
    draw(left.current, false);
  }, [zoom, panX, panY, measure, sel, layers]);

  return (
    <>
      <canvas ref={top} className="ruler ruler-h" />
      <canvas ref={left} className="ruler ruler-v" />
      <div className="ruler-corner" />
    </>
  );
}
