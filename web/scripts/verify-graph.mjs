import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import { indexEdges, neighborhood, searchNodes, shortestPath } from '../src/guide/graph-model.ts'

const read = (file) => JSON.parse(readFileSync('public/' + file, 'utf8'))
const graph = read('connections.json')
const pages = read('library.json').flatMap((group) => group.items)
const nodes = new Map(graph.nodes.map((node) => [node.id, node]))
assert.equal(nodes.size, graph.nodes.length)
assert.deepEqual(
  graph.nodes
    .filter((node) => node.path)
    .map((node) => node.path)
    .sort(),
  pages.map((page) => page.path).sort(),
)
const ids = new Set()
for (const edge of graph.edges) {
  assert.ok(!ids.has(edge.id) && edge.source !== edge.target && edge.evidence, edge.id)
  assert.ok(nodes.has(edge.source) && nodes.has(edge.target), edge.id)
  ids.add(edge.id)
}
const membership = graph.edges.filter(({ kind }) => kind === 'contains')
assert.equal(new Set(membership.map((edge) => edge.target)).size, pages.length)
const references = graph.edges.filter(({ kind }) => kind === 'reference')
const corpus = new Map()
for (const edge of references) {
  if (!corpus.has(edge.source)) corpus.set(edge.source, readFileSync('../' + edge.source, 'utf8').split('\n'))
  const line = Number(edge.evidence.match(/^第 (\d+) 行/)?.[1])
  assert.match(corpus.get(edge.source)[line - 1] || '', /\[|https?:\/\//, edge.id)
}
const communityMembers = graph.communities.flatMap((c) => c.members)
assert.equal(communityMembers.length, new Set(communityMembers).size)
assert.ok(graph.communities.length > 1 && communityMembers.every((id) => nodes.get(id)?.path))
assert.equal(searchNodes(graph.nodes, '检索增强生成')[0].id, 'concept:RAG')
const example = graph.edges.find((e) => e.kind === 'example')
const traversal = indexEdges(graph.edges.filter((e) => e.kind !== 'contains'))
assert.deepEqual(shortestPath(traversal, example.source, example.target).nodes, [
  example.source,
  example.target,
])
const fixture = indexEdges([
  { id: 'a', source: 'a', target: 'b', kind: 'reference', evidence: 'test' },
  { id: 'b', source: 'b', target: 'c', kind: 'reference', evidence: 'test' },
])
assert.deepEqual(shortestPath(fixture, 'c', 'a').nodes, ['c', 'b', 'a'])
assert.equal(shortestPath(fixture, 'c', 'a', true), null)
assert.equal(shortestPath(fixture, 'a', 'absent'), null)
assert.deepEqual([...neighborhood(fixture, 'a', 1, 65)], ['a', 'b'])
assert.deepEqual([...neighborhood(fixture, 'a', 2, 65)], ['a', 'b', 'c'])
assert.ok(neighborhood(traversal, 'concept:RAG', 2, 65).size <= 65)
console.log({
  documents: pages.length,
  nodes: nodes.size,
  references: references.length,
  edges: ids.size,
  communities: graph.communities.length,
})

const { augment, independent, investigate, pageRank, partitionGraph } = await import(
  '../src/guide/research.ts'
)
const topics = read('topics.json')
assert.equal(topics.topics.length, graph.communities.length)
for (const n of graph.nodes.filter((n) => n.path)) {
  assert.match(n.date, /^\d{4}-\d{2}-\d{2}$/)
  assert.ok(n.history.some((h) => h.date === n.date))
}
for (const c of graph.communities.filter((c) => c.summary)) {
  assert.ok(c.sources.every((id) => c.members.includes(id)))
  assert.ok(c.summary.length >= 30)
}
const sample = ['a', 'b', 'c'].map((id) => ({ id, path: id, name: id, kind: 'article' }))
const relationships = [
  { id: '1', source: 'a', target: 'b', label: '替代', kind: 'personal', evidence: '更新' },
  { id: '2', source: 'b', target: 'c', kind: 'personal', label: '反驳', evidence: '分歧' },
]
const frame = {
  date: '2026-12-27',
  ids: ['a', 'b', 'c'],
  selection: ['a', 'c'],
  edges: ['1', '2'],
  anchor: 'test',
  url: '?view=graph',
}
const run = (q) => investigate(q, frame, sample, relationships, [])
assert.deepEqual(run('最短路径').commands.at(-1).ids, ['a', 'b', 'c'])
assert.match(run('演化').answer, /反驳/)
assert.ok(pageRank(frame.ids, relationships).get('b') > pageRank(frame.ids, relationships).get('a'))
assert.equal(partitionGraph(sample, relationships).size, 3)
assert.equal(independent([...sample, ...sample]).length, 3)
assert.equal(
  investigate(
    '结晶',
    { ...frame, ids: ['a', 'b'], selection: [] },
    sample.slice(0, 2),
    relationships.slice(0, 1),
    [],
  ).draft,
  undefined,
)
const result = run('生成结晶')
assert.equal(result.draft.sources.length, 3)
const local = augment(
  { nodes: sample, edges: [], communities: [] },
  [result.draft],
  [{ id: 'thread:test', title: 'test', turns: [result] }],
)
assert.ok(local.nodes.some((n) => n.is_crystal))
assert.equal(local.edges.filter((e) => e.source === result.draft.id).length, 3)
console.log(
  'Offline investigation checks passed · ' +
    topics.topics.filter((c) => c.summary).length +
    ' local summaries',
)

// Portable replay must retain the original evidence even after the live graph changes.
const { pack, unpack } = await import('../src/guide/snapshot.ts')
const frozen = {
  nodes: sample,
  lines: relationships.map((e) => ({ ...e, highlighted: false })),
  groups: [['a', 1]],
  path: ['a', 'b', 'c'],
}
const snapshot = await pack(frozen)
assert.deepEqual(await unpack(snapshot), frozen)
await assert.rejects(() => unpack('bad data'))
await assert.rejects(async () => unpack(await pack({ ...frozen, nodes: sample.slice(1) })))
assert.deepEqual(run('最短路径').commands.at(-1).edges, ['1', '2'])
assert.equal(run('社群成员').commands[1].type, 'select_community')
const crystal = local.nodes.find((n) => n.is_crystal)
const sourceCheck = investigate(
  '结晶的依据和来源是什么？',
  { ...frame, ids: local.nodes.map((n) => n.id), selection: [crystal.id] },
  local.nodes,
  local.edges,
  [],
)
assert.equal(sourceCheck.draft, undefined)
assert.deepEqual(sourceCheck.sources.map((n) => n.id).sort(), frame.ids)
const fullSnapshot = await pack({ nodes: graph.nodes, lines: graph.edges, groups: [] })
assert.deepEqual((await unpack(fullSnapshot)).lines, graph.edges)
console.log('Replay verified for ' + graph.nodes.length + ' nodes, encoded size ' + fullSnapshot.length)
const { topicLinks, conceptRelations } = await import('../src/guide/graph-model.ts')
const concepts = conceptRelations(graph.nodes, graph.edges)
assert.ok(concepts.length > 0)
for (const pair of concepts) {
  assert.equal(pair.proof.length, new Set(pair.proof).size)
  for (const doc of pair.proof) {
    assert.ok(
      [pair.source, pair.target].every((target) =>
        graph.edges.some((e) => e.source === doc && e.target === target && e.kind === 'mentions'),
      ),
    )
  }
  assert.equal(pair.date, pair.proof.map((id) => nodes.get(id).date).sort()[0])
}
for (const group of graph.communities) {
  const { related, entities } = topicLinks(group.id, graph.communities, graph.edges)
  for (const [id, total] of entities)
    assert.equal(
      total,
      graph.edges.filter((e) => e.kind === 'mentions' && e.target === id && group.members.includes(e.source))
        .length,
    )
  for (const [id, refs] of related) {
    const other = graph.communities.find((c) => c.id === id)
    assert.ok(
      refs.every(
        (e) =>
          (group.members.includes(e.source) && other.members.includes(e.target)) ||
          (group.members.includes(e.target) && other.members.includes(e.source)),
      ),
    )
  }
}
console.log('Verified ' + concepts.length + ' co-mentions with documentary evidence')

const { provenance, form, semanticType } = await import('../src/guide/provenance.ts')
const traces = provenance(graph, [], [])
const traceIds = new Set(traces.nodes.map((n) => n.id))
assert.equal(traceIds.size, traces.nodes.length)
assert.equal(
  traces.nodes.filter((n) => n.kind === 'revision').length,
  graph.nodes.filter((n) => !n.navigation).reduce((sum, n) => sum + (n.history?.length || 0), 0),
)
assert.ok(
  traces.edges.every((e) => traceIds.has(e.source) && traceIds.has(e.target) && e.source !== e.target),
)
assert.equal(
  traces.nodes.filter((n) => n.kind === 'unit').length,
  graph.nodes.filter((n) => n.path && !n.navigation && n.abstract).length,
)
for (const n of traces.nodes.filter((n) => n.kind === 'unit'))
  assert.equal(nodes.get(n.origin).abstract, n.abstract)
const traceThread = { id: 'thread:test', title: 'test', turns: [result] }
const localTraces = provenance(local, [result.draft], [traceThread])
assert.ok(
  localTraces.edges.some(
    (e) => e.source === result.draft.id && e.target === 'message:thread:test#0' && e.kind === 'derived',
  ),
)
assert.equal(new Set([...traces.nodes, ...localTraces.nodes].map(semanticType)).size, 7)
assert.equal(new Set([...traces.nodes, ...localTraces.nodes].map(form)).size, 3)
assert.equal(
  new Set([...traces.edges, ...localTraces.edges, ...relationships, ...concepts].map((e) => e.kind)).size,
  11,
)
console.log(
  'Trace → Unit → Crystal · ' +
    traces.nodes.length +
    ' provenance nodes, 7 semantic types, 11 relation types',
)
