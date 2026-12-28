import { synthesis } from './quality.ts'
import { UndirectedGraph } from 'graphology'
import louvain from 'graphology-communities-louvain'
import { indexEdges, neighbor, shortestPath } from './graph-model.ts'
import { edgeLabels, type GraphNode, type GraphEdge, type KnowledgeGraph } from '../types/graph.ts'

export type Artifact = {
  id: string
  title: string
  body: string
  date: string
  kind: '结晶' | '报告' | '博客' | '笔记'
  sources: GraphNode[]
  community?: string
  anchor: string
  review?: { at: string; versions: Record<string, string> }
  versions?: { date: string; body: string }[]
}
export type Frame = {
  snapshot?: string
  summary?: string
  summaryIds?: string[]
  url: string
  ids: string[]
  selection: string[]
  community?: string
  anchor: string
  edges: string[]
  date: string
}
type Command = {
  edges?: string[]
  type: 'highlight_nodes' | 'highlight_path' | 'select_community'
  ids: string[]
}
export type Turn = {
  previous?: { id: string; title: string }[]
  model?: string
  frame: Frame
  question: string
  answer: string
  commands: Command[]
  sources: GraphNode[]
  draft?: Artifact
}
export type Thread = { id: string; title: string; turns: Turn[] }
export function read<T>(key: string): T[] {
  try {
    const a = JSON.parse(localStorage.getItem(key) || '[]')
    return Array.isArray(a) ? a : []
  } catch {
    return []
  }
}
export { key as filesKey } from './archive.ts'
export const threadsKey = 'fde-investigations-v1'
export function augment(base: KnowledgeGraph, files: Artifact[], threads: Thread[]): KnowledgeGraph {
  const nodes = [...base.nodes],
    edges = [...base.edges]
  for (const a of files) {
    nodes.push({
      id: a.id,
      name: a.title,
      date: a.date.slice(0, 10),
      kind: ({ 报告: 'report', 博客: 'blog', 笔记: 'memory', 结晶: 'crystal' } as const)[a.kind],
      is_crystal: a.kind === '结晶',
      sourceUrl: a.kind === '笔记' ? a.sources[0]?.sourceUrl || a.sources[0]?.path : undefined,
      section: a.kind,
      abstract: a.body.slice(0, 500),
    })
    for (const n of a.sources)
      edges.push({
        id: a.id + '#' + n.id,
        source: a.id,
        target: n.id,
        kind: 'reference',
        label: '证据',
        evidence: n.abstract || n.name,
      })
    for (const n of base.nodes)
      if (a.body.includes('[[' + n.name + ']]') && !a.sources.some((s) => s.id === n.id))
        edges.push({
          id: a.id + '@' + n.id,
          source: a.id,
          target: n.id,
          kind: 'mentions',
          evidence: '[[' + n.name + ']]',
        })
  }
  for (const t of threads) {
    nodes.push({
      id: t.id,
      name: '调查 · ' + t.title,
      kind: 'thread',
      section: '会话',
      date: t.turns[0].frame.date.slice(0, 10),
    })
    for (const id of new Set(t.turns.flatMap((v) => [...v.frame.selection, ...v.sources.map((s) => s.id)])))
      edges.push({
        id: t.id + '#' + id,
        source: t.id,
        target: id,
        kind: 'reference',
        label: '调查记录',
        evidence: t.title,
      })
  }
  const ids = new Set(nodes.map((n) => n.id))
  return {
    nodes,
    edges: edges.filter((e) => ids.has(e.source) && ids.has(e.target) && e.source !== e.target),
    communities: base.communities,
  }
}
export function partitionGraph(nodes: GraphNode[], edges: GraphEdge[]) {
  const g = new UndirectedGraph()
  nodes.forEach((n) => g.addNode(n.id))
  for (const e of edges)
    if (e.kind !== 'contains' && g.hasNode(e.source) && g.hasNode(e.target) && !g.hasEdge(e.source, e.target))
      g.addEdge(e.source, e.target)
  const groups = louvain(g, { randomWalk: false })
  return new Map(nodes.filter((n) => g.degree(n.id)).map((n) => [n.id, groups[n.id]]))
}
export function pageRank(ids: string[], edges: GraphEdge[]) {
  const index = indexEdges(edges)
  let scores = new Map(ids.map((id) => [id, 1 / ids.length]))
  for (let i = 0; i < 35; i++) {
    const rest = ids.reduce((s, id) => s + (index.has(id) ? 0 : scores.get(id)!), 0)
    const next = new Map(ids.map((id) => [id, (0.15 + 0.85 * rest) / ids.length]))
    for (const [id, list] of index)
      for (const edge of list) {
        const target = neighbor(edge, id)
        next.set(target, next.get(target)! + (0.85 * scores.get(id)!) / list.length)
      }
    scores = next
  }
  return scores
}
export function independent(nodes: GraphNode[]) {
  const seen = new Set<string>()
  return nodes.filter((n) => {
    if ((!n.path && n.kind !== 'memory') || n.navigation) return false
    const key = n.sourceUrl?.split(/[?#]/)[0].replace(/\/$/, '') || n.path || n.id
    if (seen.has(key)) return false
    seen.add(key)
    return true
  })
}
export function investigate(
  question: string,
  frame: Frame,
  nodes: GraphNode[],
  edges: GraphEdge[],
  threads: Thread[],
  directed = false,
): Turn {
  const map = new Map(nodes.map((n) => [n.id, n]))
  const name = (id: string) => map.get(id)?.name || id
  const ids = frame.ids
  const tokens = question.toLowerCase().match(/[a-z0-9]+|[一-龥]+/g) || []
  const phrases = tokens.flatMap((token) =>
    /[一-龥]/.test(token)
      ? Array.from({ length: token.length - 1 }, (_, i) => token.slice(i, i + 2))
      : [token],
  )
  const matches = nodes
    .map((n) => {
      const title = (n.name + ' ' + (n.aliases || []).join(' ')).toLowerCase()
      const score = phrases.reduce(
        (total, p) => total + (title.includes(p) ? 4 : n.abstract?.toLowerCase().includes(p) ? 1 : 0),
        0,
      )
      return { id: n.id, score }
    })
    .filter((x) => x.score > 0)
    .sort((a, b) => b.score - a.score)
  const named = nodes
    .filter((n) => n.name.length >= 2 && question.toLowerCase().includes(n.name.toLowerCase()))
    .sort((a, b) => question.indexOf(a.name) - question.indexOf(b.name))
  const general =
    /^(主题概览|最短路径|矛盾与演化|桥接节点|来源证据|历史会话|生成结晶|起草报告|博客草稿)$/.test(question)
  const focus =
    !general && named.length
      ? named.map((n) => n.id)
      : frame.selection.length
        ? frame.selection
        : !general && matches.length
          ? matches.slice(0, 4).map((m) => m.id)
          : ids
  const chosen = new Set(focus)
  const index = indexEdges(edges)
  const adjacent = new Set([
    ...focus,
    ...focus.flatMap((id) => (index.get(id) || []).map((e) => neighbor(e, id))),
  ])
  const rank = pageRank(ids, edges)
  const sorted = [...adjacent].sort((a, b) => rank.get(b)! - rank.get(a)!)
  const candidates = sorted.map((id) => map.get(id)!).filter(Boolean)
  const linked = (frame.summaryIds || []).map((id) => map.get(id)!).filter(Boolean)
  const matching = focus.map((id) => map.get(id)!).filter(Boolean)
  const sources = independent([
    ...linked,
    ...(frame.selection.length <= 10 ? matching : []),
    ...candidates,
  ]).slice(0, 7)
  const commands: Command[] = [{ type: 'highlight_nodes', ids: frame.selection }]
  const relation = (e: GraphEdge) =>
    name(e.source) +
    ' → ' +
    name(e.target) +
    ' · ' +
    (e.label || edgeLabels[e.kind]) +
    ' · ' +
    e.evidence +
    (e.date ? ' (' + e.date + ')' : '')
  const relevant = edges.filter((e) => chosen.has(e.source) || chosen.has(e.target))
  let answer = '',
    draft: Artifact | undefined,
    lit = sorted.slice(0, 5)
  let previousLinks: Turn['previous']
  const wantsSource = /来源|证据|出自|依据|source|evidence/i.test(question)
  const kind =
    wantsSource && !/生成|撰写|起草|写一|draft|create/i.test(question)
      ? null
      : /结晶|crystal/i.test(question)
        ? '结晶'
        : /博客|blog/i.test(question)
          ? '博客'
          : /报告|简报|草稿|brief|report/i.test(question)
            ? '报告'
            : null
  if (kind) {
    if (!sources.length || (kind === '结晶' && sources.length < 3))
      answer =
        '当前选区及邻居有 ' +
        sources.length +
        ' 个独立文档来源。结晶至少需要 3 个，报告至少需要 1 个。请展开邻居或选择社群。'
    else {
      const title = (frame.anchor || name(focus[0])) + ' · ' + kind
      const heading =
        kind === '博客'
          ? '从「' + sources[0].name + '」开始，哪些线索值得继续追问？'
          : kind === '报告'
            ? '调查范围与依据'
            : '主题提要'
      const body = [
        heading,
        frame.summary || '',
        '围绕 ' +
          focus
            .slice(0, 3)
            .map((id) => '[[' + name(id) + ']]')
            .join('、') +
          '，从 ' +
          sources.length +
          ' 篇文档梳理关键线索。',
        synthesis(sources, edges),
        ...sources.map(
          (s, i) =>
            '[' +
            (i + 1) +
            '] [[' +
            s.name +
            ']]\n' +
            (s.abstract || relevant.find((e) => e.source === s.id || e.target === s.id)?.evidence || s.name),
        ),
        '关联依据\n' +
          relevant
            .filter((e) => sources.some((s) => s.id === e.source || s.id === e.target))
            .slice(0, 4)
            .map(relation)
            .join('\n'),
      ]
        .filter(Boolean)
        .join('\n\n')
      draft = {
        id: 'local:' + crypto.randomUUID(),
        title,
        body,
        date: frame.date,
        kind,
        sources,
        anchor: frame.anchor,
        community: frame.community,
      }
      lit = sources.map((s) => s.id)
      answer = '已生成可编辑草稿。请核对以下来源后保存。'
    }
  } else if (/路径|path/i.test(question)) {
    const path = focus.length === 2 ? shortestPath(index, focus[0], focus[1], directed) : null
    if (path) {
      answer = path.nodes
        .map(
          (id, i) =>
            name(id) +
            (path.edges[i]
              ? ' → ' + (path.edges[i].source === id ? '' : '逆向 · ') + path.edges[i].evidence
              : ''),
        )
        .join('\n')
      lit = path.nodes
      commands.push({ type: 'highlight_path', ids: lit, edges: path.edges.map((e) => e.id) })
    } else
      answer = focus.length === 2 ? '当前画布内没有可达路径。可在详情中查找全图路径。' : '请先多选两个节点。'
  } else if (/矛盾|演化|版本|冲突|contradict|evol/i.test(question)) {
    const chain = new Set(focus)
    const changes = edges.filter(
      (e) =>
        e.kind === 'evolves' ||
        /替代|补充|佐证|反驳|冲突|replaces|enriches|confirms|challenges/i.test(e.label || ''),
    )
    for (const id of chain)
      for (const e of changes) if (e.source === id || e.target === id) chain.add(neighbor(e, id))
    const found = changes.filter((e) => chain.has(e.source))
    lit = [...chain]
    answer = [
      found.length
        ? found.map(relation).join('\n')
        : '当前可见版本链没有显式标注的分歧。提交差异需核对原文。',
      ...[...chain]
        .map((id) => map.get(id)!)
        .filter((n) => n?.history)
        .slice(0, 5)
        .map(
          (n) =>
            n.name +
            ' · ' +
            n
              .history!.filter((h) => h.date <= (new URLSearchParams(frame.url).get('until') || frame.date))
              .map((h) => h.date + ' ' + h.sha.slice(0, 7))
              .join(' ← '),
        ),
    ].join('\n')
  } else if (/概念共现|相关概念|时序关系|relates_to/i.test(question)) {
    const relations = relevant
      .filter((e) => e.kind === 'related')
      .sort((a, b) => (a.date || '').localeCompare(b.date || ''))
    lit = [...new Set(relations.flatMap((e) => [e.source, e.target]))]
    answer =
      relations.map((e) => name(e.source) + ' ↔ ' + name(e.target) + ' · ' + e.evidence).join('\n') ||
      '当前范围没有共同提及的概念。'
    const evidence = new Set(relations.flatMap((e) => e.proof || []))
    sources.splice(0, sources.length, ...candidates.filter((n) => evidence.has(n.id)))
  } else if (/会话|调查记录|thread/i.test(question)) {
    const previous = threads.filter((t) =>
      t.turns.some(
        (v) => v.frame.selection.some((id) => chosen.has(id)) || v.sources.some((s) => chosen.has(s.id)),
      ),
    )
    previousLinks = previous.map(({ id, title }) => ({ id, title }))
    answer = previous.map((t) => t.title + ' · ' + t.turns.length + ' 轮').join('\n') || '尚无相关调查。'
    lit = previous.map((t) => t.id).filter((id) => map.has(id))
  } else if (/社群成员|所属社群|社区成员|community membership/i.test(question)) {
    const groups = partitionGraph(nodes, edges)
    const own = new Set(focus.map((id) => groups.get(id)).filter((i) => i !== undefined))
    lit = ids.filter((id) => own.has(groups.get(id)!))
    answer =
      [...own]
        .map((i) => {
          const members = lit.filter((id) => groups.get(id) === i).sort((a, b) => rank.get(b)! - rank.get(a)!)
          return (
            '社群 ' +
            (i! + 1) +
            ' · ' +
            members.length +
            ' 个成员 · ' +
            members.slice(0, 6).map(name).join('、')
          )
        })
        .join('\n') || '当前子图没有可识别的社群。'
    commands.push({ type: 'select_community', ids: lit })
  } else if (/桥|bridge/i.test(question)) {
    const groups = partitionGraph(nodes, edges)
    const cross = sorted
      .map((id) => ({
        id,
        count: new Set(
          (index.get(id) || [])
            .map((e) => groups.get(neighbor(e, id)))
            .filter((g) => g !== undefined && g !== groups.get(id)),
        ).size,
      }))
      .filter((x) => x.count)
      .sort((a, b) => b.count - a.count)
      .slice(0, 6)
    lit = cross.map((x) => x.id)
    answer =
      cross.map((x) => name(x.id) + ' · 连接其他 ' + x.count + ' 个社群').join('\n') ||
      '当前范围没有跨社群连接。'
  } else if (wantsSource) {
    const evidence = relevant.filter(
      (e) => e.kind === 'derived' || e.label === '证据' || e.kind === 'mentions' || e.kind === 'reference',
    )
    const refs = independent(
      evidence.flatMap((e) => [map.get(e.source)!, map.get(e.target)!]).filter((n) => n && !chosen.has(n.id)),
    )
    const selectedRefs = refs.length ? refs : sources
    lit = selectedRefs.map((n) => n.id)
    answer = selectedRefs.length
      ? selectedRefs
          .map(
            (n, i) =>
              '[' +
              (i + 1) +
              '] ' +
              n.name +
              ' · ' +
              (evidence.find((e) => e.source === n.id || e.target === n.id)?.evidence ||
                n.abstract ||
                n.path),
          )
          .join('\n')
      : '当前范围没有可核查的文档来源。'
    sources.splice(0, sources.length, ...selectedRefs)
  } else if (/关系|邻居|neighbor|详情/i.test(question)) {
    answer = [
      ...focus.slice(0, 4).map((id) => name(id) + ' · ' + (map.get(id)?.abstract || '')),
      ...relevant.slice(0, 10).map(relation),
    ].join('\n')
  } else if (!general && matches.length && !/主题|概括|中心|总结|rank|cluster/i.test(question)) {
    const hits = matches.filter((x) => adjacent.has(x.id)).slice(0, 5)
    lit = hits.map((x) => x.id)
    answer =
      hits
        .map(
          ({ id }) =>
            name(id) +
            ' · ' +
            (map.get(id)?.abstract ||
              relevant.find((e) => e.source === id || e.target === id)?.evidence ||
              '查看节点关系'),
        )
        .join('\n\n') || '当前选区未找到匹配证据。'
  } else if (
    !general &&
    !matches.length &&
    !/主题|概括|中心|总结|rank|cluster|what is going on|这里|这组/i.test(question)
  ) {
    answer = '当前画布没有直接匹配的证据。请尝试文档标题、概念别名或切换选区。'
    lit = []
  } else {
    answer = [
      frame.summary || '',
      candidates.some((n) => n.kind === 'concept')
        ? '关键概念 · ' +
          candidates
            .filter((n) => n.kind === 'concept')
            .slice(0, 6)
            .map((n) => n.name)
            .join('、')
        : '',
      '当前范围有 ' + adjacent.size + ' 个节点，' + relevant.length + ' 条直接关系。按画布 PageRank 排序',
      ...lit.map((id) => name(id) + ' · ' + (rank.get(id)! * 100).toFixed(2) + '%'),
      ...sources.slice(0, 3).map((s, i) => '[' + (i + 1) + '] ' + (s.abstract || s.name)),
    ].join('\n')
    if (frame.anchor) commands.push({ type: 'select_community', ids: focus })
  }
  if (!commands.some((c) => c.type === 'highlight_path')) commands.push({ type: 'highlight_nodes', ids: lit })
  return {
    frame,
    question,
    previous: previousLinks,
    answer,
    commands,
    sources:
      draft || wantsSource
        ? sources
        : [...new Set([...sources, ...lit.map((id) => map.get(id)!).filter(Boolean)])].slice(0, 15),
    draft,
  }
}
