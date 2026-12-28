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
