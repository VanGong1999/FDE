import { useEffect, useMemo, useRef, useState } from 'react'
import type { GraphNode, GraphEdge } from '../types/graph'
import { Tip, MiniMap } from './MapTools'
import { colors, tint } from './graph-model'

type XY = { x: number; y: number }
export function Lasso({ points, finish }: { points: () => [string, XY][]; finish: (ids: string[]) => void }) {
  const [polygon, draw] = useState<XY[]>([])
  return (
    <svg
      className="selection-layer"
      aria-label="拖动圈选节点"
      onPointerDown={(e) => {
        e.currentTarget.setPointerCapture(e.pointerId)
        draw([{ x: e.nativeEvent.offsetX, y: e.nativeEvent.offsetY }])
      }}
      onPointerMove={(e) => {
        if (e.currentTarget.hasPointerCapture(e.pointerId))
          draw([...polygon, { x: e.nativeEvent.offsetX, y: e.nativeEvent.offsetY }])
      }}
      onPointerCancel={() => draw([])}
      onPointerUp={() => {
        const inside = ({ x, y }: XY) =>
          polygon.reduce((hit, a, i) => {
            const b = polygon[(i + 1) % polygon.length]
            return a.y > y !== b.y > y && x < ((b.x - a.x) * (y - a.y)) / (b.y - a.y) + a.x ? !hit : hit
          }, false)
        finish(
          points()
            .filter(([, p]) => inside(p))
            .map(([id]) => id),
        )
        draw([])
      }}
    >
      <polygon
        points={polygon.map((p) => p.x + ',' + p.y).join(' ')}
        fill="#1683cc25"
        stroke="#1683cc"
        pointerEvents="none"
      />
    </svg>
  )
}

export type Selection = {
  marked: Set<string>
  partition: Map<string, number>
  lasso: boolean
  finish: (ids: string[]) => void
}

export default function Orbit({
  nodes,
  edges,
  width,
  height,
  marked,
  partition,
  lasso,
  finish,
  onSelect,
  dark,
}: Selection & {
  nodes: GraphNode[]
  edges: (GraphEdge & { highlighted: boolean })[]
  width: number
  height: number
  dark: boolean
  onSelect: (id: string, multi: boolean) => void
}) {
  const canvas = useRef<HTMLCanvasElement>(null)
  const drag = useRef<XY | null>(null)
  const [yaw, turn] = useState(0),
    [pitch, tilt] = useState(0.52),
    [zoom, scale] = useState(1)
  const [hover, inspect] = useState('')
  const terrain = useMemo(() => {
    const degrees = new Map<string, number>()
    edges.forEach((e) => [e.source, e.target].forEach((id) => degrees.set(id, (degrees.get(id) || 0) + 1)))
    const groups = new Map<string, GraphNode[]>()
    for (const n of nodes) {
      const key = String(partition.get(n.id) ?? n.group ?? n.kind)
      if (!groups.has(key)) groups.set(key, [])
      groups.get(key)!.push(n)
    }
    return [...groups.values()].flatMap((list, j) => {
      const a = j * 2.4,
        d = groups.size === 1 ? 0 : 0.81 * Math.sqrt((j + 0.3) / groups.size)
      return list.map((n, i) => {
        const r =
          (groups.size === 1 ? 0.84 : 0.62 / Math.sqrt(groups.size)) * Math.sqrt((i + 0.1) / list.length)
        const w = Math.log1p(degrees.get(n.id) || 0)
        return {
          n,
          x: d * Math.cos(a) + r * Math.cos(i * 2.4),
          z: d * Math.sin(a) + r * Math.sin(i * 2.4),
          y: 0.24 - w * 0.14,
          w,
        }
      })
    })
  }, [nodes, edges, partition])
  const pts = useMemo(
    () =>
      terrain
        .map(({ n, x, y, z, w }) => {
          const u = x * Math.cos(yaw) - z * Math.sin(yaw),
            v = x * Math.sin(yaw) + z * Math.cos(yaw)
          const depth = y * Math.sin(pitch) + v * Math.cos(pitch)
          const k = (zoom * Math.min(width, height) * 0.41) / (1 - depth * 0.23)
          return {
            n,
            x: width / 2 + u * k,
            y: height / 2 + (y * Math.cos(pitch) - v * Math.sin(pitch)) * k,
            depth,
            r: (nodes.length > 200 ? 1.6 : 4) + w * 0.83,
          }
        })
        .sort((a, b) => a.depth - b.depth),
    [terrain, yaw, pitch, width, height, zoom, nodes],
  )
  useEffect(() => {
    const el = canvas.current!,
      ctx = el.getContext('2d')!,
      ratio = window.devicePixelRatio
    el.width = width * ratio
    el.height = height * ratio
    ctx.scale(ratio, ratio)
    const map = new Map(pts.map((p) => [p.n.id, p]))
    for (const e of edges) {
      const a = map.get(e.source),
        b = map.get(e.target)
      if (!a || !b) continue
      ctx.beginPath()
      ctx.moveTo(a.x, a.y)
      ctx.lineTo(b.x, b.y)
      ctx.strokeStyle = e.highlighted ? '#d87537' : nodes.length > 200 ? '#7494b224' : '#7494b25c'
      ctx.stroke()
    }
    const labels = pts.toSorted((a, b) => b.r - a.r).slice(0, 6)
    for (const p of pts) {
      const { x, y, r, n } = p
      ctx.globalAlpha = Math.min(1, 0.8 + p.depth * 0.32)
      ctx.fillStyle = partition.has(n.id) ? tint(partition.get(n.id)!) : colors[n.kind]
      ctx.beginPath()
      ctx.arc(x, y, r, 0, 7)
      ctx.fill()
      if (marked.has(n.id) || hover === n.id) {
        ctx.strokeStyle = '#f98934'
        ctx.lineWidth = 2
        ctx.stroke()
        ctx.lineWidth = 1
      }
    }
    ctx.globalAlpha = 1
    ctx.font = '12px system-ui'
    ctx.textAlign = 'center'
    const occupied: (XY & { w: number })[] = []
    for (const p of [
      ...pts.filter((p) => hover === p.n.id),
      ...pts.filter((p) => marked.has(p.n.id)).slice(0, 6),
      ...labels,
    ]) {
      const title = p.n.name.slice(0, 14)
      const w = ctx.measureText(title).width,
        y = p.y - p.r - 5
      if (occupied.some((q) => Math.abs(p.x - q.x) < (w + q.w) / 2 + 8 && Math.abs(y - q.y) < 18)) continue
      occupied.push({ x: p.x, y, w })
      ctx.lineWidth = 4
      ctx.strokeStyle = dark ? '#182231' : '#fff'
      ctx.strokeText(title, p.x, p.y - p.r - 5)
      ctx.fillStyle = dark ? '#fff' : '#20344e'
      ctx.fillText(title, p.x, p.y - p.r - 5)
    }
  }, [pts, edges, marked, dark, hover, width, height, nodes, partition])
  const hit = (x: number, y: number) => pts.findLast((p) => Math.hypot(p.x - x, p.y - y) < p.r + 4)?.n
  return (
    <>
      <canvas
        ref={canvas}
        style={{ width, height, touchAction: 'none', cursor: hover ? 'pointer' : 'grab' }}
        onPointerDown={(e) => {
          drag.current = { x: e.clientX, y: e.clientY }
          e.currentTarget.setPointerCapture(e.pointerId)
        }}
        onPointerMove={(e) => {
          if (drag.current) {
            turn((y) => y + e.movementX * 0.009)
            tilt((y) => y + e.movementY * 0.009)
          } else inspect(hit(e.nativeEvent.offsetX, e.nativeEvent.offsetY)?.id || '')
        }}
        onPointerLeave={() => inspect('')}
        onPointerCancel={() => (drag.current = null)}
        onPointerUp={(e) => {
          const start = drag.current
          drag.current = null
          if (start && Math.hypot(e.clientX - start.x, e.clientY - start.y) < 5) {
            const n = hit(e.nativeEvent.offsetX, e.nativeEvent.offsetY)
            if (n) onSelect(n.id, e.metaKey || e.ctrlKey)
          }
        }}
      />
      {hover && !lasso && (
        <Tip
          node={nodes.find((n) => n.id === hover)}
          count={edges.filter((e) => e.source === hover || e.target === hover).length}
        />
      )}
      {!lasso && nodes.length >= 24 && (
        <MiniMap
          read={() => ({
            points: pts.map((p) => ({ ...p.n, x: p.x, y: p.y })),
            a: { x: 0, y: 0 },
            b: { x: width, y: height },
          })}
          move={(_x, _y, id) => onSelect(id, false)}
        />
      )}
      <div className="map-controls">
        <button title="放大" onClick={() => scale(Math.min(10, zoom * 1.3))}>
          ＋
        </button>
        <button title="缩小" onClick={() => scale(Math.max(0.25, zoom / 1.3))}>
          −
        </button>
        <button
          title="复位"
          onClick={() => {
            turn(0)
            tilt(0.52)
            scale(1)
          }}
        >
          ↺
        </button>
      </div>
      {lasso && <Lasso points={() => pts.map((p) => [p.n.id, p])} finish={finish} />}
    </>
  )
}
