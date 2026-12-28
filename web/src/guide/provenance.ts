import type { GraphEdge, GraphNode, KnowledgeGraph } from '../types/graph.ts'
import type { Artifact, Thread } from './research.ts'

// Content categories remain available as subtypes of the shared knowledge model.
export function semanticType(node: GraphNode) {
  switch (node.kind) {
    case 'concept':
      return 'Entity'
    case 'group':
    case 'topic':
      return 'Community'
    case 'thread':
      return 'Thread'
    case 'message':
      return 'Message'
    case 'revision':
      return 'Revision'
    case 'memory':
    case 'crystal':
    case 'unit':
      return 'Memory'
    default:
      return 'Source'
  }
}
export function form(node: GraphNode) {
  if (node.is_crystal) return 'Crystal'
  return ['Memory', 'Entity', 'Community'].includes(semanticType(node)) ? 'Unit' : 'Trace'
}
export function provenance(
  graph: KnowledgeGraph,
  files: Artifact[],
  threads: Thread[],
  until = '',
): KnowledgeGraph {
  const nodes = [...graph.nodes],
    edges: GraphEdge[] = []
  const ids = new Set(nodes.map((n) => n.id))
  function add(n: GraphNode) {
    if (!ids.has(n.id)) {
      ids.add(n.id)
      nodes.push(n)
    }
  }
  function connect(source: string, target: string, kind: GraphEdge['kind'], evidence: string, date?: string) {
    if (!ids.has(source) || !ids.has(target) || source === target) return
    edges.push({ id: JSON.stringify([kind, source, target]), source, target, kind, evidence, date })
  }
  for (const doc of graph.nodes) {
    if (!doc.path || doc.navigation) continue
    const history = (doc.history || []).filter((h) => !until || h.date <= until)
    let next = doc.id
    for (const h of history) {
      const id = 'revision:' + doc.id + '@' + h.sha
      add({
        id,
        kind: 'revision',
        name: doc.name + ' · ' + h.sha.slice(0, 7),
        date: h.date,
        origin: doc.id,
        commit: h.sha,
      })
      connect(id, next, 'evolves', next === doc.id ? '文档最新入库版本' : '后续修订', h.date)
      next = id
    }
    if (doc.abstract) {
      const id = 'unit:' + doc.id
      add({
        id,
        kind: 'unit',
        origin: doc.id,
        name: '摘录 · ' + doc.name,
        abstract: doc.abstract,
        date: doc.date,
      })
      connect(id, doc.id, 'derived', doc.abstract, doc.date)
    }
  }
  for (const c of graph.communities) {
    const id = 'topic:' + c.id
    add({
      id,
      kind: 'topic',
      origin: c.id,
      name: '主题 · ' + c.name,
      abstract: c.sources?.every((s) => ids.has(s)) ? c.summary : undefined,
    })
    for (const member of c.members) connect(member, id, 'member', c.name)
  }
  for (const file of files) {
    if (!ids.has(file.id)) continue
    if (file.community)
      connect(file.id, 'topic:' + file.community, 'member', '调查主题', file.date.slice(0, 10))
    let next = file.id
    for (const version of file.versions || []) {
      const date = version.date.slice(0, 10)
      if (until && date > until) continue
      const id = 'revision:' + file.id + '@' + version.date
      add({
        id,
        kind: 'revision',
        origin: file.id,
        name: file.title + ' · ' + version.date.slice(0, 16),
        abstract: version.body,
        date,
      })
      connect(id, next, 'evolves', '修改前的内容', date)
      next = id
    }
  }
  for (const t of threads) {
    if (!ids.has(t.id)) continue
    t.turns.forEach((v, i) => {
      const date = v.frame.date.slice(0, 10)
      if (until && date > until) return
      const id = 'message:' + t.id + '#' + i
      add({
        id,
        kind: 'message',
        origin: t.id,
        date,
        name: '第 ' + (i + 1) + ' 轮 · ' + v.question.slice(0, 50),
        abstract: v.answer,
      })
      connect(id, t.id, 'message', v.question, date)
      for (const s of v.sources) connect(id, s.id, 'reference', s.name, date)
      if (v.draft) connect(v.draft.id, id, 'derived', v.question, date)
    })
  }
  edges.push(...graph.edges.map((e) => (e.label === '证据' ? { ...e, kind: 'derived' as const } : e)))
  return { nodes, edges, communities: graph.communities }
}
