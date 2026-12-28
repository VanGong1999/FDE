import { history } from './history.mjs'
import { semanticIndex, entities } from './semantics.mjs'
import { createHash } from 'node:crypto'
import { execFileSync } from 'node:child_process'
import path from 'node:path'
import { mkdir, writeFile, readFile } from 'node:fs/promises'
import { unified } from 'unified'
import remarkParse from 'remark-parse'
import remarkGfm from 'remark-gfm'
import { UndirectedGraph } from 'graphology'
import louvain from 'graphology-communities-louvain'

const parser = unified().use(remarkParse).use(remarkGfm)
const concepts = [
  ['RAG', '检索增强生成', '混合检索'],
  ['Agent', '智能体'],
  ['评测', 'Evals', 'Evaluation'],
  ['本体论', 'Ontology', '本体'],
  ['权限', 'RBAC', 'ACL', 'SSO'],
  ['上下文窗口', 'Context Window'],
  ['工具调用', 'Tool Calling', 'Function Calling'],
  ['MCP', 'Model Context Protocol'],
  ['可观测性', 'Observability', 'Tracing'],
  ['向量检索', 'Embedding', '嵌入向量'],
  ['幂等', 'Idempotency'],
  ['模型服务', 'Serving', '推理部署'],
  ['数据管道', 'ETL', '数据摄取'],
  ['客户需求拆解', 'Decomposition', '需求发现'],
  ['试点验收', 'POC', 'Go-Live'],
  ['人工审批', 'HITL', 'Human-in-the-loop'],
  ['提示注入', 'Prompt Injection'],
  ['文本转 SQL', 'Text-to-SQL', 'Text to SQL'],
  ['对象类型', 'Object Type'],
  ['链接类型', 'Link Type'],
  ['操作类型', 'Action Type'],
  ['动态调度', 'Dynamic Scheduling'],
]
const curated = [
  [
    '03-AI落地/RAG实战精要',
    '09-面试题/2.RAG和Agent系统/1.RAG流水线',
    'example',
    '先阅读检索链路设计，再用口述题练习逐段解释失败模式。',
  ],
  [
    '06-行业案例/05-流程型工单Agent',
    '09-面试题/2.RAG和Agent系统/12.工具超时与重复执行',
    'prerequisite',
    '先了解工单 Agent 的工具边界，再练习超时后如何确认写入结果。',
  ],
  [
    '00-导读/转岗实战-客服工单试点',
    'templates/POC验收表',
    'example',
    '实战第四天使用 POC 验收表记录验收结果。',
  ],
  [
    '03-AI落地/评测Eval与Guardrails',
    '00-导读/转岗实战-客服工单试点',
    'example',
    '用八张工单练习分离业务时长、规则正确率和越权检查。',
  ],
  [
    '14-Palantir-Ontology官方文档/zh/ontology/core-concepts',
    '14-Palantir-Ontology官方文档/zh/dynamic-scheduling/scheduling-ontology-primitives',
    'example',
    '动态调度案例把对象和链接类型用于飞机维护任务与资源分配。',
  ],
]
const kinds = { '04': 'exercise', '09': 'exercise', '06': 'case', templates: 'template', 14: 'reference' }
const normalize = (value) => value.toLowerCase().replace(/\/$/, '')

function walk(node, visit) {
  visit(node)
  node.children?.forEach((child) => walk(child, visit))
}

const cache = new Map()
function extract(raw) {
  const hash = createHash('sha256').update(raw).digest('hex')
  if (cache.has(hash)) return cache.get(hash)
  const links = []
  const ast = parser.parse(raw)
  const lines = raw.split('\n')
  const headings = []
  const definitions = new Map()
  walk(ast, (node) => {
    if (node.type === 'definition') definitions.set(node.identifier, node.url)
    if (node.type === 'heading') headings.push(lines[node.position.start.line - 1])
  })

  walk(ast, (node) => {
    if (node.type !== 'link' && node.type !== 'linkReference') return
    const url = node.url || definitions.get(node.identifier)
    if (!url || url.startsWith('#')) return
    const parts = []
    walk(node, (child) => {
      if (child.type === 'text' || child.type === 'inlineCode') parts.push(child.value)
      if (child.type === 'image') parts.push(child.alt)
    })
    const label = (parts.join('').replace(/\s+/g, ' ').trim() || url).slice(0, 120)
    links.push({ url, label, line: node.position.start.line })
  })
  const value = { links, outline: headings.join('\n') }
  cache.set(hash, value)
  return value
}
export async function writeConnections(root, library, corpus, sha) {
  const nodes = []
  const edges = []
  const urlIndex = new Map()
  const seen = new Set()
  const documents = new Map()
  const outlines = new Map()
  const add = (source, target, kind, evidence) => {
    if (source === target) return
    const key = JSON.stringify([source, target, kind])
    if (seen.has(key)) return
    seen.add(key)
    edges.push({ id: 'edge:' + edges.length, source, target, kind, evidence })
  }
  for (const group of library) {
    nodes.push({ id: 'group:' + group.key, name: group.name, kind: 'group', group: group.key })
    for (const page of group.items) {
      const sourceUrl = corpus.get(page.path).match(/^\s*原文链接:\s*(https:\/\/\S+)/m)?.[1]
      if (sourceUrl) urlIndex.set(normalize(sourceUrl), page.path)
      const document = {
        id: page.path,
        name: page.title,
        path: page.path,
        kind: kinds[group.key] || (group.key === '15' && /\/recipes\//.test(page.path) ? 'case' : 'article'),
        group: group.key,
        section: page.section,
        sourceUrl,
        navigation:
          page.path.includes('中文全集') ||
          (path.posix.basename(page.path) === 'README.md' &&
            !/\/(recipes\/.*?\/\d\d-|apps\/\d\d-)/.test(page.path)),
      }
      nodes.push(document)
      documents.set(page.path, document)
      add('group:' + group.key, page.path, 'contains', group.name)
    }
  }
  const referenceGraph = new UndirectedGraph()
  for (const page of documents.values()) if (!page.navigation) referenceGraph.addNode(page.id)
  for (const page of documents.values()) {
    if (page.path.includes('中文全集')) continue
    const raw = corpus.get(page.path)
    page.abstract = raw
      .replace(/<!--[\s\S]*?-->/g, '')
      .split('\n')
      .map((x) => x.trim())
      .find((x) => x.length > 28 && !/^[#|!<>[-]/.test(x) && !x.includes('原文链接'))
      ?.slice(0, 220)
    const { outline, links } = extract(raw)
    outlines.set(page.id, outline)
    for (const { url, label, line } of links) {
      const [base] = url.split(/[?#]/)
      let target
      if (/^(https:\/\/|\/docs\/foundry\/)/i.test(base)) {
        target = urlIndex.get(normalize(base.startsWith('/') ? 'https://www.palantir.com' + base : base))
      } else if (!/^[a-z]+:|^\/\//i.test(base)) {
        try {
          const decoded = decodeURIComponent(base)
          target = decoded.startsWith('/')
            ? decoded.slice(1)
            : path.posix.join(path.posix.dirname(page.path), decoded)
          if (decoded.endsWith('/')) target = target.replace(/\/$/, '') + '/README.md'
        } catch {
          continue
        }
      }
      if (!documents.has(target) || target === page.id) continue
      add(page.id, target, 'reference', `第 ${line} 行 · ${label}`)
      if (
        referenceGraph.hasNode(page.id) &&
        referenceGraph.hasNode(target) &&
        !referenceGraph.hasEdge(page.id, target)
      )
        referenceGraph.addEdge(page.id, target)
    }
  }
  for (const aliases of concepts) {
    const id = 'concept:' + aliases[0]
    const patterns = aliases.map((alias) => {
      const literal = alias.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')
      return new RegExp(/^[a-z]/i.test(alias) ? '(?<![a-z0-9])' + literal + '(?![a-z0-9])' : literal, 'i')
    })
    const matches = []
    for (const page of documents.values()) {
      if (page.navigation) continue
      const lines = [page.name, ...(outlines.get(page.id) || '').split('\n')]
      const match = lines.find((line) => patterns.some((pattern) => pattern.test(line)))
      if (match) matches.push([page.id, match.replace(/^#+\s+/, '').slice(0, 160)])
    }
    if (matches.length) {
      nodes.push({ id, name: aliases[0], aliases, kind: 'concept' })
      for (const [target, evidence] of matches) add(target, id, 'mentions', evidence)
    }
  }
  for (const { full, alias, ids } of entities(corpus, concepts)) {
    const id = 'concept:' + full
    if (nodes.some((n) => n.id === id)) continue
    nodes.push({
      id,
      name: full,
      aliases: [full, alias],
      kind: 'concept',
      abstract: '正文定义 · ' + full + ' (' + alias + ')',
    })
    for (const source of ids) add(source, id, 'mentions', full + ' (' + alias + ')')
  }
  for (const [from, to, kind, reason] of sha ? [] : curated) {
    const source = 'docs/' + from + '.md'
    const target = 'docs/' + to + '.md'
    if (!documents.has(source) || !documents.has(target))
      throw new Error('Invalid curated relation: ' + source + ' → ' + target)
    add(source, target, kind, reason)
  }
  const community = louvain(referenceGraph, { randomWalk: false })
  const partitions = Map.groupBy(
    referenceGraph.nodes().filter((id) => referenceGraph.degree(id) > 0),
    (id) => community[id],
  )
  const communities = [...partitions.values()]
    .filter((ids) => ids.length >= 3)
    .map((ids) => {
      ids.sort((a, b) => referenceGraph.degree(b) - referenceGraph.degree(a) || a.localeCompare(b))
      return { id: ids[0], name: documents.get(ids[0]).name, members: ids }
    })
    .sort((a, b) => b.members.length - a.members.length)
  // Preserve actual repository history, including multiple revisions on the same day.
  const log = execFileSync(
    'git',
    [
      '-c',
      'core.quotePath=false',
      'log',
      '--format=@%H %as',
      '--name-only',
      sha || 'HEAD',
      '--',
      'docs',
      'templates',
    ],
    { cwd: root, encoding: 'utf8', maxBuffer: 32 * 1024 * 1024 },
  )
  let revision
  for (const line of log.split('\n')) {
    if (line.startsWith('@')) {
      const [sha, date] = line.slice(1).split(' ')
      revision = { sha, date }
    } else if (documents.has(line)) {
      const doc = documents.get(line)
      ;(doc.history ??= []).push(revision)
      doc.date = revision.date
    }
  }
  if (sha) return { nodes, edges, communities }
  const notes = JSON.parse(await readFile(new URL('./community-notes.json', import.meta.url), 'utf8'))
  for (const c of communities) {
    const note = notes[c.id]
    if (
      note &&
      note.sources.every(
        (id, i) =>
          c.members.includes(id) &&
          note.hashes?.[i] === createHash('sha256').update(corpus.get(id)).digest('hex'),
      )
    ) {
      c.summary = note.summary
      c.sources = note.sources
    }
  }
  const out = path.join(root, 'web/public')
  await mkdir(out, { recursive: true })
  await writeFile(
    path.join(out, 'topics.json'),
    JSON.stringify({
      topics: communities.map(({ id, name, summary, members }) => ({
        id,
        name,
        summary,
        count: members.length,
      })),
      entities: nodes.filter((n) => n.kind === 'concept'),
    }),
  )
  const timeline = await history(root, writeConnections)
  const discoveries = await semanticIndex(path.join(out, 'atlas'), nodes, edges, corpus)
  await writeFile(
    path.join(out, 'connections.json'),
    JSON.stringify({ nodes, edges, communities, ...timeline, discoveries }),
  )
  console.log(
    `Knowledge graph: ${nodes.length} nodes, ${edges.length} edges, ${communities.length} communities`,
  )
}
