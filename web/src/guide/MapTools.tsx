import { useEffect, useRef } from 'react'
import { nodeLabels, type GraphNode } from '../types/graph'
import { colors } from './graph-model'
export function Tip({ node, count }: { node?: GraphNode; count: number }) {
  if (!node) return null
  return (
    <div className="map-tip" role="tooltip">
      <strong>{node.name}</strong>
      <p>{node.abstract?.slice(0, 125) || node.aliases?.join(' · ') || node.section}</p>
      <small>
        {nodeLabels[node.kind]} · {count} 条可见关联
      </small>
      <small>{node.sourceUrl || node.path || node.section || '图谱节点'}</small>
    </div>
  )
}
type Point = { id: string; x: number; y: number; kind: GraphNode['kind'] }
type XY = { x: number; y: number }
export function MiniMap({
  read,
  move,
}: {
  read: () => { points: Point[]; a: XY; b: XY } | undefined
  move: (x: number, y: number, id: string) => void
}) {
  const ref = useRef<HTMLCanvasElement>(null)
  const locate = useRef<(x: number, y: number) => void>(() => {})
  useEffect(() => {
    const ctx = ref.current!.getContext('2d')!
    function paint() {
      const state = read()
      if (!state?.points.length) return
      const { points, a, b } = state
      const xs = points.map((p) => p.x),
        ys = points.map((p) => p.y)
      const l = Math.min(...xs),
        r = Math.max(...xs),
        t = Math.min(...ys),
        bottom = Math.max(...ys)
      const k = Math.min(132 / Math.max(1, r - l), 80 / Math.max(1, bottom - t))
      const dx = 72 - ((l + r) * k) / 2,
        dy = 46 - ((t + bottom) * k) / 2
      ctx.clearRect(0, 0, 144, 92)
      for (const p of points) {
        ctx.fillStyle = colors[p.kind]
        ctx.fillRect(p.x * k + dx - 1, p.y * k + dy - 1, 2, 2)
      }
      const x = Math.max(1, a.x * k + dx),
        y = Math.max(1, a.y * k + dy)
      const w = Math.min(143, b.x * k + dx) - x,
        h = Math.min(91, b.y * k + dy) - y
      if (w > 0 && h > 0) {
        ctx.fillStyle = '#2487ce1c'
        ctx.strokeStyle = '#2487ce'
        ctx.fillRect(x, y, w, h)
        ctx.strokeRect(x, y, w, h)
      }
      locate.current = (px, py) => {
        const x = (px - dx) / k,
          y = (py - dy) / k
        const distance = (p: Point) => Math.hypot(p.x - x, p.y - y)
        move(x, y, points.reduce((a, b) => (distance(a) < distance(b) ? a : b)).id)
      }
    }
    paint()
    const timer = setInterval(paint, 200)
    return () => clearInterval(timer)
  }, [read, move])
  return (
    <canvas
      width="144"
      height="92"
      ref={ref}
      className="mini-map"
      title="缩略导航 · 点击定位"
      aria-label="缩略导航"
      onClick={(e) =>
        locate.current(
          (e.nativeEvent.offsetX * 144) / e.currentTarget.clientWidth,
          (e.nativeEvent.offsetY * 92) / e.currentTarget.clientHeight,
        )
      }
    />
  )
}
