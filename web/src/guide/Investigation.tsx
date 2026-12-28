import { useEffect, useRef, useState } from 'react'
import { Link } from 'react-router-dom'
import type { GraphNode, GraphEdge } from '../types/graph'
import { investigate, type Artifact, type Thread, type Turn, type Frame } from './research'

import { Editor } from './Artifacts'
import { link } from './data'
import { graphHref } from './graph-model'

export default function Investigation({
  frame,
  nodes,
  edges,
  threads,
  save,
  record,
  show,
  files,
  active,
  choose,
}: {
  frame: Frame
  nodes: GraphNode[]
  edges: GraphEdge[]
  threads: Thread[]
  save: (a: Artifact) => void
  record: (t: Thread[]) => void
  show: (turn: Turn, step: number, replay: boolean) => void
  files: Artifact[]
  active: string
  choose: (id: string) => void
}) {
  const [question, ask] = useState(''),
    [busy, wait] = useState(false),
    [status, notify] = useState('')

  const current = threads.find((t) => t.id === active)
  const last = current?.turns.at(-1)
  const latest = useRef(frame)
  useEffect(() => {
    latest.current = frame
  }, [frame])
  const pending = useRef(false)
  const scroll = useRef<HTMLDivElement>(null)
  useEffect(() => {
    if (scroll.current) scroll.current.scrollTop = scroll.current.scrollHeight
  }, [last])
  async function send(text: string) {
    if (!text.trim() || pending.current || !nodes.length) return
    pending.current = true
    wait(true)
    notify('')
    ask('')
    const turn = investigate(
      text,
      { ...frame, date: new Date().toISOString() },
      nodes,
      edges,
      threads,
      new URLSearchParams(frame.url).get('directed') === '1',
    )
    const history = current?.turns || []
    for (const [i, c] of turn.commands.entries()) {
      if (!c.ids.length) continue
      if (latest.current.url === frame.url && latest.current.selection.join() === frame.selection.join())
        show(turn, i, false)
      await new Promise((r) => setTimeout(r, 180))
    }
    const thread = {
      id: active || 'thread:' + crypto.randomUUID(),
      title: current?.title || text.slice(0, 48),
      turns: [...history, turn],
    }
    record([thread, ...threads.filter((t) => t.id !== thread.id)])
    choose(thread.id)
    wait(false)
    pending.current = false
  }
  const anchor =
    frame.anchor ||
    frame.selection
      .slice(0, 3)
      .map((id) => nodes.find((n) => n.id === id)?.name)
      .join('、')
  function share(t: Thread) {
    const url = URL.createObjectURL(new Blob([JSON.stringify(t)], { type: 'application/json' }))
    const a = document.createElement('a')
    a.href = url
    a.download = 'fde-investigation.json'
    a.click()
    setTimeout(() => URL.revokeObjectURL(url), 1000)
  }
  return (
    <div className="investigation">
      <div className="research-anchor">
        正在调查 · {anchor || '当前画布'}
        <br />
        {nodes.length} 个节点 · {edges.length} 条关系 · 离线分析
      </div>
      {frame.summary && (
        <details open={!last}>
          <summary>Qwen3 · 离线导读</summary>
          {frame.summary}
        </details>
      )}
      <div className="research-row">
        <select disabled={busy} aria-label="调查历史" value={active} onChange={(e) => choose(e.target.value)}>
          <option value="">新调查</option>
          {threads.map((t) => (
            <option key={t.id} value={t.id}>
              {t.title} · {t.turns.length} 轮
            </option>
          ))}
        </select>
        {current && <button onClick={() => share(current)}>导出会话</button>}
      </div>
      <div className="research-history" ref={scroll}>
        {current?.turns.map((v, i) => (
          <article key={v.frame.date + i}>
            <strong>{v.question}</strong>
            <div className="research-row">
              {v.commands.map((c, k) => (
                <button key={k} onClick={() => show(v, k, true)}>
                  ↺ {k + 1} ·{' '}
                  {c.type === 'highlight_path'
                    ? '路径'
                    : c.type === 'select_community'
                      ? '社群'
                      : k
                        ? '高亮'
                        : '选区'}
                </button>
              ))}
            </div>
            <div className="research-text">{v.answer}</div>
            {v.draft && !files.some((f) => f.id === v.draft?.id) ? (
              <Editor file={v.draft} save={save} />
            ) : (
              <>
                {v.draft && <Link to={graphHref(v.draft.id)}>已保存 · 查看成果</Link>}
                {v.sources.map((s, j) => (
                  <Link key={s.id} className="source-row" to={s.path ? link(s.path) : graphHref(s.id)}>
                    [{j + 1}] {s.name}
                  </Link>
                ))}
              </>
            )}
          </article>
        ))}
      </div>
      {busy && <p role="status">正在分析冻结的画布…</p>}
      <div className="research-row">
        {[
          '主题概览',
          '最短路径',
          '矛盾与演化',
          '桥接节点',
          '来源证据',
          '历史会话',
          '生成结晶',
          '起草报告',
          '博客草稿',
        ].map((q) => (
          <button key={q} disabled={busy} onClick={() => send(q)}>
            {q}
          </button>
        ))}
      </div>
      <form
        onSubmit={(e) => {
          e.preventDefault()
          send(question)
        }}
      >
        <textarea
          rows={2}
          aria-label="图谱问题"
          placeholder="这组文档如何关联？"
          value={question}
          onChange={(e) => ask(e.target.value)}
        />
        <button className="primary" disabled={busy || !question.trim()}>
          发送
        </button>
      </form>
      {status && <p role="status">{status}</p>}
      <details>
        <summary>导入分享的调查</summary>
        <input
          aria-label="导入调查"
          type="file"
          accept=".json"
          disabled={busy}
          onChange={async (e) => {
            try {
              const file = e.target.files?.[0]
              if (!file || file.size > 4000000) throw Error()
              const t: Thread = JSON.parse(await file.text())
              if (typeof t.title !== 'string' || !Array.isArray(t.turns) || !t.turns.length) throw Error()
              for (const v of t.turns) {
                const f = v.frame
                if (
                  ![v.answer, v.question, f.url, f.anchor, f.date].every((s) => typeof s === 'string') ||
                  !f.url.startsWith('?view=graph') ||
                  ![f.ids, f.edges, f.selection, ...v.commands.map((c) => c.ids)].every(
                    (a) => Array.isArray(a) && a.every((x) => typeof x === 'string'),
                  ) ||
                  !Array.isArray(v.sources) ||
                  !v.sources.every(
                    (s) =>
                      typeof s.name === 'string' &&
                      typeof s.id === 'string' &&
                      (!s.path || typeof s.path === 'string'),
                  )
                )
                  throw Error()
                if (v.draft) {
                  if (typeof v.draft.body !== 'string' || typeof v.draft.title !== 'string') throw Error()
                  v.answer += '\n\n' + v.draft.title + ' · 分享的草稿\n' + v.draft.body
                  delete v.draft
                }
              }
              t.id = 'thread:' + crypto.randomUUID()
              record([t, ...threads])
              choose(t.id)
              notify('已导入只读历史，可继续提问。')
            } catch {
              notify('调查文件格式无效或过大')
            }
          }}
        />
      </details>
    </div>
  )
}
