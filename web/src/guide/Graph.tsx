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
  Download,
  Network,
  Bookmark,
} from 'lucide-react'
import { contentUrl } from '../lib/paths'
import { link, repo, shelf, useStudy } from './data'
import { Save } from './Resources'
import GraphCanvas from './GraphCanvas'
import { edgeLabels, nodeLabels, type GraphEdge, type GraphNode, type KnowledgeGraph } from '../types/graph'
import { colors, indexEdges, neighbor, neighborhood, searchNodes, shortestPath } from './graph-model'
import './graph.css'

const limit = 65
const initialKinds = [
  'contains',
  'reference',
  'mentions',
  'prerequisite',
  'example',
  'personal',
] as GraphEdge['kind'][]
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

function Explorer({ data }: { data: KnowledgeGraph }) {
  const [params, update] = useSearchParams()
  const selected = params.get('node') || ''
  const target = params.get('target') || ''
  const community = params.get('community') || ''
  const depth = params.get('depth') === '2' ? 2 : 1
  const ordered = params.get('directed') === '1'
  const mode = params.get('mode') || 'sections'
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
    update(updated)
  }
  const [personal, setPersonal] = useState(() => readLocal<GraphEdge[]>('fde-graph-links-v1', []))
  const [sessions, setSessions] = useState(() => readLocal<Snapshot[]>('fde-graph-sessions-v1', []))
  const [notice, setNotice] = useState('')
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
  const edges = useMemo(
    () => [...data.edges, ...personal.filter((e) => nodes.get(e.source)?.path && nodes.get(e.target)?.path)],
    [data, personal, nodes],
  )
  const active = useMemo(() => edges.filter((e) => kinds.includes(e.kind)), [edges, kinds])
  const adjacency = useMemo(() => indexEdges(active), [active])
  const allAdjacency = useMemo(() => indexEdges(edges), [edges])
  const node = nodes.get(selected)
  const endpoint = nodes.get(target)
  const cluster = data.communities.find((c) => c.id === community)
  const path = useMemo(
    () =>
      node && endpoint
        ? shortestPath(indexEdges(active.filter((e) => e.kind !== 'contains')), node.id, endpoint.id, ordered)
        : null,
    [active, node, endpoint, ordered],
  )
  const results = useMemo(
    () =>
      searchNodes(
        data.nodes.filter((n) => (!type || n.kind === type) && (!picking || n.id !== selected)),
        query,
      ),
    [data, type, picking, selected, query],
  )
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
    const overview = !node && !cluster
    const overviewNodes = data.nodes.filter((n) =>
      mode === 'concepts' ? n.kind === 'concept' : n.kind === 'group',
    )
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
        : new Set(cluster ? cluster.members.slice(0, limit) : overviewNodes.map((n) => n.id))
    const highlighted = new Set(path?.edges.map((e) => e.id))
    const lines: (GraphEdge & { highlighted: boolean; count?: number })[] = active
      .filter((e) => visible.has(e.source) && visible.has(e.target))
      .map((e) => ({ ...e, highlighted: highlighted.has(e.id) }))
    if (overview) {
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
      } else if (mode === 'concepts' && kinds.includes('mentions')) {
        const documents = new Map<string, GraphEdge[]>()
        for (const edge of data.edges) {
          if (edge.kind !== 'mentions') continue
          if (!documents.has(edge.source)) documents.set(edge.source, [])
          documents.get(edge.source)!.push(edge)
        }
        for (const refs of documents.values()) {
          const concepts = refs.map((e) => e.target).sort()
          for (let i = 0; i < concepts.length; i++)
            for (let j = i + 1; j < concepts.length; j++) {
              const source = concepts[i],
                target = concepts[j],
                id = source + '/' + target
              if (!aggregated.has(id))
                aggregated.set(id, {
                  id,
                  source,
                  target,
                  kind: 'mentions',
                  count: 0,
                  highlighted: false,
                  evidence: '',
                })
              aggregated.get(id)!.count++
            }
        }
        lines.push(...[...aggregated.values()].filter((e) => e.count >= 3))
      }
    }
    return { nodes: data.nodes.filter((n) => visible.has(n.id)), lines }
  }, [node, cluster, path, mode, depth, adjacency, nodes, active, data, kinds])
  const edge = view.lines.find((e) => e.id === activeEdge) || edges.find((e) => e.id === activeEdge)
  const visibleNodes = expanded ? view.nodes : view.nodes.slice(0, 14)
  const byName = (id: string) => nodes.get(id)?.name || id

  function set(values: Record<string, string>) {
    const next = new URLSearchParams(params)
    for (const [key, value] of Object.entries(values)) {
      if (value) next.set(key, value)
      else next.delete(key)
    }
    update(next)
  }
  function focus(id: string) {
    set({ node: id, target: '', community: '' })
    setActiveEdge('')
    setExpanded(false)
    setQueryOpen(false)
    setRelating(false)
  }
  function pick(id: string, extend = false) {
    if (picking || (extend && node && node.id !== id)) {
      set({ target: id })
      setPicking(false)
      setQueryOpen(false)
      setActiveEdge('')
      setRelating(false)
    } else focus(id)
  }
  function saveLink(event: FormEvent<HTMLFormElement>) {
    event.preventDefault()
    if (!node?.path || !endpoint?.path || node.id === endpoint.id) return
    const fields = new FormData(event.currentTarget)
    const label = String(fields.get('relation')).trim()
    const reason = String(fields.get('reason')).trim()
    if (!label || !reason) return
    const id = JSON.stringify([node.id, endpoint.id, 'personal', label.toLowerCase()])
    const next = [
      ...personal.filter((e) => e.id !== id),
      { id, source: node.id, target: endpoint.id, kind: 'personal' as const, label, evidence: reason },
    ]
    if (!storeLocal('fde-graph-links-v1', next)) {
      setNotice('当前浏览器无法保存连线。')
      return
    }
    setPersonal(next)
    setRelating(false)
    setActiveEdge(id)
    setNotice('已保存个人连线。')
    if (!kinds.includes('personal')) setKinds([...kinds, 'personal'])
  }
  function exportContext() {
    const ids = new Set([...view.nodes.map((n) => n.id), selected, target].filter(Boolean))
    const context = {
      version: 1,
      url: location.href,
      filters: kinds,
      selection: [selected, target].filter(Boolean),
      nodes: data.nodes.filter((n) => ids.has(n.id)),
      edges: path ? path.edges : view.lines.filter((e) => ids.has(e.source) && ids.has(e.target)),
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
    <section className="box graph-workbench" aria-label="知识图谱">
      <header className="box-head">
        <h2>
          <Network />
          知识图谱
        </h2>
        <span>
          {data.nodes.filter((n) => n.path).length} 篇文档 ·{' '}
          {data.edges.filter((e) => e.kind !== 'contains').length} 条关联
        </span>
      </header>
      <div className="graph-tools">
        <button
          className="graph-button"
          onClick={() => {
            set({ node: '', target: '', community: '', depth: '', mode: '' })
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
                  title="关闭节点搜索"
                  onClick={() => {
                    setQueryOpen(false)
                    setPicking(false)
                  }}
                >
                  <X size={15} />
                </button>
              </div>
              {results.slice(0, 9).map((n) => (
                <button key={n.id} onClick={() => pick(n.id)}>
                  <Dot node={n} />
                  <span>
                    {n.name}
                    <small>
                      {nodeLabels[n.kind]}
                      {n.group && n.kind !== 'group' ? ' · ' + byName('group:' + n.group) : ''}
                    </small>
                  </span>
                </button>
              ))}
              <small>
                {results.length
                  ? `显示 ${Math.min(9, results.length)} / ${results.length} 个节点`
                  : '无匹配节点'}
              </small>
            </div>
          )}
        </div>
        <button className="graph-button" onClick={exportContext} title="下载当前可见节点与关系">
          <Download size={15} />
          导出视图
        </button>
      </div>

      <div className="graph-columns">
        <div className="graph-map">
          <div className="graph-toolbar">
            <div className="graph-segment">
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
          <div ref={canvas} className="graph-canvas">
            <GraphCanvas
              nodes={view.nodes}
              overview={!node && !cluster}
              pathIds={path?.nodes}
              edges={view.lines}
              selected={selected}
              dark={dark}
              {...size}
              onSelect={pick}
              onEdge={(id) => setActiveEdge(id)}
            />
          </div>
          <div className="graph-status">
            <span>
              {view.nodes.length} 个可见节点 · {view.lines.length} 条可见边
            </span>
            <span>
              {cluster
                ? `社群共 ${cluster.members.length} 篇`
                : node
                  ? '点连线查证据 · ⌘/Ctrl 点击选终点'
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

        <aside className="graph-inspector" aria-label="图谱详情">
          {node ? (
            <>
              <div className="graph-caption">
                <Dot node={node} />
                {nodeLabels[node.kind]}
                {node.group && node.kind !== 'group' && ' · ' + byName('group:' + node.group)}
              </div>
              <h3>{node.name}</h3>
              {node.aliases && <p>{node.aliases.slice(1).join(' · ')}</p>}
              <div className="graph-actions">
                {node.path && (
                  <>
                    <Link className="graph-button" to={link(node.path)}>
                      <BookOpen size={15} />
                      阅读正文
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
                    href={repo + '/commits/main/' + node.path.split('/').map(encodeURIComponent).join('/')}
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
                {cluster ? '引用社群' : mode === 'concepts' ? '概念总览' : '分区总览'}
              </div>
              <h3>{cluster?.name || '找到下一篇值得读的内容'}</h3>
              <p>
                {cluster
                  ? `社群含 ${cluster.members.length} 篇内容，以引用连接度最高的文章命名。`
                  : mode === 'concepts'
                    ? '连线表示同一批文档的标题或小节提到两个概念。'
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
              ) : (
                <p>当前关系筛选下没有可达路径。</p>
              )}
              {node.path && endpoint.path && node.id !== endpoint.id && (
                <button className="graph-button" onClick={() => setRelating(!relating)}>
                  添加个人连线
                </button>
              )}
              {relating && (
                <form className="graph-link-form" onSubmit={saveLink}>
                  <label>
                    关系名称
                    <input name="relation" required maxLength={40} placeholder="例如：给出实现示例" />
                  </label>
                  <label>
                    连接理由
                    <textarea name="reason" required maxLength={360} />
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
              {nodes.get(edge.source)?.path && (
                <div className="graph-source">
                  <Link to={link(edge.source)}>打开来源</Link>
                  {/^第 (\d+) 行/.test(edge.evidence) && (
                    <a
                      target="_blank"
                      rel="noreferrer"
                      href={
                        repo +
                        '/blob/main/' +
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
              {Object.entries(edgeLabels).map(([key, label]) => {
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
                    : '知识分区'}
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
                      [node?.name, endpoint?.name].filter(Boolean).join(' → ') || cluster?.name || '图谱总览',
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
          {notice && (
            <p role="status" className="graph-notice">
              {notice}
            </p>
          )}
        </aside>
      </div>
    </section>
  )
}

function Dot({ node }: { node: GraphNode }) {
  return <i className="graph-dot" aria-hidden="true" style={{ background: colors[node.kind] }} />
}
