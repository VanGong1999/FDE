import type { GraphNode, GraphEdge } from '../types/graph'

export const colors: Record<GraphNode['kind'], string> = {
  group: '#5075ad',
  memory: '#338584',
  crystal: '#c36816',
  report: '#5568b3',
  blog: '#486eac',
  thread: '#8750ab',
  concept: '#9d622a',
  article: '#357887',
  exercise: '#795aae',
  case: '#b44a43',
  template: '#458155',
  reference: '#5160a8',
}

export const graphHref = (id?: string) => '?view=graph' + (id ? '&node=' + encodeURIComponent(id) : '')

export function indexEdges(edges: GraphEdge[]) {
  const result = new Map<string, GraphEdge[]>()
  for (const edge of edges) {
    for (const id of [edge.source, edge.target]) {
      if (!result.has(id)) result.set(id, [])
      result.get(id)!.push(edge)
    }
  }
  return result
}

export function neighbor(edge: GraphEdge, from: string) {
  return edge.source === from ? edge.target : edge.source
}

export function searchNodes(nodes: GraphNode[], input: string) {
  const terms = input.trim().toLowerCase().split(/\s+/)
  return nodes
    .flatMap((node) => {
      const name = node.name.toLowerCase()
      const aliases = (node.aliases || []).map((alias) => alias.toLowerCase())
      const full = [name, ...aliases, node.section, node.path].join(' ').toLowerCase()
      if (!terms.every((term) => full.includes(term))) return []
      return [
        {
          node,
          rank:
            name === terms.join(' ') || aliases.includes(terms.join(' '))
              ? 0
              : terms.every((t) => name.includes(t))
                ? 1
                : terms.every((t) => aliases.some((alias) => alias.includes(t)))
                  ? 2
                  : 3,
        },
      ]
    })
    .sort((a, b) => a.rank - b.rank || Number(!!a.node.navigation) - Number(!!b.node.navigation))
    .map((r) => r.node)
}

export function shortestPath(index: Map<string, GraphEdge[]>, start: string, end: string, directed = false) {
  const queue = [start]
  const visited = new Map<string, { id: string; edge: GraphEdge } | null>([[start, null]])
  for (let i = 0; i < queue.length; i++) {
    const id = queue[i]
    if (id === end) {
      const nodes = [end]
      const edges: GraphEdge[] = []
      let step = visited.get(id)
      while (step) {
        nodes.unshift(step.id)
        edges.unshift(step.edge)
        step = visited.get(step.id)
      }
      return { nodes, edges }
    }
    for (const edge of index.get(id) || []) {
      if (directed && edge.source !== id) continue
      const next = neighbor(edge, id)
      if (visited.has(next)) continue
      visited.set(next, { id, edge })
      queue.push(next)
    }
  }
  return null
}

export function neighborhood(index: Map<string, GraphEdge[]>, start: string, depth: number, limit: number) {
  const ids = new Set([start])
  let frontier = [start]
  for (let level = 0; level < depth; level++) {
    const next = []
    for (const id of frontier) {
      const edges = (index.get(id) || []).toSorted(
        (a, b) => Number(a.kind === 'contains') - Number(b.kind === 'contains'),
      )
      for (const edge of edges) {
        const target = neighbor(edge, id)
        if (ids.has(target)) continue
        ids.add(target)
        if (ids.size >= limit) return ids
        next.push(target)
      }
    }
    frontier = next
  }
  return ids
}

export function tint(i: number) {
  return 'hsl(' + ((i * 137.508 + 206) % 360) + ' 60% 48%)'
}
