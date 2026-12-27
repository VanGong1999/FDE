import { useEffect, useState, useRef } from 'react'
import ForceGraph2D, { type ForceGraphMethods } from 'react-force-graph-2d'
import type { GraphNode, KnowledgeGraph } from '../types/graph'

export function ForceGraphPanel({
  graph,
  onOpen,
  width,
  height,
}: {
  graph: KnowledgeGraph
  onOpen: (path: string) => void
  width: number
  height: number
}) {
  const fgRef = useRef<ForceGraphMethods | null>(null)
  const [hovered, setHovered] = useState<GraphNode | null>(null)
  const highlightedTrackId = hovered?.type === 'track' ? hovered.id : hovered?.trackId
  const selectedNodeId = hovered?.id
  useEffect(() => {
    const id = window.setTimeout(() => {
      fgRef.current?.zoomToFit(400, 60)
    }, 200)
    return () => window.clearTimeout(id)
  }, [graph.nodes.length, width, height])

  return (
    <div className="relative h-full w-full overflow-hidden rounded-xl border border-line bg-[#0c0d14]">
      <div className="pointer-events-none absolute left-3 top-3 z-10 rounded-md border border-line bg-panel/80 px-2 py-1 font-mono text-[10px] tracking-[0.14em] text-muted backdrop-blur">
        {graph.nodes.length} 个节点
      </div>
      {width > 0 && height > 0 ? (
        <ForceGraph2D
          ref={fgRef}
          width={width}
          height={height}
          graphData={graph}
          backgroundColor="rgba(0,0,0,0)"
          nodeRelSize={5}
          linkColor={() => 'rgba(255,255,255,0.16)'}
          linkWidth={1}
          linkDirectionalParticles={0}
          linkDirectionalParticleWidth={1.2}
          cooldownTicks={80}
          warmupTicks={40}
          onNodeClick={(node) => {
            if (node.path) onOpen(node.path)
          }}
          onNodeHover={(node) => setHovered(node as GraphNode | null)}
          nodeCanvasObjectMode={() => 'replace'}
          nodeCanvasObject={(node, ctx, globalScale) => {
            const n = node as GraphNode & { x?: number; y?: number }
            const x = n.x ?? 0
            const y = n.y ?? 0
            const selected = n.id === selectedNodeId
            const related =
              highlightedTrackId &&
              (n.id === highlightedTrackId || n.trackId === highlightedTrackId || n.type === 'hub')
            const radius = Math.sqrt(n.val || 4) * 1.7
            const alpha = !highlightedTrackId || related || selected ? 1 : 0.22

            ctx.globalAlpha = alpha
            ctx.beginPath()
            ctx.arc(x, y, radius, 0, Math.PI * 2)
            ctx.fillStyle = n.color || '#4ee2c5'
            ctx.fill()

            if (selected || n.type === 'track' || n.type === 'hub') {
              ctx.strokeStyle = selected ? '#ffffff' : 'rgba(255,255,255,0.35)'
              ctx.lineWidth = selected ? 2 : 1
              ctx.stroke()
            }

            const label = n.name
            const fontSize = Math.max(10 / globalScale, 2.4)
            if ((n.type !== 'doc' || selected || globalScale > 1.4) && globalScale > 0.55) {
              ctx.font = `${n.type === 'hub' ? 600 : 500} ${fontSize}px JetBrains Mono, monospace`
              ctx.textAlign = 'center'
              ctx.textBaseline = 'top'
              ctx.fillStyle = selected ? '#ffffff' : 'rgba(232,232,232,0.85)'
              ctx.fillText(label.length > 14 ? `${label.slice(0, 14)}…` : label, x, y + radius + 2)
            }
            ctx.globalAlpha = 1
          }}
        />
      ) : null}
    </div>
  )
}
