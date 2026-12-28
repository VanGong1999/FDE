import { persist, loadThreads, frameValue } from './vault'
import { useHistoryView } from './useHistoryView'
import Compare from './Compare'
import Backup from './Backup'
import { PanelLeft, PanelRight, Maximize, Minimize, Keyboard } from 'lucide-react'
import GraphExport from './GraphExport'
import { useDeepSearch } from './useDeepSearch'
import Review from './Review'
import { semanticType, form, provenance } from './provenance'
import { unpack, type Frozen } from './snapshot'
import { initialModel } from './local-model'
import Orbit from './Orbit'
import Investigation from './Investigation'
import { Editor } from './Artifacts'
import {
  augment,
  partitionGraph,
  read,
  filesKey,
  threadsKey,
  type Thread,
  type Artifact,
  type Turn,
} from './research'
import { useEffect, useMemo, useRef, useState, type FormEvent } from 'react'
import { Link, useSearchParams } from 'react-router-dom'
import {
  ArrowDown,
  ArrowUpRight,
  BookOpen,
  GitFork,
  Layers,
  Search,
  X,
  Network,
  Bookmark,
} from 'lucide-react'
import { contentUrl } from '../lib/paths'
import { link, repo, shelf, useStudy } from './data'
import { Save } from './Resources'
import GraphCanvas from './GraphCanvas'
import { edgeLabels, nodeLabels, type GraphEdge, type GraphNode, type KnowledgeGraph } from '../types/graph'
import {
  conceptRelations,
  topicLinks,
  tint,
  colors,
  indexEdges,
  neighbor,
  neighborhood,
  searchNodes,
  shortestPath,
} from './graph-model'
import './graph.css'

const limit = 65
const initialKinds = Object.keys(edgeLabels) as GraphEdge['kind'][]
type Snapshot = { name: string; url: string; at: string }
function readLocal<T>(key: string, fallback: T): T {
  try {
    return JSON.parse(localStorage.getItem(key) || 'null') ?? fallback
  } catch {
    return fallback
  }
}
function storeLocal(key: string, value: unknown) {
  try {
    localStorage.setItem(key, JSON.stringify(value))
    return true
  } catch {
    return false
  }
}

export default function Graph() {
  const [data, setData] = useState<KnowledgeGraph>()
  const [error, setError] = useState(false)
  useEffect(() => {
    const controller = new AbortController()
    fetch(contentUrl('connections.json'), { signal: controller.signal })
      .then((r) => {
        if (!r.ok) throw Error('图谱读取失败')
        return r.json()
      })
      .then(setData)
      .catch(() => {
        if (!controller.signal.aborted) setError(true)
      })
    return () => controller.abort()
  }, [])
  if (error)
    return (
      <div className="box empty">
        图谱加载失败。<button onClick={() => location.reload()}>刷新重试</button>
      </div>
    )
  if (!data)
    return (
      <div className="box empty" role="status">
        正在加载知识图谱…
      </div>
    )
  return <Explorer data={data} />
}

function Explorer({ data: base }: { data: KnowledgeGraph }) {
  const [params, update] = useSearchParams()
  const selected = params.get('node') || ''
  const target = params.get('target') || ''
  const community = params.get('community') || ''
  const depth = params.get('depth') === '2' ? 2 : 1
  const ordered = params.get('directed') === '1'
  const mode = params.get('mode') || 'hubs'
  const [notice, setNotice] = useState('')
  const [files, setFiles] = useState(() => read<Artifact>(filesKey))
  const [ready, loaded] = useState(false)
  const [threads, setThreads] = useState(() => read<Thread>(threadsKey))
  const [thread, choose] = useState('')
  const chat = params.has('chat')
  const review = params.has('review')
  function openChat(enabled: boolean, showReview = false) {
    const next = new URLSearchParams(params)
    if (showReview) next.set('review', '1')
    else next.delete('review')
    if (enabled) next.set('chat', '1')
    else next.delete('chat')
    update(next, { replace: true })
  }
  const [lasso, draw] = useState(false)
  const [multi, toggle] = useState(false)
  const [selection, select] = useState<string[]>([])
  const [lit, highlight] = useState<string[]>([])
  const [replay, restore] = useState<{ turn: Turn; frozen?: Frozen }>()
  const [model, configure] = useState(initialModel)
  const [pathEdges, markPath] = useState<string[]>([])
  const spatial = params.has('orbit')
  const computed = params.has('compute')
  const until = params.get('until') || ''
  const all = useMemo(() => augment(base, files, threads), [base, files, threads])
  const dates = [...(base.dates || []), '当前']
  const { snapshot, failed } = useHistoryView(until)
  const trace = params.has('trace')
  const dated = useMemo(
    () => (until ? snapshot?.graph || { nodes: [], edges: [], communities: [] } : all),
    [until, snapshot, all],
  )
  const data = useMemo(
    () => (trace ? provenance(dated, until ? [] : files, until ? [] : threads, until) : dated),
    [dated, trace, files, threads, until],
  )
  const documentLink = (id: string) =>
    snapshot
      ? repo + '/blob/' + snapshot.sha + '/' + id.split('/').map(encodeURIComponent).join('/')
      : link(id)
  const file = files.find((a) => a.id === selected)
  function save(a: Artifact) {
    const next = [a, ...files.filter((f) => f.id !== a.id)]
    if (storeLocal(filesKey, next)) {
      setFiles(next)
      setNotice('已保存到本浏览器的知识目录。')
      return true
    } else setNotice('保存失败，请检查浏览器存储空间。')
    return false
  }
  useEffect(() => {
    let live = true
    loadThreads()
      .then((list) => {
        if (live) setThreads((prev) => [...prev.filter((t) => !list.some((x) => x.id === t.id)), ...list])
      })
      .catch(() => {
        if (live) setNotice('无法打开调查库，请检查浏览器存储权限并及时备份。')
      })
      .finally(() => {
        if (live) loaded(true)
      })
    return () => {
      live = false
    }
  }, [])
  async function record(t: Thread) {
    let saved = t
    try {
      ;[saved] = await persist([t])
    } catch {
      if (!storeLocal(threadsKey, [t, ...read<Thread>(threadsKey).filter((x) => x.id !== t.id)]))
        setNotice('存储空间不足，当前调查仅在内存中，请立即备份。')
      else setNotice('正在使用备用存储，请及时备份。')
    }
    setThreads((prev) => [saved, ...prev.filter((x) => x.id !== saved.id)])
  }
  const Canvas = spatial ? Orbit : GraphCanvas
  const [query, setQuery] = useState('')
  const [type, setType] = useState('')
  const [queryOpen, setQueryOpen] = useState(false)
  const [picking, setPicking] = useState(false)
  const [activeEdge, setActiveEdge] = useState('')
  const [expanded, setExpanded] = useState(false)
  const filter = params.get('rel')
  const kinds = useMemo(
    () => (filter === null ? initialKinds : initialKinds.filter((k) => filter.split(',').includes(k))),
    [filter],
  )
  const setKinds = (next: GraphEdge['kind'][]) => {
    const updated = new URLSearchParams(params)
    updated.set('rel', next.join(','))
    restore(undefined)
    finish([])
    update(updated)
  }
  const [personal, setPersonal] = useState(() => readLocal<GraphEdge[]>('fde-graph-links-v1', []))
  const [sessions, setSessions] = useState(() => readLocal<Snapshot[]>('fde-graph-sessions-v1', []))

  const [proposal, propose] = useState<{ a: string; b: string; reason: string }>()
  const suggested = proposal && selected === proposal.a && target === proposal.b ? proposal.reason : ''
  const [relating, setRelating] = useState(false)
  const [size, setSize] = useState({ width: 0, height: 0 })
  const dark = useStudy((s) => s.dark)
  const canvas = useRef<HTMLDivElement>(null)
  const input = useRef<HTMLInputElement>(null)
  useEffect(() => {
    const observer = new ResizeObserver(([entry]) =>
      setSize({ width: entry.contentRect.width, height: entry.contentRect.height }),
    )
    observer.observe(canvas.current!)
    return () => observer.disconnect()
  }, [])

  const nodes = useMemo(() => new Map(data.nodes.map((n) => [n.id, n])), [data])
  const cluster = data.communities.find((c) => c.id === community)
  const edges = useMemo(
    () => [
      ...data.edges,
      ...conceptRelations(
        data.nodes,
        cluster ? data.edges.filter((e) => cluster.members.includes(e.source)) : data.edges,
      ),
      ...(until ? [] : personal).filter(
        (e) => nodes.has(e.source) && nodes.has(e.target) && (!until || !e.date || e.date <= until),
      ),
    ],
    [data, personal, nodes, until, cluster],
  )
  const active = useMemo(() => edges.filter((e) => kinds.includes(e.kind)), [edges, kinds])
  const adjacency = useMemo(() => indexEdges(active), [active])
  const allAdjacency = useMemo(() => indexEdges(edges), [edges])
  const partition = useMemo(
    () =>
      replay?.frozen
        ? new Map(replay.frozen.groups)
        : computed
          ? partitionGraph(data.nodes, active)
          : new Map<string, number>(),
    [computed, data, active, replay],
  )
  const node = nodes.get(selected)
  const endpoint = nodes.get(target)
  const topic = useMemo(
    () => (cluster ? topicLinks(cluster.id, data.communities, active) : undefined),
    [cluster, data, active],
  )
  const members = useMemo(
    () => (cluster ? [...cluster.members, ...(topic?.entities.map(([id]) => id) || [])] : []),
    [cluster, topic],
  )
  const path = useMemo(
    () =>
      node && endpoint
        ? shortestPath(indexEdges(active.filter((e) => e.kind !== 'contains')), node.id, endpoint.id, ordered)
        : null,
    [active, node, endpoint, ordered],
  )
  const [deep, deepSearch] = useState(false)
  const customBodies = useMemo(
    () =>
      Object.fromEntries(
        until
          ? Object.entries(snapshot?.bodies || {}).map(([id, text]) => [id, text.toLowerCase()])
          : files.map((a) => [a.id, a.body.toLowerCase()]),
      ),
    [files, until, snapshot],
  )
  const answer = useDeepSearch(deep && queryOpen, {
    query,
    historical: !!until,
    bodies: customBodies,
    nodes: data.nodes,
    edges: active,
    type,
    exclude: picking ? selected : '',
  })
  const details = new Map(answer?.results?.map((r) => [r.id, r]))
  const quick = useMemo(
    () =>
      searchNodes(
        data.nodes.filter((n) => (!type || n.kind === type) && (!picking || n.id !== selected)),
        query,
      ),
    [data, type, picking, selected, query],
  )
  const results =
    answer?.results?.flatMap((r) =>
      nodes.has(r.id) && (!type || nodes.get(r.id)?.kind === type) ? [nodes.get(r.id)!] : [],
    ) || quick
  const entries = useMemo(() => {
    const found = node ? adjacency.get(node.id) || [] : []
    return found.toSorted(
      (a, b) =>
        Number(b.kind === 'personal') - Number(a.kind === 'personal') ||
        Number(!!nodes.get(neighbor(a, node!.id))?.navigation) -
          Number(!!nodes.get(neighbor(b, node!.id))?.navigation),
    )
  }, [node, adjacency, nodes])

  const view = useMemo(() => {
    if (replay?.frozen) return replay.frozen
    const overview = !node && !cluster
    const overviewNodes =
      mode === 'hubs' || mode === 'all'
        ? data.nodes
            .filter(
              (n) => mode === 'all' || (n.kind !== 'group' && !n.navigation && !n.id.startsWith('thread:')),
            )
            .sort(
              (a, b) =>
                Number(!!b.is_crystal) - Number(!!a.is_crystal) ||
                (adjacency.get(b.id)?.length || 0) - (adjacency.get(a.id)?.length || 0),
            )
            .slice(0, mode === 'all' ? undefined : 60)
        : data.nodes.filter((n) => (mode === 'concepts' ? n.kind === 'concept' : n.kind === 'group'))
    const visible = path
      ? new Set(path.nodes)
      : node
        ? node.kind === 'group'
          ? new Set([
              node.id,
              ...data.nodes
                .filter((n) => n.path && n.group === node.group)
                .slice(0, limit - 1)
                .map((n) => n.id),
            ])
          : neighborhood(adjacency, node.id, depth, limit)
        : new Set(cluster ? members : overviewNodes.map((n) => n.id))
    if (replay) {
      visible.clear()
      replay.turn.frame.ids.forEach((id) => visible.add(id))
    }
    const highlighted = new Set(path?.edges.map((e) => e.id))
    const lines: (GraphEdge & { highlighted: boolean; count?: number })[] = active
      .filter((e) => visible.has(e.source) && visible.has(e.target))
      .map((e) => ({ ...e, highlighted: highlighted.has(e.id) }))
    if (overview && mode === 'sections') {
      const aggregated = new Map<string, GraphEdge & { count: number; highlighted: boolean }>()
      if (mode === 'sections' && kinds.includes('reference')) {
        for (const edge of data.edges) {
          const from = nodes.get(edge.source)?.group
          const to = nodes.get(edge.target)?.group
          if (edge.kind !== 'reference' || !from || !to || from === to) continue
          const pair = [from, to].sort().map((id) => 'group:' + id)
          const key = pair.join('/')
          if (!aggregated.has(key))
            aggregated.set(key, {
              id: key,
              source: pair[0],
              target: pair[1],
              kind: 'reference',
              count: 0,
              highlighted: false,
              evidence: '',
            })
          aggregated.get(key)!.count++
        }
        lines.push(...[...aggregated.values()].filter((e) => e.count >= 2))
      }
    }
    const shown = data.nodes.filter((n) => visible.has(n.id))
    if (replay) {
      const keep = new Set(replay.turn.frame.edges)
      return { nodes: shown, lines: lines.filter((e) => keep.has(e.id)) }
    }
    return { nodes: shown, lines }
  }, [node, cluster, members, path, mode, depth, adjacency, nodes, active, data, kinds, replay])
  const visibleIds = useMemo(() => new Set(view.nodes.map((n) => n.id)), [view.nodes])
  const chosen = useMemo(
    () =>
      selection.length
        ? selection.filter((id) => visibleIds.has(id))
        : multi || lasso
          ? []
          : path
            ? [selected, target]
            : node
              ? [node.id]
              : cluster
                ? members
                : [],
    [selection, visibleIds, multi, lasso, path, selected, target, node, cluster, members],
  )
  const [wide, expand] = useState(false)
  const [left, nav] = useState(false)
  const [right, inspect] = useState(
    () => !matchMedia('(max-width:820px)').matches || chat || review || !!target,
  )
  const [step, advance] = useState(-1)
  const [playing, play] = useState(false)
  const manual = matchMedia('(prefers-reduced-motion: reduce)').matches
  const undo = useRef<GraphEdge[][]>([])
  const keys = useRef<HTMLDialogElement>(null)
  const done = useStudy((s) => s.done)
  const nextDocs = useMemo(() => {
    const seen = new Set(done)
    const scores = new Map<string, number>()
    const rank = (id: string, score: number) => {
      if (!seen.has(id) && nodes.get(id)?.path && !nodes.get(id)?.navigation)
        scores.set(id, (scores.get(id) || 0) + score)
    }
    for (const id of [...new Set([selected, ...done.slice(0, 12)])]) {
      const weight = id === selected ? 4 : 1
      for (const e of adjacency.get(id) || [])
        if (e.kind !== 'contains')
          rank(e.source === id ? e.target : e.source, weight * (e.kind === 'prerequisite' ? 2 : 1))
      for (const s of nodes.get(id)?.near || []) rank(s.id, (weight * s.score) / 100)
    }
    if (!scores.size) for (const n of data.nodes) rank(n.id, adjacency.get(n.id)?.length || 0)
    return [...scores]
      .filter(([id]) => id !== selected)
      .sort((a, b) => b[1] - a[1])
      .slice(0, 4)
      .map(([id]) => nodes.get(id)!)
  }, [selected, done, nodes, data, adjacency])
  const pathKey = path?.nodes.join('\n')
  const [priorPath, track] = useState(pathKey)
  if (pathKey !== priorPath) {
    track(pathKey)
    play(false)
    advance(-1)
  }
  useEffect(() => {
    if (!path || !playing) return
    const timer = setTimeout(() => {
      if (step >= path.nodes.length - 2) play(false)
      if (step < path.nodes.length - 1) advance((i) => i + 1)
    }, 1150)
    return () => clearTimeout(timer)
  }, [playing, path, step])
  function back() {
    if (window.history.state?.idx > 0) window.history.back()
    else set({ node: '', target: '', community: '' })
  }
  function revert() {
    const prev = undo.current.at(-1)
    if (prev && storeLocal('fde-graph-links-v1', prev)) {
      undo.current.pop()
      setPersonal(prev)
      setActiveEdge('')
      setNotice('已撤销上一次连线修改。')
    } else setNotice('没有可撤销的连线修改。')
  }
  useEffect(() => {
    function key(e: KeyboardEvent) {
      if (
        document.querySelector('dialog[open]') ||
        e.isComposing ||
        (e.target instanceof HTMLElement && e.target.closest('input,textarea,select,[contenteditable=true]'))
      )
        return
      if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === 'z') {
        e.preventDefault()
        revert()
        return
      }
      if (e.metaKey || e.ctrlKey || e.altKey) return
      switch (e.key) {
        case '/':
          e.preventDefault()
          input.current?.focus()
          break
        case 'f':
          expand(!wide)
          break
        case '?':
          keys.current?.showModal()
          break
        case 'Escape':
          if (queryOpen) setQueryOpen(false)
          else if (right && matchMedia('(max-width:820px)').matches) inspect(false)
          else expand(false)
          break
        case 'Backspace':
          e.preventDefault()
          back()
          break
        case 'g':
          canvas.current?.querySelector<HTMLButtonElement>('[title="适配画布"],[title="复位"]')?.click()
          canvas.current?.scrollIntoView({ block: 'center' })
          break
      }
    }
    window.addEventListener('keydown', key)
    return () => window.removeEventListener('keydown', key)
  })
  const marked = useMemo(
    () => new Set(path && step >= 0 ? [path.nodes[step]] : lit.length ? lit : chosen),
    [lit, chosen, path, step],
  )
  const rendered = useMemo(
    () =>
      path && step >= 0
        ? view.lines.map((e) => ({ ...e, highlighted: path.edges.slice(0, step).some((p) => p.id === e.id) }))
        : lit.length
          ? view.lines.map((e) => ({
              ...e,
              highlighted: pathEdges.length
                ? pathEdges.includes(e.id)
                : e.highlighted ||
                  (lit.length > 1 && lit.length < 16 && marked.has(e.source) && marked.has(e.target)),
            }))
          : view.lines,
    [view.lines, lit, marked, pathEdges, path, step],
  )
  const summary = cluster?.sources?.every(
    (id) => visibleIds.has(id) && (!selection.length || chosen.includes(id)),
  )
    ? cluster.summary
    : undefined
  const frozen: Frozen = {
    nodes: view.nodes,
    lines: view.lines,
    groups: [...partition].filter(([id]) => visibleIds.has(id)),
    path: replay?.frozen ? replay.frozen.path : path?.nodes,
  }
  const frame = {
    community: cluster?.id,
    summary: replay?.turn.frame.summary || summary,
    summaryIds: replay?.turn.frame.summaryIds || (summary ? cluster?.sources : undefined),
    url: '?' + params.toString(),
    ids: [...visibleIds],
    selection: chosen,
    anchor: replay?.turn.frame.anchor || cluster?.name || node?.name || '',
    edges: view.lines.map((e) => e.id),
    date: '',
  }
  async function show(turn: Turn, step: number, back: boolean) {
    if (back && !turn.frame.snapshot && turn.frame.ids.some((id) => !all.nodes.some((n) => n.id === id)))
      setNotice('当前库缺少部分节点，仅回放可匹配的记录。')
    if (back) {
      const original = new URLSearchParams(turn.frame.url)
      const safe = new URLSearchParams({ view: 'graph', chat: '1' })
      for (const key of [
        'node',
        'target',
        'community',
        'mode',
        'compute',
        'trace',
        'orbit',
        'depth',
        'directed',
        'rel',
        'until',
      ])
        if (original.has(key)) safe.set(key, original.get(key)!)
      try {
        const frozen = turn.frame.snapshot ? await unpack(await frameValue(turn.frame.snapshot)) : undefined
        update(safe)
        restore({ turn, frozen })
      } catch {
        setNotice('快照损坏，无法回放。')
        return
      }
      select(turn.frame.selection)
    }
    markPath(turn.commands[step].edges || [])
    highlight(turn.commands[step].ids)
  }
  function finish(ids: string[]) {
    select(ids)
    markPath([])
    highlight([])
    draw(false)
  }
  const edge = view.lines.find((e) => e.id === activeEdge) || edges.find((e) => e.id === activeEdge)
  const visibleNodes = expanded ? view.nodes : view.nodes.slice(0, 14)
  const byName = (id: string) =>
    replay?.frozen?.nodes.find((n) => n.id === id)?.name || nodes.get(id)?.name || id

  function set(values: Record<string, string>) {
    restore(undefined)
    finish([])
    toggle(false)
    const next = new URLSearchParams(params)
    if ('node' in values || 'community' in values) next.delete('review')
    for (const [key, value] of Object.entries(values)) {
      if (value) next.set(key, value)
      else next.delete(key)
    }
    update(next)
  }
  function focus(id: string) {
    inspect(true)
    nav(false)
    set({ review: '', node: id, target: '', community: '', ...(!nodes.has(id) ? { until: '' } : {}) })
    setActiveEdge('')
    setExpanded(false)
    setQueryOpen(false)
    setRelating(false)
  }
  function pick(id: string, extend = false) {
    if (!picking && (extend || multi)) {
      const prior = cluster && !selection.length ? [] : chosen
      toggle(true)
      finish(prior.includes(id) ? prior.filter((v) => v !== id) : [...prior, id])
      return
    }
    if (picking) {
      inspect(true)
      set({ target: id })
      setPicking(false)
      setQueryOpen(false)
      setActiveEdge('')
      setRelating(false)
    } else focus(id)
  }
  function saveLink(event: FormEvent<HTMLFormElement>) {
    event.preventDefault()
    if (!node || !endpoint || node.id === endpoint.id) return
    const fields = new FormData(event.currentTarget)
    const label = String(fields.get('relation')).trim()
    const reason = String(fields.get('reason')).trim()
    if (!label || !reason) return
    const id = JSON.stringify([node.id, endpoint.id, 'personal', label.toLowerCase()])
    const next = [
      ...personal.filter((e) => e.id !== id),
      {
        id,
        source: node.id,
        target: endpoint.id,
        kind: 'personal' as const,
        date: new Date().toISOString().slice(0, 10),
        label,
        evidence: reason,
      },
    ]
    if (!storeLocal('fde-graph-links-v1', next)) {
      setNotice('当前浏览器无法保存连线。')
      return
    }
    undo.current.push(personal)
    setPersonal(next)
    setRelating(false)
    setActiveEdge(id)
    propose(undefined)
    setNotice('已保存个人连线。')
    if (!kinds.includes('personal')) setKinds([...kinds, 'personal'])
  }
  function exportContext() {
    const context = {
      version: 2,
      url: location.href,
      filters: kinds,
      selection: chosen,
      nodes: view.nodes.map((n) => ({ ...n, semanticType: semanticType(n), form: form(n) })),
      edges: view.lines,
      exportedAt: new Date().toISOString(),
    }
    const blob = new Blob([JSON.stringify(context, null, 2)], { type: 'application/json' })
    const url = URL.createObjectURL(blob)
    const anchor = document.createElement('a')
    anchor.href = url
    anchor.download = 'fde-graph-context.json'
    anchor.click()
    setTimeout(() => URL.revokeObjectURL(url), 1000)
  }
  return (
    <section
      className={[
        'box graph-workbench',
        wide ? 'immersive' : '',
        left ? 'with-nav' : '',
        right ? 'with-details' : '',
      ].join(' ')}
      aria-label="知识图谱"
    >
      <header className="box-head">
        <h2>
          <Network />
          知识图谱
        </h2>
        <span>
          {data.nodes.filter((n) => n.path).length} 篇文档 ·{' '}
          {edges.filter((e) => e.kind !== 'contains').length} 条关联
        </span>
        <div className="atlas-buttons">
          <button aria-label="学习导航" title="学习导航" aria-pressed={left} onClick={() => nav(!left)}>
            <PanelLeft />
          </button>
          <Compare docs={dated.nodes.filter((n) => n.path)} chosen={chosen} snapshot={snapshot} />
          {ready && <Backup threads={threads} />}
          <button title="快捷键" aria-label="快捷键" onClick={() => keys.current?.showModal()}>
            <Keyboard />
          </button>
          <button title="图谱详情" aria-label="图谱详情" aria-pressed={right} onClick={() => inspect(!right)}>
            <PanelRight />
          </button>
          <button
            title={wide ? '退出全屏' : '全屏'}
            aria-label={wide ? '退出全屏' : '全屏'}
            onClick={() => expand(!wide)}
          >
            {wide ? <Minimize /> : <Maximize />}
          </button>
        </div>
        <dialog ref={keys} className="atlas-dialog backup-box">
          <header>
            <b>图谱快捷键</b>
            <button onClick={() => keys.current?.close()}>关闭</button>
          </header>
          <p>/　搜索　　G　定位画布　　F　全屏</p>
          <p>Backspace　返回　　Esc　收起　　?　帮助</p>
          <p>⌘ / Ctrl + Z　撤销个人连线修改</p>
          <button onClick={revert}>撤销上次连线修改</button>
        </dialog>
      </header>
      <div className="graph-tools">
        <button
          className="graph-button"
          onClick={() => {
            set({
              node: '',
              target: '',
              community: '',
              depth: '',
              mode: '',
              trace: '',
              compute: '',
              orbit: '',
              until: '',
            })
            setActiveEdge('')
            setPicking(false)
            setQueryOpen(false)
            setExpanded(false)
          }}
        >
          <Layers size={15} />
          总览
        </button>
        <div
          className="graph-search"
          onKeyDown={(e) => {
            if (e.key === 'Escape') {
              setQueryOpen(false)
              setPicking(false)
            }
            if (e.key === 'Enter' && !e.nativeEvent.isComposing && queryOpen && results[0]) {
              e.preventDefault()
              pick(results[0].id)
            }
          }}
        >
          <label>
            <Search size={15} />
            <input
              ref={input}
              type="search"
              aria-label={picking ? '查找路径终点' : '搜索图谱节点'}
              value={query}
              placeholder={picking ? '搜索路径终点…' : '搜索文章、概念或分区…'}
              onFocus={() => setQueryOpen(true)}
              onChange={(e) => {
                setQuery(e.target.value)
                setQueryOpen(true)
              }}
            />
          </label>
          {queryOpen && (
            <div className="graph-results">
              <div className="graph-results-bar">
                <select value={type} onChange={(e) => setType(e.target.value)} aria-label="节点类型">
                  <option value="">全部类型</option>
                  {Object.entries(nodeLabels).map(([key, label]) => (
                    <option key={key} value={key}>
                      {label}
                    </option>
                  ))}
                </select>
                <button
                  className="graph-button"
                  aria-pressed={deep}
                  onClick={() => deepSearch(!deep)}
                  title="结合全文、语义向量和一跳关系检索，历史模式仅查当时资料"
                >
                  深搜
                </button>
                <button
                  title="关闭节点搜索"
                  onClick={() => {
                    setQueryOpen(false)
                    setPicking(false)
                  }}
                >
                  <X size={15} />
                </button>
              </div>
              {deep && (
                <small role="status">
                  {!query.trim()
                    ? '输入关键词，空格分隔多个条件'
                    : answer?.failed
                      ? '全文加载失败，已保留快速搜索'
                      : !answer
                        ? '正在检索正文与图谱…'
                        : (until ? '历史正文与关系 · ' : '全文与关联 · ') + answer.total + ' 条'}
                </small>
              )}
              {results.slice(0, deep ? 60 : 9).map((n) => (
                <button key={n.id} onClick={() => pick(n.id)}>
                  <Dot node={n} />
                  <span>
                    {n.name}
                    <small>
                      {details.get(n.id)?.reason && <b>{details.get(n.id)?.reason} · </b>}
                      {nodeLabels[n.kind]}
                      {n.group && n.kind !== 'group' ? ' · ' + byName('group:' + n.group) : ''}
                    </small>
                    {details.get(n.id)?.snippet && (
                      <small className="hit-snippet">{details.get(n.id)?.snippet}</small>
                    )}
                  </span>
                </button>
              ))}
              <small>
                {results.length
                  ? `显示 ${Math.min(deep ? 60 : 9, results.length)} / ${answer?.total ?? results.length} 个节点`
                  : '无匹配节点'}
              </small>
            </div>
          )}
        </div>
        <GraphExport
          catalog={all.nodes}
          nodes={view.nodes}
          edges={view.lines}
          selected={chosen}
          files={files}
          json={exportContext}
          replay={!!replay}
        />
      </div>

      <div className="graph-columns">
        {left && (
          <nav className="atlas-nav">
            <header>
              学习导航<button onClick={() => nav(false)}>收起</button>
            </header>
            <small>已读 {done.length} 篇 · 根据已读与当前节点推荐</small>
            {nextDocs.map((n) => (
              <button key={n.id} onClick={() => focus(n.id)}>
                {n.name}
              </button>
            ))}
            <header>分区</header>
            {data.nodes
              .filter((n) => n.kind === 'group')
              .map((n) => (
                <button key={n.id} onClick={() => focus(n.id)}>
                  {n.name}
                </button>
              ))}
          </nav>
        )}
        <div className="graph-map">
          <div className="graph-toolbar">
            <div className="graph-segment">
              <button
                aria-pressed={!node && !cluster && mode === 'hubs'}
                onClick={() => set({ node: '', community: '', target: '', mode: 'hubs' })}
              >
                核心
              </button>
              <button
                aria-pressed={!node && !cluster && mode === 'all'}
                onClick={() =>
                  set({ node: '', community: '', target: '', mode: 'all', orbit: '1', compute: '1' })
                }
              >
                全图
              </button>
              <button
                aria-pressed={!node && !cluster && mode === 'sections'}
                onClick={() => {
                  set({ node: '', target: '', community: '', mode: 'sections' })
                  setActiveEdge('')
                }}
              >
                分区
              </button>
              <button
                aria-pressed={!node && !cluster && mode === 'concepts'}
                onClick={() => {
                  set({ node: '', target: '', community: '', mode: 'concepts' })
                  setActiveEdge('')
                }}
              >
                概念
              </button>
              <select
                aria-label="引用社群"
                value={community}
                onChange={(e) => {
                  set({ community: e.target.value, node: '', target: '' })
                  setActiveEdge('')
                }}
              >
                <option value="">引用社群</option>
                {data.communities.map((c) => (
                  <option key={c.id} value={c.id}>
                    {c.name.slice(0, 32)} · {c.members.length} 篇
                  </option>
                ))}
              </select>
            </div>
            {node && node.kind !== 'group' && !endpoint && (
              <div className="graph-segment" aria-label="邻居范围">
                {[1, 2].map((hop) => (
                  <button key={hop} aria-pressed={depth === hop} onClick={() => set({ depth: String(hop) })}>
                    {hop} 跳
                  </button>
                ))}
              </div>
            )}
          </div>
          <div className="graph-toolbar">
            <div className="graph-segment">
              <button
                aria-pressed={trace}
                title="展开文档摘录、版本、社群和会话轮次"
                onClick={() => {
                  const parent = trace && node?.origin ? node.origin : selected
                  set({
                    trace: trace ? '' : '1',
                    node: parent,
                    target: '',
                    rel: '',
                    ...(!trace && !node && !cluster ? { mode: 'all', orbit: '1' } : {}),
                  })
                  setActiveEdge('')
                }}
              >
                溯源层
              </button>
              <button aria-pressed={computed} onClick={() => set({ compute: computed ? '' : '1' })}>
                {computed ? '社群着色' : '计算社群'}
              </button>
              <button aria-pressed={spatial} onClick={() => set({ orbit: spatial ? '' : '1' })}>
                3D
              </button>
              <button
                aria-pressed={multi}
                onClick={() => {
                  if (!multi) finish(node ? [node.id] : [])
                  toggle(!multi)
                }}
              >
                多选
              </button>
              <button aria-pressed={lasso} onClick={() => draw(!lasso)}>
                套索
              </button>
              {chosen.length > 0 &&
                (selection.length || multi ? (
                  <button
                    onClick={() => {
                      finish([])
                      toggle(false)
                      restore(undefined)
                    }}
                  >
                    已选 {chosen.length} ×
                  </button>
                ) : (
                  <small>已选 {chosen.length}</small>
                ))}
              {chosen.length === 2 && (
                <button
                  onClick={() => {
                    set({ node: chosen[0], target: chosen[1], community: '', chat: '' })
                  }}
                >
                  连接 / 路径
                </button>
              )}
            </div>
            <label
              className="research-date"
              title="按 Git 作者日期还原当日最后一次文档提交，历史视图不叠加个人连线"
            >
              版本{' '}
              <input
                aria-label="入库时间轴"
                type="range"
                min="0"
                max={dates.length - 1}
                value={until ? Math.max(0, dates.indexOf(until)) : dates.length - 1}
                onChange={(e) =>
                  set({ until: dates[+e.target.value] === dates.at(-1) ? '' : dates[+e.target.value] })
                }
              />
              {until || dates.at(-1)}
            </label>
          </div>
          {until && (
            <div className="historic">
              {snapshot
                ? '历史正文与引用 · ' + snapshot.sha.slice(0, 7)
                : failed
                  ? '无法读取该日期的快照'
                  : '正在还原历史版本…'}{' '}
              <button onClick={() => set({ until: '' })}>回到当前</button>
            </div>
          )}
          {computed && (
            <div className="cluster-strip">
              {[...new Set(view.nodes.map((n) => partition.get(n.id)))].map((i) =>
                i === undefined ? null : (
                  <button
                    key={i}
                    onClick={() => {
                      finish(view.nodes.filter((n) => partition.get(n.id) === i).map((n) => n.id))
                      openChat(true)
                    }}
                  >
                    <i style={{ background: tint(i) }} />
                    社群 {i + 1}
                  </button>
                ),
              )}
            </div>
          )}
          {trace && (
            <div className="cluster-strip" aria-label="知识形式">
              <span>原始记录 → 摘录与笔记 → 结晶</span>
              {(['Trace', 'Unit', 'Crystal'] as const).map((layer) => (
                <button
                  key={layer}
                  onClick={() => {
                    finish(view.nodes.filter((n) => form(n) === layer).map((n) => n.id))
                    toggle(true)
                  }}
                  disabled={!view.nodes.some((n) => form(n) === layer)}
                >
                  {layer} · {view.nodes.filter((n) => form(n) === layer).length}
                </button>
              ))}
            </div>
          )}
          <div ref={canvas} className="graph-canvas">
            <Canvas
              marked={marked}
              partition={partition}
              lasso={lasso}
              finish={finish}
              nodes={view.nodes}
              overview={!node && !cluster && (mode === 'sections' || mode === 'concepts')}
              pathIds={frozen.path}
              edges={rendered}
              selected={selected}
              dark={dark}
              {...size}
              onSelect={pick}
              onEdge={(id: string) => {
                inspect(true)
                setActiveEdge(id)
                openChat(false)
              }}
            />
          </div>
          <div className="graph-status">
            <span>
              {trace ? '溯源 · ' : ''}
              {view.nodes.length} 个可见节点 · {view.lines.length} 条可见边
            </span>
            <span>
              {cluster
                ? `社群共 ${cluster.members.length} 篇`
                : node
                  ? '⌘/Ctrl 多选 · 点击关系查看证据'
                  : spatial
                    ? '拖动旋转 · 高度表示连接度'
                    : '选择节点展开'}
            </span>
          </div>
          <details className="graph-node-list">
            <summary>画布节点列表</summary>
            <div>
              {visibleNodes.map((n) => (
                <button key={n.id} onClick={() => pick(n.id)}>
                  <Dot node={n} />
                  {n.name}
                </button>
              ))}
            </div>
            {view.nodes.length > 14 && (
              <button className="graph-button" onClick={() => setExpanded(!expanded)}>
                {expanded ? '收起列表' : '显示全部可见节点'}
              </button>
            )}
          </details>
        </div>

        {!right && (
          <button className="drawer-toggle" onClick={() => inspect(true)}>
            展开详情 · 调查 · 体检
          </button>
        )}
        <aside className="graph-inspector" aria-label="图谱详情">
          <button className="drawer-toggle" onClick={() => inspect(false)}>
            收起详情 ↓
          </button>
          <div className="graph-segment research-tabs">
            <button aria-pressed={!review && !chat} onClick={() => openChat(false)}>
              详情
            </button>
            <button aria-pressed={!review && chat} onClick={() => openChat(true)}>
              调查对话
            </button>
            <button
              aria-pressed={review}
              onClick={() => {
                openChat(false, true)
              }}
            >
              知识体检
            </button>
          </div>
          {replay && (
            <p>
              回放 · {replay.turn.frame.date.slice(0, 16).replace('T', ' ')} · {replay.turn.frame.anchor}
            </p>
          )}
          {replay && (
            <button
              className="graph-button"
              onClick={() => {
                restore(undefined)
                finish([])
              }}
            >
              退出回放
            </button>
          )}
          {notice && (
            <p role="status" className="graph-notice">
              {notice}
            </p>
          )}
          {review ? (
            <Review
              graph={{ ...base, ...all, edges: [...all.edges, ...personal] }}
              files={files}
              save={save}
              focus={focus}
              propose={(a, b, reason) => {
                set({ node: a, target: b, community: '', review: '', until: '', chat: '' })
                propose({ a, b, reason })
                setActiveEdge('')
                setRelating(true)
                setNotice('候选关系尚未保存。请核对来源和连接理由。')
              }}
            />
          ) : chat ? (
            <Investigation
              model={model}
              configure={configure}
              frozen={frozen}
              frame={frame}
              nodes={view.nodes}
              edges={view.lines}
              threads={threads}
              files={files}
              save={save}
              record={record}
              active={thread}
              choose={choose}
              show={show}
            />
          ) : (
            <>
              {node ? (
                <>
                  <div className="graph-caption">
                    <Dot node={node} />
                    {nodeLabels[node.kind]}
                    {node.group && node.kind !== 'group' && ' · ' + byName('group:' + node.group)}
                  </div>
                  {!file && <h3>{node.name}</h3>}
                  {trace && (
                    <small>
                      {form(node)} · {semanticType(node)} · {node.date}
                    </small>
                  )}
                  {!file && node.abstract && <p>{node.abstract}</p>}
                  {node.origin && (
                    <div className="research-row">
                      {node.commit && (
                        <a
                          target="_blank"
                          rel="noreferrer"
                          className="source-row"
                          href={
                            repo +
                            '/blob/' +
                            node.commit +
                            '/' +
                            node.origin.split('/').map(encodeURIComponent).join('/')
                          }
                        >
                          打开历史正文 ↗
                        </a>
                      )}
                      {node.kind === 'topic' ? (
                        <button
                          className="graph-button"
                          onClick={() => set({ node: '', target: '', community: node.origin!, chat: '1' })}
                        >
                          调查主题
                        </button>
                      ) : (
                        <button className="graph-button" onClick={() => focus(node.origin!)}>
                          定位来源
                        </button>
                      )}
                      {node.kind === 'message' && (
                        <button
                          className="graph-button"
                          onClick={() => {
                            choose(node.origin!)
                            openChat(true)
                          }}
                        >
                          恢复会话
                        </button>
                      )}
                    </div>
                  )}
                  {file && <Editor key={file.id} existing file={file} save={save} />}
                  {node.path && (
                    <details className="graph-sub">
                      <summary>记录个人笔记</summary>
                      <Editor
                        key={node.id}
                        file={{
                          kind: '笔记',
                          body: '',
                          id: '',
                          title: node.name + ' · 笔记',
                          date: node.date || '',
                          sources: [node],
                          anchor: node.name,
                        }}
                        save={(a) =>
                          save({ ...a, id: 'local:' + crypto.randomUUID(), date: new Date().toISOString() })
                        }
                      />
                    </details>
                  )}
                  {threads.some((t) => t.id === selected) && (
                    <button
                      className="graph-button"
                      onClick={() => {
                        choose(selected)
                        openChat(true)
                      }}
                    >
                      恢复调查
                    </button>
                  )}
                  {node.history && (
                    <details>
                      <summary>
                        {node.date} 入库 · {node.history.length} 个版本
                      </summary>
                      {node.history.map((h) => (
                        <a
                          key={h.sha}
                          className="source-row"
                          href={repo + '/commit/' + h.sha}
                          target="_blank"
                          rel="noreferrer"
                        >
                          {h.date} · {h.sha.slice(0, 7)} ↗
                        </a>
                      ))}
                    </details>
                  )}
                  {node.aliases && <p>{node.aliases.slice(1).join(' · ')}</p>}
                  <div className="graph-actions">
                    {node.path && (
                      <>
                        <Link className="graph-button" to={documentLink(node.path)}>
                          <BookOpen size={15} />
                          {snapshot ? '阅读历史正文 ↗' : '阅读正文'}
                        </Link>
                        <Save path={node.path} />
                      </>
                    )}
                    {node.kind === 'group' && (
                      <Link className="graph-button" to={shelf(node.group!)}>
                        浏览目录
                        <ArrowUpRight size={14} />
                      </Link>
                    )}
                    <button
                      className="graph-button"
                      onClick={() => {
                        setPicking(true)
                        setQuery('')
                        setType('')
                        setQueryOpen(true)
                        input.current?.focus()
                      }}
                    >
                      <GitFork size={15} />
                      查找路径
                    </button>
                  </div>
                  {node.path && (
                    <div className="graph-source">
                      <a
                        href={
                          repo +
                          '/commits/' +
                          (snapshot?.sha || 'main') +
                          '/' +
                          node.path.split('/').map(encodeURIComponent).join('/')
                        }
                        target="_blank"
                        rel="noreferrer"
                      >
                        修订记录 ↗
                      </a>
                      {node.sourceUrl && (
                        <a href={node.sourceUrl} target="_blank" rel="noreferrer">
                          官方原文 ↗
                        </a>
                      )}
                    </div>
                  )}
                </>
              ) : (
                <>
                  <div className="graph-caption">
                    {cluster
                      ? '引用社群'
                      : mode === 'concepts'
                        ? '概念总览'
                        : mode === 'sections'
                          ? '分区总览'
                          : '关系网络'}
                  </div>
                  {summary && (
                    <details open>
                      <summary>本地模型导读 · Qwen3</summary>
                      <p>{summary}</p>
                      {cluster?.sources?.map((id) => (
                        <Link key={id} className="source-row" to={documentLink(id)}>
                          {byName(id)}
                        </Link>
                      ))}
                    </details>
                  )}
                  {topic && (
                    <section className="investigation">
                      <div className="research-row">
                        {topic.entities.map(([id, total]) => (
                          <button key={id} onClick={() => focus(id)}>
                            {byName(id)} · {total}
                          </button>
                        ))}
                      </div>
                      {topic.related.length > 0 && (
                        <details>
                          <summary>跨社群引用 · {topic.related.length} 个主题</summary>
                          {topic.related.map(([id, refs]) => (
                            <details key={id}>
                              <summary>
                                {byName(id)} · {refs.length} 条
                              </summary>
                              <button onClick={() => set({ community: id, node: '', target: '' })}>
                                调查此主题
                              </button>
                              {refs.map((e) => (
                                <Link key={e.id} className="source-row" to={documentLink(e.source)}>
                                  {byName(e.source)} → {byName(e.target)} · {e.evidence}
                                </Link>
                              ))}
                            </details>
                          ))}
                        </details>
                      )}
                    </section>
                  )}
                  <h3>{cluster?.name || '找到下一篇值得读的内容'}</h3>
                  <p>
                    {cluster
                      ? `社群含 ${cluster.members.length} 篇内容，以引用连接度最高的文章命名。`
                      : mode === 'concepts'
                        ? '连线表示同一批文档的标题或小节提到两个概念。'
                        : mode === 'hubs' || mode === 'all'
                          ? '节点大小表示连接度。圈选一组节点，打开调查对话查看来源和桥接关系。'
                          : '连线表示分区之间的正文引用。点击分区或搜索一个概念，展开对应节点。'}
                  </p>
                </>
              )}
              {selected && !node && <p role="status">该节点可能已改名或移除，请重新搜索。</p>}
              {endpoint && node && (
                <section className="graph-sub">
                  <div className="graph-caption">
                    到 {endpoint.name}
                    <button
                      title="清除路径"
                      onClick={() => {
                        set({ target: '' })
                        setRelating(false)
                        setActiveEdge('')
                      }}
                    >
                      <X size={15} />
                    </button>
                  </div>
                  <label className="graph-check">
                    <input
                      type="checkbox"
                      checked={ordered}
                      onChange={(e) => set({ directed: e.target.checked ? '1' : '' })}
                    />
                    仅沿连线方向
                  </label>
                  <p className="graph-hint">路径基于已启用的正文与概念关系，跳过分区收录边。</p>
                  {path ? (
                    <>
                      <div className="graph-actions">
                        <button
                          className="graph-button"
                          onClick={() => {
                            if (manual) {
                              advance((step + 1) % path.nodes.length)
                              return
                            }
                            if (step < 0 || step === path.nodes.length - 1) advance(0)
                            play(!playing)
                          }}
                        >
                          {manual
                            ? '下一步'
                            : playing
                              ? '暂停路径'
                              : step >= 0 && step < path.nodes.length - 1
                                ? '继续路径'
                                : '播放路径'}
                        </button>
                        {step >= 0 && (
                          <button
                            onClick={() => {
                              advance(-1)
                              play(false)
                            }}
                          >
                            重置
                          </button>
                        )}
                      </div>
                      {step >= 0 && (
                        <p aria-live="polite">
                          {step + 1} / {path.nodes.length} · {byName(path.nodes[step])}{' '}
                          {path.edges[step - 1]?.evidence}
                        </p>
                      )}
                      <ol className="graph-path">
                        {path.nodes.map((id, i) => (
                          <li key={id}>
                            <button onClick={() => focus(id)}>{byName(id)}</button>
                            {path.edges[i] && (
                              <button className="path-edge" onClick={() => setActiveEdge(path.edges[i].id)}>
                                <ArrowDown size={12} />
                                {path.edges[i].label || edgeLabels[path.edges[i].kind]}
                                {path.edges[i].source !== id ? '（逆向）' : ''}
                              </button>
                            )}
                          </li>
                        ))}
                      </ol>
                    </>
                  ) : (
                    <p>当前关系筛选下没有可达路径。</p>
                  )}
                  {!until && node.id !== endpoint.id && (
                    <button className="graph-button" onClick={() => setRelating(!relating)}>
                      添加个人连线
                    </button>
                  )}
                  {relating && (
                    <form key={node.id + endpoint.id} className="graph-link-form" onSubmit={saveLink}>
                      {suggested && (
                        <div className="review-source">
                          <strong>连线建议 · 请核对两篇原文</strong>
                          {[node, endpoint].map((n) => (
                            <div key={n.id}>
                              <Link className="source-row" to={documentLink(n.path!)}>
                                {n.name} ↗
                              </Link>
                              <p>{n.abstract}</p>
                            </div>
                          ))}
                        </div>
                      )}
                      <label>
                        关系名称
                        <input
                          name="relation"
                          defaultValue={suggested ? '延伸阅读' : ''}
                          list="evolves"
                          required
                          maxLength={40}
                          placeholder="例如：给出实现示例"
                        />
                      </label>
                      <label>
                        <datalist id="evolves">
                          {['替代', '补充', '佐证', '反驳'].map((v) => (
                            <option key={v}>{v}</option>
                          ))}
                        </datalist>
                        连接理由
                        <textarea name="reason" defaultValue={suggested} required maxLength={360} />
                      </label>
                      <button className="graph-button" type="submit">
                        保存到本浏览器
                      </button>
                    </form>
                  )}
                </section>
              )}
              {edge && (
                <section className="graph-sub">
                  <div className="graph-caption">
                    {edge.label || edgeLabels[edge.kind]}
                    <button title="关闭关系详情" onClick={() => setActiveEdge('')}>
                      <X size={15} />
                    </button>
                  </div>
                  <p>
                    {byName(edge.source)} {'count' in edge && edge.count ? '↔' : '→'} {byName(edge.target)}
                  </p>
                  <p>
                    {'count' in edge && edge.count
                      ? mode === 'concepts'
                        ? edge.count + ' 篇共同提及的文档'
                        : edge.count + ' 条跨分区正文引用'
                      : edge.evidence}
                  </p>
                  {edge.proof?.map((id) => (
                    <Link className="source-row" key={id} to={documentLink(id)}>
                      {byName(id)} · {nodes.get(id)?.date}
                    </Link>
                  ))}
                  {nodes.get(edge.source)?.path && (
                    <div className="graph-source">
                      <Link to={documentLink(edge.source)}>打开来源</Link>
                      {/^第 (\d+) 行/.test(edge.evidence) && (
                        <a
                          target="_blank"
                          rel="noreferrer"
                          href={
                            repo +
                            '/blob/' +
                            (snapshot?.sha || 'main') +
                            '/' +
                            edge.source.split('/').map(encodeURIComponent).join('/') +
                            '#L' +
                            edge.evidence.match(/^第 (\d+) 行/)?.[1]
                          }
                        >
                          定位原文行号 ↗
                        </a>
                      )}
                    </div>
                  )}
                  {edge.kind === 'personal' && (
                    <button
                      className="graph-button"
                      onClick={() => {
                        const next = personal.filter((e) => e.id !== edge.id)
                        if (!storeLocal('fde-graph-links-v1', next)) {
                          setNotice('无法更新浏览器内的连线。')
                          return
                        }
                        undo.current.push(personal)
                        setPersonal(next)
                        setActiveEdge('')
                      }}
                    >
                      删除个人连线
                    </button>
                  )}
                </section>
              )}
              <details className="graph-sub" open={!node}>
                <summary>关系筛选</summary>
                <div className="graph-filters">
                  {Object.entries(edgeLabels)
                    .filter(([key]) => trace || !['evolves', 'derived', 'member', 'message'].includes(key))
                    .map(([key, label]) => {
                      const kind = key as GraphEdge['kind']
                      return (
                        <label className="graph-check" key={key}>
                          <input
                            type="checkbox"
                            checked={kinds.includes(kind)}
                            onChange={(e) =>
                              setKinds(e.target.checked ? [...kinds, kind] : kinds.filter((k) => k !== kind))
                            }
                          />
                          {label}
                        </label>
                      )
                    })}
                </div>
              </details>
              <section className="graph-sub">
                <div className="graph-caption">
                  {node
                    ? `直接关系 · ${entries.length} / ${allAdjacency.get(node.id)?.length || 0}`
                    : cluster
                      ? '社群文档'
                      : mode === 'concepts'
                        ? '概念'
                        : '可见节点'}
                </div>
                <div className="graph-links">
                  {node && node.kind !== 'group'
                    ? entries.map((e) => {
                        const next = nodes.get(neighbor(e, node.id))!
                        return (
                          <div key={e.id}>
                            <button onClick={() => pick(next.id)}>
                              <Dot node={next} />
                              {next.name}
                            </button>
                            <button
                              className="graph-relation"
                              title={e.evidence}
                              onClick={() => setActiveEdge(e.id)}
                            >
                              {e.source === node.id ? '→' : '←'} {e.label || edgeLabels[e.kind]}
                            </button>
                          </div>
                        )
                      })
                    : (cluster
                        ? cluster.members.map((id) => nodes.get(id)!)
                        : node
                          ? data.nodes.filter((n) => n.path && n.group === node.group)
                          : view.nodes
                      ).map((n) => (
                        <div key={n.id}>
                          <button onClick={() => pick(n.id)}>
                            <Dot node={n} />
                            {n.name}
                          </button>
                        </div>
                      ))}
                </div>
              </section>
              <details className="graph-sub">
                <summary>探索记录</summary>
                <button
                  className="graph-button"
                  onClick={() => {
                    const url = '?' + params.toString()
                    const next = [
                      {
                        url,
                        at: new Date().toISOString(),
                        name:
                          [node?.name, endpoint?.name].filter(Boolean).join(' → ') ||
                          cluster?.name ||
                          '图谱总览',
                      },
                      ...sessions.filter((s) => s.url !== url),
                    ].slice(0, 16)
                    if (storeLocal('fde-graph-sessions-v1', next)) {
                      setSessions(next)
                      setNotice('已保存视图。')
                    } else setNotice('当前浏览器无法保存视图。')
                  }}
                >
                  <Bookmark size={14} />
                  保存当前视图
                </button>
                {sessions.map((s) => (
                  <Link
                    className="graph-session"
                    key={s.url}
                    to={s.url}
                    title={s.at}
                    onClick={() => setActiveEdge('')}
                  >
                    {s.name}
                  </Link>
                ))}
              </details>
            </>
          )}
        </aside>
      </div>
    </section>
  )
}

function Dot({ node }: { node: GraphNode }) {
  return <i className="graph-dot" aria-hidden="true" style={{ background: colors[node.kind] }} />
}
