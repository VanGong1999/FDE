import type { GraphNode, GraphEdge } from '../types/graph'

export const colors: Record<GraphNode['kind'], string> = {
  group: '#5075ad',
  revision: '#867965',
  unit: '#20746c',
  topic: '#2d669e',
  message: '#8050a2',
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

export const graphHref = (id?: string) =>
  '?view=graph' +
  (id ? '&node=' + encodeURIComponent(id) : '') +
  (id && /^(revision|unit|topic|message):/.test(id) ? '&trace=1' : '')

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

// Co-mentions describe shared documentary evidence, not a causal relation.
export function conceptRelations(nodes: GraphNode[], edges: GraphEdge[]) {
  const index = new Map(nodes.map((n) => [n.id, n]))
  const mentions = new Map<string, Set<string>>()
  for (const e of edges) {
    if (e.kind !== 'mentions' || !index.get(e.source)?.path || index.get(e.target)?.kind !== 'concept')
      continue
    if (!mentions.has(e.source)) mentions.set(e.source, new Set())
    mentions.get(e.source)!.add(e.target)
  }
  const pairs = new Map<string, GraphEdge>()
  for (const [doc, concepts] of mentions) {
    const list = [...concepts].sort()
    for (let i = 0; i < list.length; i++)
      for (let j = i + 1; j < list.length; j++) {
        const source = list[i],
          target = list[j],
          id = JSON.stringify(['related', source, target])
        if (!pairs.has(id)) pairs.set(id, { id, source, target, kind: 'related', evidence: '', proof: [] })
        pairs.get(id)!.proof!.push(doc)
      }
  }
  for (const e of pairs.values()) {
    const dates = e
      .proof!.map((id) => index.get(id)?.date)
      .filter((x): x is string => !!x)
      .sort()
    e.date = dates[0]
    e.evidence =
      e.proof!.length +
      ' 篇文档共同提及' +
      (dates.length ? ' · 入库 ' + dates[0] + (dates.at(-1) !== dates[0] ? ' 至 ' + dates.at(-1) : '') : '')
  }
  return [...pairs.values()]
}

export function topicLinks(
  community: string,
  groups: { id: string; members: string[] }[],
  edges: GraphEdge[],
) {
  const group = new Map(groups.flatMap((c) => c.members.map((id) => [id, c.id] as const)))
  const entities = new Map<string, number>(),
    related = new Map<string, GraphEdge[]>()
  for (const e of edges) {
    const a = group.get(e.source),
      b = group.get(e.target)
    if (a === community && e.kind === 'mentions') entities.set(e.target, 1 + (entities.get(e.target) || 0))
    if (e.kind !== 'reference' || !a || !b || a === b || (a !== community && b !== community)) continue
    const other = a === community ? b : a
    if (!related.has(other)) related.set(other, [])
    related.get(other)!.push(e)
  }
  return {
    entities: [...entities].sort((a, b) => b[1] - a[1]),
    related: [...related].sort((a, b) => b[1].length - a[1].length),
  }
}
