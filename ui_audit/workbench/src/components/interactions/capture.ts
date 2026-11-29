/* 安全的指针捕获：无效 pointerId（合成事件 / 触控笔切换）时 setPointerCapture 会抛异常，不应中断交互 */
export function capture(e: { target: EventTarget | null; pointerId: number }) {
  try { (e.target as HTMLElement).setPointerCapture?.(e.pointerId); } catch { /* ignore */ }
}
