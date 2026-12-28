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
