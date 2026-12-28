import assert from 'node:assert/strict'
import path from 'node:path'
import { readFileSync } from 'node:fs'
import { unzipSync, strFromU8 } from 'fflate'
import { bundle } from '../src/guide/okf.ts'
import { retrieve } from '../src/guide/retrieval.ts'
import { revision, checkSources, similarFiles, disconnected } from '../src/guide/quality.ts'
const a = { id: 'a', kind: 'article', path: 'a.md', name: '来源 A', history: [{ sha: 'a'.repeat(40) }] }
const b = { id: 'b', kind: 'concept', name: '概念 B', aliases: ['BETA'] }
const c = { id: 'c', kind: 'article', path: 'c.md', name: '来源 C' }
const note = { id: 'local:1', name: '个人笔记', kind: 'memory', abstract: '私有内容' }
const nodes = [a, b, c, note]
const edges = [
  { id: 'e', kind: 'mentions', source: 'a', target: 'b', evidence: '小节 B' },
  { id: 'p', kind: 'personal', source: 'a', target: 'c', evidence: '私人关联' },
]
const search = (query, type = '') =>
  retrieve({ nodes, edges, query, type, exclude: '' }, { 'a.md': '一个自定义的例子' })
assert.equal(search('beta')[0].id, 'b')
assert.match(search('beta')[1].reason, /关联/)
assert.match(search('自定义 例子')[0].snippet, /自定义/)
assert.deepEqual(search('例子', 'concept'), [])
assert.deepEqual(search('无匹配词'), [])
assert.deepEqual(disconnected(nodes, edges), [])
assert.equal(disconnected(nodes, edges.slice(0, 1)).length, 2)
const at = '2026-12-28T12:00:00Z'
const file = {
  id: note.id,
  title: note.name,
  body: '个人材料 [1]',
  kind: '笔记',
  sources: [a],
  date: at,
  anchor: a.name,
}
const live = new Map(nodes.map((n) => [n.id, n]))
assert.deepEqual(checkSources(file, live), [])
assert.equal(checkSources(file, new Map()).length, 1)
const updated = { ...a, history: [{ sha: '1'.repeat(40) }] }
live.set('a', updated)
assert.equal(checkSources(file, live)[0].live, updated)
const reviewed = { ...file, review: { at, versions: { a: revision(updated) } } }
assert.equal(checkSources(reviewed, live).length, 0)
assert.equal(similarFiles([file], '', '其他', '个人材料   [1]')[0].reason, '正文相同')
assert.equal(similarFiles([file], file.id, file.title, file.body).length, 0)
const request = { at, nodes: [updated, b, c, note], edges, files: [reviewed] }
for (const privateData of [false, true]) {
  const zip = unzipSync(await bundle({ ...request, privateData }))
  const entries = Object.entries(zip).map(([name, data]) => [name, strFromU8(data)])
  const text = entries.map(([, s]) => s).join('\n')
  assert.equal(text.includes('个人材料'), privateData)
  assert.equal(text.includes('私人关联'), privateData)
  assert.equal(text.includes('verified:'), privateData)
  assert.equal(text.includes('human:local-reader'), privateData)
  assert.match(strFromU8(zip['index.md']), /okf_version: "0.2"/)
  for (const [name, body] of entries) {
    if (!name.endsWith('index.md') && name !== 'log.md') assert.match(body, /^---\ntype: "[^"]+"\n/)
    for (const link of body.matchAll(/\]\((\.\.?\/[^)]+)\)/g))
      assert.ok(zip[path.posix.join(path.posix.dirname(name), link[1])])
  }
}
await assert.rejects(() => bundle({ ...request, nodes: [note], privateData: false }))
const graph = JSON.parse(readFileSync('public/connections.json'))
const bodies = JSON.parse(readFileSync('public/search.json'))
const hits = retrieve({ ...graph, query: '单次事务', type: 'reference', exclude: '' }, bodies)
assert.ok(hits.some((hit) => hit.snippet.includes('单次事务')))
console.log('Deep search, review, duplicate checks and OKF export verified')
const { suggestions } = await import('../src/guide/quality.ts')
const docs = disconnected(graph.nodes, graph.edges)
const first = docs.find((n) => n.name === 'Google FDE 面试指南')
if (first) {
  const choices = suggestions(first, graph.nodes, graph.edges)
  assert.ok(choices.length && choices[0].reason)
  const linked = { source: first.id, target: choices[0].node.id, kind: 'personal' }
  assert.ok(
    !suggestions(first, graph.nodes, [...graph.edges, linked]).some((s) => s.node.id === linked.target),
  )
}
const calculated = docs.map((n) => suggestions(n, graph.nodes, graph.edges))
assert.ok(
  calculated.every(
    (choices, i) =>
      choices.length <= 3 && choices.every((c) => c.reason && c.node.id !== docs[i].id && !c.node.navigation),
  ),
)
console.log(
  'Suggestions with evidence: ' +
    calculated.filter((a) => a.length).length +
    ' of ' +
    docs.length +
    ' isolated documents',
)

const { portable, decode } = await import('../src/guide/vault.ts')
const { pack } = await import('../src/guide/snapshot.ts')
const { semanticScores } = await import('../src/guide/vectors.ts')
const { changes } = await import('./history.mjs')
const { entities } = await import('./semantics.mjs')
const { gunzipSync } = await import('node:zlib')
const { refreshDraft, synthesis } = await import('../src/guide/quality.ts')
const full = '前'.repeat(2400) + '末尾检索测试'
assert.equal(
  retrieve({ nodes, edges, query: '末尾检索测试', bodies: { [note.id]: full } }, {})[0].id,
  note.id,
)
for (const [catalog, status] of [
  [[updated], 'stable'],
  [[a], 'draft'],
  [[], 'draft'],
]) {
  const archive = unzipSync(await bundle({ ...request, privateData: true, nodes: [note], catalog }))
  const body = Object.values(archive)
    .map((data) => strFromU8(data))
    .join('\n')
  assert.ok(body.includes('status: "' + status + '"'))
  assert.ok(!body.includes('title: "来源 A"\ndescription:'))
}
const snapshot = await pack({ nodes: [b, c, note], lines: [], groups: [] })
const turn = {
  frame: { snapshot, ids: [], edges: [], selection: [], url: '?view=graph', anchor: '', date: at },
  question: '问题',
  answer: '答案',
  sources: [],
  commands: [],
}
const thread = { id: 'thread:test', title: '测试', turns: Array(12).fill(turn) }
const compact = await portable([thread])
assert.equal(compact.frames.length, 1)
assert.deepEqual(await decode(JSON.stringify(compact)), [thread])
assert.deepEqual(await decode(JSON.stringify(thread)), [thread])
await assert.rejects(() => decode(JSON.stringify({ ...compact, frames: [] })))
const vectors = JSON.parse(readFileSync('public/atlas/vectors.json'))
const scores = semanticScores('文本相似度', vectors)
assert.ok(
  [...scores.keys()]
    .slice(0, 6)
    .some(
      (id) =>
        !bodies[id].includes('文本相似度') &&
        /embedding|嵌入|向量/i.test(graph.nodes.find((n) => n.id === id)?.name),
    ),
)
assert.ok(graph.discoveries.length && graph.discoveries.every((p) => p.cross && p.terms.length >= 2))
assert.equal(
  entities(
    new Map([
      ['a', 'Alpha Beta (AB)'],
      ['b', 'Another Branch (AB)'],
    ]),
    [],
  ).length,
  2,
)
assert.equal(changes('管理员允许执行数据写入操作', '管理员不允许执行数据写入操作').kind, '可能矛盾')
assert.equal(changes('本文的配图展示操作步骤![](abc.png)', '本文的配图展示操作步骤![](abc.webp)'), undefined)
assert.equal(changes('', '这是新增的一条文档内容').kind, '补充候选')
assert.equal(changes('这是原来的一条文档内容测试', '这是原来的一条文档内容测试修订版').kind, '替代候选')
assert.ok(
  synthesis(
    [
      { ...a, name: '向量 检索' },
      { ...c, name: '向量 数据库' },
    ],
    [],
  ).includes('向量 [1][2]'),
)
const refreshed = refreshDraft(file, live, edges)
assert.equal(refreshed.versions[0].body, file.body)
assert.equal(refreshed.review, undefined)
assert.equal(checkSources(refreshed, live).length, 0)
for (const date of graph.dates) {
  const item = JSON.parse(gunzipSync(readFileSync('public/atlas/' + date + '.gz')))
  assert.equal(item.date, date)
  const ids = new Set(item.graph.nodes.map((n) => n.id))
  assert.equal(item.graph.nodes.filter((n) => n.path).length, Object.keys(item.bodies).length)
  const lines = new Map()
  for (const e of item.graph.edges) {
    assert.ok(ids.has(e.source) && ids.has(e.target))
    if (e.kind !== 'reference') continue
    if (!lines.has(e.source)) lines.set(e.source, item.bodies[e.source].split('\n'))
    assert.match(lines.get(e.source)[Number(e.evidence.match(/^第 (\d+) 行/)[1]) - 1], /\[|https?:\/\//)
  }
}
console.log(
  'Verified ' +
    graph.dates.length +
    ' historical views, hybrid search, knowledge updates, portable sessions and selected OKF status',
)
