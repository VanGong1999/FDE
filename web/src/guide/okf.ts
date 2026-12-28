import { strToU8, zipSync } from 'fflate'
import type { Artifact } from './research.ts'
import { edgeLabels, nodeLabels, type GraphNode, type GraphEdge } from '../types/graph.ts'
import { form, semanticType } from './provenance.ts'
import { checkSources } from './quality.ts'
import { indexEdges, neighbor } from './graph-model.ts'

export type BundleRequest = {
  catalog?: GraphNode[]
  nodes: GraphNode[]
  edges: GraphEdge[]
  files: Artifact[]
  privateData: boolean
  at: string
}
export function isPersonal(n: GraphNode) {
  return (
    ['memory', 'crystal', 'report', 'blog', 'thread', 'message'].includes(n.kind) ||
    (n.kind === 'revision' && !n.commit)
  )
}
const clean = (s: string) => s.replace(/[\r\n]+/g, ' ').replace(/[\\[\]*_`<>]/g, '\\$&')
const source = (n: GraphNode) =>
  n.path
    ? 'https://github.com/VanGong1999/FDE/blob/' +
      (n.history?.[0]?.sha || 'main') +
      '/' +
      n.path.split('/').map(encodeURIComponent).join('/')
    : undefined
async function key(id: string) {
  const bytes = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(id))
  return 'n' + Array.from(new Uint8Array(bytes).slice(0, 12), (b) => b.toString(16).padStart(2, '0')).join('')
}

export async function bundle(request: BundleRequest) {
  const { at, privateData } = request
  const files = new Map(request.files.map((a) => [a.id, a]))
  const nodes = request.nodes.filter((n) => privateData || !isPersonal(n))
  if (!nodes.length) throw Error('此范围仅包含个人内容，请调整导出范围。')
  const catalog = new Map((request.catalog ?? nodes).map((n) => [n.id, n]))
  const byId = new Map(nodes.map((n) => [n.id, n]))
  const ids = new Set(nodes.map((n) => n.id))
  const links = indexEdges(
    request.edges.filter(
      (e) => ids.has(e.source) && ids.has(e.target) && (privateData || e.kind !== 'personal'),
    ),
  )
  const output: Record<string, Uint8Array> = {}
  const write = (path: string, body: string) => {
    output[path] = strToU8(body + '\n')
  }
  const groups = new Map<string, string[]>()
  const paths = new Map<string, string>(),
    keys = new Map<string, string>()
  const allIds = new Set(nodes.flatMap((n) => [n.id, ...(files.get(n.id)?.sources.map((s) => s.id) || [])]))
  await Promise.all([...allIds].map(async (id) => keys.set(id, await key(id))))
  for (const n of nodes) {
    const group = n.is_crystal ? 'Crystal' : semanticType(n)
    const path = group + '/' + keys.get(n.id) + '.md'
    paths.set(n.id, path)
    if (!groups.has(group)) groups.set(group, [])
    groups.get(group)!.push('* [' + clean(n.name) + '](./' + keys.get(n.id) + '.md) - ' + nodeLabels[n.kind])
  }
  for (const n of nodes) {
    const artifact = files.get(n.id)
    const references = artifact?.sources || (n.path ? [n] : [])
    const sources = references.map((s) => ({
      id: keys.get(s.id),
      title: s.name,
      resource: s.id !== n.id && paths.has(s.id) ? '../' + paths.get(s.id) : source(s) || 'FDE · ' + s.name,
    }))
    const changed = artifact ? checkSources(artifact, catalog).length : 0
    const verified = artifact?.review && !changed
    const meta: Record<string, unknown> = {
      type: n.is_crystal ? 'Crystal' : semanticType(n),
      title: n.name,
      description: nodeLabels[n.kind] + ' · ' + n.name.replace(/\s+/g, ' '),
      tags: [form(n), nodeLabels[n.kind]],
      resource: source(n),
      generated: { by: 'process:fde-graph-export', at },
      sources: sources.length ? sources : undefined,
      verified: verified ? [{ by: 'human:local-reader', at: artifact!.review!.at }] : undefined,
      status: artifact ? (verified ? 'stable' : 'draft') : undefined,
      fde_id: n.id,
      fde_recorded: n.date,
      fde_reviewed: artifact?.review?.at,
    }
    const header = Object.entries(meta)
      .filter(([, v]) => v !== undefined)
      .map(([k, v]) => k + ': ' + JSON.stringify(v))
      .join('\n')
    const text = artifact?.body || n.abstract || ''
    const content = text
      .split('\n')
      .map((line) =>
        clean(line).replace(/\\\[(\d+)\\\]/g, (full, i) =>
          sources[+i - 1] ? '[^' + sources[+i - 1].id + ']' : full,
        ),
      )
      .join('\n')
    const related = (links.get(n.id) || []).map((e) => {
      const target = neighbor(e, n.id)
      return (
        '* ' +
        (e.source === n.id ? '→ ' : '← ') +
        clean(e.label || edgeLabels[e.kind]) +
        ' · [' +
        clean(byId.get(target)!.name) +
        '](../' +
        paths.get(target) +
        ') ' +
        clean(e.evidence)
      )
    })
    const notes = sources
      .map((s) => '[^' + s.id + ']: [' + clean(s.title) + '](' + s.resource + ')')
      .map((line, i) =>
        sources[i].resource.startsWith('FDE ·')
          ? '[^' + sources[i].id + ']: ' + clean(sources[i].title)
          : line,
      )
    write(
      paths.get(n.id)!,
      [
        '---',
        header,
        '---',
        '',
        '# ' + clean(n.name),
        '',
        content + (n.path ? ' [^' + keys.get(n.id) + ']' : ''),
        '',
        ...notes,
        '',
        ...(related.length ? ['## 关系', '', ...related] : []),
      ].join('\n'),
    )
  }
  for (const [group, items] of groups) write(group + '/index.md', '# ' + group + '\n\n' + items.join('\n'))
  write(
    'index.md',
    '---\nokf_version: "0.2"\n---\n\n# FDE 知识图谱\n\n' +
      [...groups]
        .map(([g, list]) => '* [' + g + '](./' + g + '/index.md) - ' + list.length + ' 个节点')
        .join('\n'),
  )
  write(
    'log.md',
    '# Directory Update Log\n\n## ' +
      at.slice(0, 10) +
      '\n\n* **Export**: FDE · ' +
      nodes.length +
      ' 个节点，' +
      (privateData ? '包含所选个人数据' : '排除个人数据') +
      '。',
  )
  return zipSync(output, { level: 5 })
}
