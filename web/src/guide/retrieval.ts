import type { GraphNode, GraphEdge } from '../types/graph.ts'
import { indexEdges, neighbor } from './graph-model.ts'

export type RequestData = {
  id: number
  historical?: boolean
  bodies?: Record<string, string>
  query: string
  nodes: GraphNode[]
  edges: GraphEdge[]
  type: string
  exclude: string
}
export type Match = { id: string; score: number; reason: string; snippet: string }
export function retrieve(
  { bodies: local, query, nodes, edges, type, exclude }: RequestData,
  bodies: Record<string, string>,
  scores = new Map<string, number>(),
) {
  const terms = [...new Set(query.toLowerCase().trim().split(/\s+/).filter(Boolean))]
  if (!terms.length) return []
  const found = new Map<string, Match>()
  const byId = new Map(nodes.map((n) => [n.id, n]))
  const links = indexEdges(edges)
  for (const n of nodes) {
    const name = n.name.toLowerCase()
    const meta = [n.section, n.path, ...(n.aliases || [])].join(' ').toLowerCase()
    const body = local?.[n.id] || (n.path && bodies[n.path]) || n.abstract?.toLowerCase() || ''
    const title = terms.every((t) => name.includes(t))
    const alias = terms.every((t) => meta.includes(t))
    if (!terms.every((t) => name.includes(t) || meta.includes(t) || body.includes(t))) continue
    const pos = terms
      .map((t) => body.indexOf(t))
      .filter((i) => i >= 0)
      .sort((a, b) => a - b)[0]
    const reason = [
      title ? '标题' : '',
      alias ? '别名或路径' : '',
      pos !== undefined ? '正文' : '',
      n.is_crystal ? '结晶' : '',
    ].filter(Boolean)
    const score =
      (name === terms.join(' ') ? 160 : title ? 110 : alias ? 85 : 55) +
      (pos !== undefined ? 10 : 0) +
      (n.is_crystal ? 12 : 0) +
      (n.navigation ? -20 : 0)
    found.set(n.id, {
      id: n.id,
      score,
      reason: reason.join(' · '),
      snippet:
        pos === undefined
          ? ''
          : body
              .slice(Math.max(0, pos - 20), pos + 65)
              .replace(/[#*>\x60]+/g, '')
              .replace(/\[([^\]]+)\]\([^)]*\)/g, '$1')
              .trim(),
    })
  }
  for (const [id, score] of scores) {
    const node = byId.get(id)
    if (!node) continue
    const prior = found.get(id)
    const label = '语义相似度 ' + score.toFixed(2)
    if (prior) {
      prior.score += score * 24
      prior.reason += ' · ' + label
    } else
      found.set(id, { id, score: 33 + score * 50, reason: label, snippet: node.abstract?.slice(0, 92) || '' })
  }
  const seeds = [...found.values()].sort((a, b) => b.score - a.score).slice(0, 12)
  for (const hit of seeds) {
    const seed = byId.get(hit.id)!
    for (const edge of links.get(hit.id) || []) {
      if (['contains', 'member', 'evolves', 'message'].includes(edge.kind)) continue
      const id = neighbor(edge, hit.id)
      if (!byId.has(id) || id === exclude) continue
      const other = found.get(id)
      if (other) {
        if (!other.reason.includes('关联')) {
          other.score += 5
          other.reason += ' · 关联'
        }
        continue
      }
      if (hit.score < 85) continue
      found.set(id, {
        id,
        score: 20 + hit.score / 12,
        reason: '关联 · ' + seed.name,
        snippet: edge.evidence.slice(0, 90),
      })
    }
  }
  return [...found.values()]
    .filter((x) => x.id !== exclude && (!type || byId.get(x.id)?.kind === type))
    .sort((a, b) => b.score - a.score)
}
