import { edgeLabels, nodeLabels, type GraphEdge, type GraphNode } from '../types/graph.ts'

export type Frozen = {
  nodes: GraphNode[]
  lines: (GraphEdge & { highlighted: boolean; count?: number })[]
  groups: [string, number][]
  path?: string[]
}

export async function pack(value: Frozen) {
  const stream = new Blob([JSON.stringify(value, (k, v) => (k === 'near' ? undefined : v))])
    .stream()
    .pipeThrough(new CompressionStream('gzip'))
  const bytes = new Uint8Array(await new Response(stream).arrayBuffer())
  let binary = ''
  for (let i = 0; i < bytes.length; i += 8192) binary += String.fromCharCode(...bytes.subarray(i, i + 8192))
  return btoa(binary)
}

export async function unpack(encoded: string): Promise<Frozen> {
  const bytes = Uint8Array.from(atob(encoded), (c) => c.charCodeAt(0))
  const stream = new Blob([bytes]).stream().pipeThrough(new DecompressionStream('gzip'))
  const reader = stream.getReader()
  const decoder = new TextDecoder()
  let text = '',
    size = 0
  while (true) {
    const { done, value } = await reader.read()
    if (done) break
    size += value.length
    if (size > 10000000) {
      await reader.cancel()
      throw Error('快照过大')
    }
    text += decoder.decode(value, { stream: true })
  }
  const data: Frozen = JSON.parse(text + decoder.decode())
  const str = (v: unknown) => typeof v === 'string'
  const opt = (v: unknown) => v === undefined || str(v)
  const ids = new Set(data.nodes.map((n) => n.id))
  if (
    ids.size !== data.nodes.length ||
    ids.size > 5000 ||
    data.lines.length > 40000 ||
    !data.nodes.every(
      (n) =>
        str(n.id) &&
        str(n.name) &&
        str(n.kind) &&
        Object.hasOwn(nodeLabels, n.kind) &&
        [n.path, n.section, n.date, n.abstract, n.sourceUrl, n.group, n.origin, n.commit].every(opt) &&
        (!n.aliases || (Array.isArray(n.aliases) && n.aliases.every(str))) &&
        (!n.history || (Array.isArray(n.history) && n.history.every((h) => str(h.date) && str(h.sha)))),
    ) ||
    !data.lines.every(
      (e) =>
        str(e.id) &&
        (!e.proof || (Array.isArray(e.proof) && e.proof.every(str))) &&
        str(e.evidence) &&
        opt(e.label) &&
        opt(e.date) &&
        ids.has(e.source) &&
        ids.has(e.target) &&
        e.source !== e.target &&
        str(e.kind) &&
        Object.hasOwn(edgeLabels, e.kind) &&
        (!e.count || Number.isFinite(e.count)),
    ) ||
    !data.groups.every(([id, i]) => ids.has(id) && Number.isInteger(i)) ||
    (data.path && (!Array.isArray(data.path) || !data.path.every((id) => ids.has(id))))
  )
    throw Error('无效的图谱快照')
  return data
}
