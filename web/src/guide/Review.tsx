import { Link } from 'react-router-dom'
import { useState } from 'react'
import type { GraphNode, KnowledgeGraph } from '../types/graph'
import type { Artifact } from './research'
import { refreshDraft, checkSources, disconnected, revision, similarFiles, suggestions } from './quality'
import { graphHref } from './graph-model'
import { link, repo } from './data'

export default function Review({
  graph,
  files,
  save,
  focus,
  propose,
}: {
  propose: (a: string, b: string, reason: string) => void
  graph: KnowledgeGraph
  files: Artifact[]
  save: (f: Artifact) => boolean
  focus: (id: string) => void
}) {
  const [examined, examine] = useState<GraphNode>()
  const [limit, more] = useState(8)
  const nodes = new Map(graph.nodes.map((n) => [n.id, n]))
  const issues = files
    .map((file) => ({ file, flags: checkSources(file, nodes) }))
    .sort((a, b) => b.flags.length - a.flags.length)
  const isolated = disconnected(graph.nodes, graph.edges)
  const duplicates = files.flatMap((f, i) =>
    similarFiles(files.slice(i + 1), f.id, f.title, f.body).map((d) => ({ ...d, other: f })),
  )
  const candidates = examined ? suggestions(examined, graph.nodes, graph.edges) : []
  const docs = graph.nodes.filter((n) => n.path && !n.navigation)
  const sources = new Set(
    graph.edges.filter((e) => e.kind === 'reference' && e.evidence).map((e) => e.source),
  )
  const single = new Set(isolated.map((n) => n.id))
  const evidence = (n: GraphNode) => !!n.sourceUrl || sources.has(n.id)
  const cutoff = Date.parse(graph.dates?.at(-1) || '') - 90 * 86400000
  const recent = (n: GraphNode) => Date.parse(n.history?.[0]?.date || '') >= cutoff
  const healthy = docs.filter((n) => recent(n) && evidence(n) && !single.has(n.id))
  const percent = (n: number) => Math.round((n * 100) / Math.max(1, docs.length)) + '%'
  const bridges = (graph.discoveries || []).filter(
    (b) =>
      !graph.edges.some(
        (e) =>
          e.kind === 'personal' &&
          ((e.source === b.source && e.target === b.id) || (e.source === b.id && e.target === b.source)),
      ),
  )
  const open = (n: GraphNode) => (n.path ? link(n.path) : graphHref(n.id))
  return (
    <div className="investigation review-panel">
      <div className="review-metrics">
        {[
          [issues.filter((i) => i.flags.length).length, '来源异常'],
          [duplicates.length, '疑似重复'],
          [isolated.length, '独立文档'],
        ].map(([v, name]) => (
          <span key={name}>
            <b>{v}</b>
            {name}
          </span>
        ))}
      </div>
      <details>
        <summary>文档健康度 · {percent(healthy.length)} 达标</summary>
        <p>
          共 {docs.length} 篇正文。达标需有可追溯依据、近 90 天有 Git
          修订且有正文直连。修订时间不代表事实有效期。
        </p>
        <p>证据覆盖 {percent(docs.filter(evidence).length)} · 官方原文或正文引用</p>
        <p>
          近期修订 {percent(docs.filter(recent).length)} · 以最近入库日 {graph.dates?.at(-1)} 为准
        </p>
        {docs
          .filter((n) => !recent(n))
          .slice(0, 8)
          .map((n) => (
            <button className="source-row" key={n.id} onClick={() => focus(n.id)}>
              {n.history?.[0]?.date || '日期未知'} · {n.name}
            </button>
          ))}
      </details>
      <details>
        <summary>跨分区发现 · {bridges.length}</summary>
        <p>结合语义向量与共同用语生成。相似度只用于排序，请核对两篇正文后再连线。</p>
        {bridges.map((b) => {
          const reason = '语义相似度 ' + (b.score / 100).toFixed(2) + ' · ' + b.terms.join('、')
          return (
            <div className="review-source" key={b.source + b.id}>
              <Link to={link(b.source)}>{nodes.get(b.source)?.name}</Link> ↔{' '}
              <Link to={link(b.id)}>{nodes.get(b.id)?.name}</Link>
              <p>{reason}</p>
              <button onClick={() => propose(b.source, b.id, reason)}>核对连线</button>
            </div>
          )
        })}
      </details>
      <details>
        <summary>版本变化 · {graph.events?.length || 0}</summary>
        <p>按相邻日期正文差异和否定词筛选，候选需对照上下文确认。</p>
        {graph.events?.map((e) => (
          <div className="review-source" key={e.sha + e.id}>
            <b>
              {e.kind} · {e.date}
            </b>
            <p>{nodes.get(e.id)?.name || e.id}</p>
            {e.before && <p>原文 · {e.before}</p>}
            <p>更新 · {e.after}</p>
            <a href={repo + '/blob/' + e.sha + '/' + e.id} target="_blank" rel="noreferrer">
              核对历史版本 ↗
            </a>
          </div>
        ))}
      </details>
      <h3>成果与来源</h3>
      <p>对照当前资料库的 Git 版本与保存时的证据。复核只记录确认时间和版本，保留原始摘录。</p>
      {!files.length && <p>保存笔记、报告或结晶后，可在这里核对来源。</p>}
      {issues.map(({ file, flags }) => (
        <details key={file.id}>
          <summary>
            {flags.length ? '待复核 · ' + flags.length : file.review ? '已复核' : '未复核'}　{file.title}
          </summary>
          <button onClick={() => focus(file.id)}>查看成果</button>
          {file.review && <p>上次复核 · {new Date(file.review.at).toLocaleDateString()}</p>}
          {file.sources.map((s) => {
            const current = nodes.get(s.id),
              flag = flags.find((f) => f.original.id === s.id)
            return (
              <div key={s.id} className="review-source">
                {current ? (
                  <Link to={open(current)}>{current.name} ↗</Link>
                ) : (
                  <strong>{s.name} · 来源已移除</strong>
                )}
                {flag && (
                  <>
                    <p>保存时 · {s.abstract || s.name}</p>
                    {current && <p>当前 · {current.abstract || current.name}</p>}
                    {s.path && current?.history && /^[a-f0-9]{40}$/.test(flag.stored) && (
                      <a
                        href={repo + '/compare/' + flag.stored + '...' + current.history[0].sha}
                        target="_blank"
                        rel="noreferrer"
                      >
                        比较两次提交 ↗
                      </a>
                    )}
                  </>
                )}
              </div>
            )
          })}
          {flags.length > 0 && flags.every((f) => f.live) && (
            <details>
              <summary>预览来源更新建议</summary>
              <p>{refreshDraft(file, nodes, graph.edges)?.body.slice(file.body.length)}</p>
              <button
                onClick={() => {
                  const draft = refreshDraft(file, nodes, graph.edges)
                  if (draft) save(draft)
                }}
              >
                追加更新并保留旧版，转为待复核
              </button>
            </details>
          )}
          <button
            disabled={!file.sources.length || flags.some((f) => !f.live)}
            onClick={() =>
              save({
                ...file,
                review: {
                  at: new Date().toISOString(),
                  versions: Object.fromEntries(file.sources.map((n) => [n.id, revision(nodes.get(n.id)!)])),
                },
              })
            }
          >
            我已核对全部来源
          </button>
        </details>
      ))}
      {duplicates.length > 0 && (
        <>
          <h3>重复候选</h3>
          {duplicates.map(({ file, other, reason }) => (
            <div className="review-source" key={file.id + other.id}>
              {reason} · <button onClick={() => focus(other.id)}>{other.title}</button> /{' '}
              <button onClick={() => focus(file.id)}>{file.title}</button>
            </div>
          ))}
        </>
      )}
      <h3>独立文档</h3>
      <p>以下文章没有正文直连。选择文章，按语义相似度、共同概念和关键词查找候选。确认后才会保存个人连线。</p>
      {isolated.slice(0, limit).map((n) => (
        <div className="suggestion" key={n.id}>
          <button
            className="source-row"
            aria-expanded={examined?.id === n.id}
            onClick={() => examine(examined?.id === n.id ? undefined : n)}
          >
            {n.name}
          </button>
          {examined?.id === n.id && (
            <div>
              <button onClick={() => focus(n.id)}>查看节点</button> <Link to={open(n)}>阅读正文 ↗</Link>
              {candidates.length ? <h4>建议连线</h4> : <p>暂时没有足够的共同依据。</p>}
              {candidates.map((c) => (
                <div key={c.node.id} className="review-source">
                  <Link to={open(c.node)}>{c.node.name} ↗</Link>
                  <p>{c.reason}</p>
                  <button onClick={() => propose(n.id, c.node.id, c.reason)}>核对连线</button>
                </div>
              ))}
            </div>
          )}
        </div>
      ))}
      {isolated.length > limit && (
        <button onClick={() => more(limit + 20)}>查看更多 · 剩余 {isolated.length - limit}</button>
      )}
    </div>
  )
}
