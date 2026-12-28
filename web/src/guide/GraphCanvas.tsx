import { MiniMap, Tip } from './MapTools'
import { Lasso, type Selection } from './Orbit'
import { useMemo, useRef, useState } from 'react'
import ForceGraph2D, { type ForceGraphMethods } from 'react-force-graph-2d'
import { Minus, Plus, Scan } from 'lucide-react'
import type { GraphNode, GraphEdge } from '../types/graph'

import { tint, colors } from './graph-model'
type Point = GraphNode & { x?: number; y?: number; weight: number }
type Line = GraphEdge & { highlighted: boolean; count?: number }

export default function GraphCanvas({
  nodes,
  edges,
  pathIds,
  overview,
  selected,
  width,
  height,
  onSelect,
  onEdge,
  dark,
  marked,
  partition,
  lasso,
  finish,
}: Selection & {
  overview: boolean
  pathIds?: string[]
  nodes: GraphNode[]
  edges: Line[]
  selected?: string
  width: number
  height: number
  dark: boolean
  onSelect: (id: string, extend?: boolean) => void
  onEdge: (id: string) => void
}) {
  const [hover, setHover] = useState<string>()
  const labels = useRef<{ point: Point; paint: () => void }[]>([])
  const drawn = useRef<{ x: number; y: number; w: number }[]>([])
  const graph = useRef<ForceGraphMethods<Point, Line>>(undefined)
  const data = useMemo(() => {
    const degree = new Map<string, number>()
    for (const edge of edges) {
      for (const id of [edge.source, edge.target]) degree.set(id, (degree.get(id) || 0) + 1)
    }
    const vertical = width < 580
    const mapNodes = nodes.map((node, index) => {
      const point: Point & { fx?: number; fy?: number } = { ...node, weight: degree.get(node.id) || 0 }
      if (pathIds) {
        const step = pathIds.indexOf(node.id) - (pathIds.length - 1) / 2
        point.fx = vertical ? 0 : step * 155
        point.fy = vertical ? step * 70 : 0
      } else if (overview) {
        const angle = (index / nodes.length) * Math.PI * 2 - Math.PI / 2
        point.fx = Math.cos(angle) * (vertical ? 178 : 276)
        point.fy = Math.sin(angle) * 185
      }
      return point
    })
    return {
      nodes: mapNodes,
      links: edges.map((edge) => ({ ...edge })),
    }
  }, [nodes, edges, pathIds, overview, width])
  const fit = () => graph.current?.zoomToFit(220, width < 550 ? 37 : 65)
  const radius = (node: Point) =>
    Math.min(11, (node.kind === 'group' ? 6 : 4) + Math.sqrt(node.weight) * 0.72)
  return (
    <>
      {!!width && !!height && (
        <ForceGraph2D<Point, Line>
          ref={graph}
          width={width}
          height={height}
          graphData={data}
          nodeLabel={() => ''}
          enableNodeDrag={!overview && !pathIds}
          linkLabel={() => ''}
          onRenderFramePre={() => {
            drawn.current = []
            labels.current = []
          }}
          onRenderFramePost={() => {
            const rank = (n: Point) =>
              n.id === hover ? 1e6 : n.id === selected ? 1e5 : marked.has(n.id) ? 1e4 : n.weight
            labels.current.sort((a, b) => rank(b.point) - rank(a.point)).forEach((l) => l.paint())
          }}
          nodeCanvasObject={(node, ctx, scale) => {
            const { x = 0, y = 0 } = node
            const r = radius(node)
            const active = marked.has(node.id) || node.id === selected || node.id === hover
            ctx.beginPath()
            ctx.arc(x, y, r, 0, 2 * Math.PI)
            ctx.fillStyle = partition.has(node.id) ? tint(partition.get(node.id)!) : colors[node.kind]
            ctx.fill()
            if (active) {
              ctx.beginPath()
              ctx.arc(x, y, r + 3 / scale, 0, 2 * Math.PI)
              ctx.strokeStyle = dark ? '#ffad85' : '#ab421f'
              ctx.lineWidth = 1.5 / scale
              ctx.stroke()
            }
            if (
              (active && marked.size < 12) ||
              node.id === hover ||
              overview ||
              (nodes.length <= 65 && node.weight >= 9 && scale > 0.35) ||
              pathIds ||
              (nodes.length <= 22 && scale >= 0.65) ||
              scale >= 1.65 ||
              node.kind === 'group'
            ) {
              labels.current.push({
                point: node,
                paint: () => {
                  const font = 11 / scale
                  ctx.font = `500 ${font}px system-ui`
                  const length = width < 550 ? 8 : overview ? 13 : 18
                  const label = node.name.length > length ? node.name.slice(0, length - 1) + '…' : node.name
                  const textWidth = ctx.measureText(label).width
                  const point = [r * scale + 3, -r * scale - 19, r * scale + 22]
                    .map((d) => ({ x: x * scale, y: y * scale + d, w: textWidth * scale }))
                    .find(
                      (p) =>
                        !drawn.current.some(
                          (q) => Math.abs(p.y - q.y) < 18 && Math.abs(p.x - q.x) < (p.w + q.w) / 2 + 7,
                        ),
                    )
                  if (!point) return
                  drawn.current.push(point)
                  const top = point.y / scale
                  ctx.fillStyle = dark ? '#182231eb' : '#ffffffeb'
                  ctx.fillRect(x - textWidth / 2 - 3 / scale, top, textWidth + 6 / scale, font + 5 / scale)
                  ctx.textAlign = 'center'
                  ctx.textBaseline = 'top'
                  ctx.fillStyle = dark ? '#e2ebf8' : '#253953'
                  ctx.fillText(label, x, top + 2 / scale)
                },
              })
            }
          }}
          nodePointerAreaPaint={(node, color, ctx) => {
            ctx.fillStyle = color
            ctx.beginPath()
            ctx.arc(node.x || 0, node.y || 0, radius(node) + 3, 0, 2 * Math.PI)
            ctx.fill()
          }}
          linkColor={(edge) =>
            edge.highlighted
              ? '#d16039'
              : edge.kind === 'personal'
                ? '#9663c5'
                : dark
                  ? '#637a9766'
                  : edge.count
                    ? '#7289a45c'
                    : '#8397b269'
          }
          linkWidth={(edge) =>
            edge.highlighted ? 2.4 : edge.count ? Math.min(4, Math.log2(edge.count + 1) * 0.6) : 1
          }
          linkDirectionalArrowColor={(edge) => (edge.highlighted ? '#c15428' : dark ? '#879bb4' : '#70839c')}
          linkDirectionalArrowLength={(edge) => (edge.count ? 0 : edge.highlighted ? 5 : 3)}
          linkDirectionalArrowRelPos={0.72}
          linkCurvature={0.12}
          onNodeClick={(node, event) => onSelect(node.id, event.ctrlKey || event.metaKey)}
          onNodeHover={(node) => setHover(node?.id)}
          onLinkClick={(edge) => onEdge(edge.id)}
          onEngineStop={fit}
          warmupTicks={35}
          cooldownTicks={65}
        />
      )}
      {!lasso && nodes.length >= 24 && (
        <MiniMap
          read={() => {
            const g = graph.current
            if (!g) return
            return {
              points: data.nodes.map((n) => ({ ...n, x: n.x || 0, y: n.y || 0 })),
              a: g.screen2GraphCoords(0, 0),
              b: g.screen2GraphCoords(width, height),
            }
          }}
          move={(x, y) => graph.current?.centerAt(x, y, 250)}
        />
      )}
      {hover && !lasso && (
        <Tip
          node={data.nodes.find((n) => n.id === hover)}
          count={data.nodes.find((n) => n.id === hover)?.weight || 0}
        />
      )}
      {lasso && (
        <Lasso
          points={() => data.nodes.map((n) => [n.id, graph.current!.graph2ScreenCoords(n.x || 0, n.y || 0)])}
          finish={finish}
        />
      )}
      <div className="map-controls" aria-label="图谱缩放">
        <button
          title="放大画布"
          onClick={() => {
            const g = graph.current
            if (g) g.zoom(g.zoom() * 1.35, 180)
          }}
        >
          <Plus size={16} />
        </button>
        <button
          title="缩小画布"
          onClick={() => {
            const g = graph.current
            if (g) g.zoom(g.zoom() / 1.35, 180)
          }}
        >
          <Minus size={16} />
        </button>
        <button title="适配画布" onClick={fit}>
          <Scan size={16} />
        </button>
      </div>
    </>
  )
}
