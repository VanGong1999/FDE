import LocalModel from './LocalModel'
import { synthesize, type ModelSettings } from './local-model'
import { portable, decode, downloadJSON } from './vault'
import { pack, type Frozen } from './snapshot'
import { useEffect, useRef, useState } from 'react'
import { Link } from 'react-router-dom'
import type { GraphNode, GraphEdge } from '../types/graph'
import { investigate, type Artifact, type Thread, type Turn, type Frame } from './research'

import { Editor } from './Artifacts'
import { link, repo } from './data'
import { graphHref } from './graph-model'

export default function Investigation({
  model,
  configure,
  frozen,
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
  model: ModelSettings
  configure: (s: ModelSettings) => void
  frozen: Frozen
  frame: Frame
  nodes: GraphNode[]
  edges: GraphEdge[]
  threads: Thread[]
  save: (a: Artifact) => boolean
  record: (t: Thread) => Promise<void>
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
  const automaticKey = JSON.stringify([frame.url, frame.selection])
  const seen = useRef('')
  useEffect(() => {
    if (!model.auto || !model.pair || !frame.selection.length || seen.current === automaticKey || busy) return
    const timer = setTimeout(() => {
      seen.current = automaticKey
      void send('主题概览', true)
    }, 5000)
    return () => clearTimeout(timer)
  })
  async function send(text: string, automatic = false) {
    if (!text.trim() || pending.current || !nodes.length) return
    pending.current = true
    wait(true)
    notify('')
    if (!automatic) ask('')
    try {
      const turn = investigate(
        text,
        { ...frame, date: new Date().toISOString() },
        nodes,
        edges,
        threads,
        new URLSearchParams(frame.url).get('directed') === '1',
      )
      const history = current?.turns || []
      turn.frame.snapshot = await pack(frozen)
      const canGenerate =
        model.pair &&
        (turn.draft ||
          !/结晶|报告|博客|路径|矛盾|演化|桥接|会话|社群成员|来源证据|crystal|path|blog|report/i.test(text))

      for (const [i, c] of turn.commands.entries()) {
        if (!c.ids.length) continue
        if (latest.current.url === frame.url && latest.current.selection.join() === frame.selection.join())
          show(turn, i, false)
        await new Promise((r) => setTimeout(r, 180))
      }
      if (canGenerate) {
        try {
          await synthesize(model, turn, automatic)
        } catch (e) {
          notify('保留浏览器分析 · ' + (e instanceof TypeError ? '未连接本机服务' : (e as Error).message))
        }
      }
      const thread = {
        id: active || 'thread:' + crypto.randomUUID(),
        title: current?.title || text.slice(0, 48),
        turns: [...history, turn],
      }
      await record(thread)
      choose(thread.id)
    } catch {
      notify('调查未能保存，请检查浏览器的快照支持及可用空间。')
    } finally {
      wait(false)
      pending.current = false
    }
  }
  const anchor =
    frame.anchor ||
    frame.selection
      .slice(0, 3)
      .map((id) => nodes.find((n) => n.id === id)?.name)
      .join('、')
  async function share(t: Thread) {
    try {
      downloadJSON(await portable([t]), 'fde-investigation.json')
    } catch {
      notify('快照缺失，导出失败。')
    }
  }
  return (
    <div className="investigation">
      <div className="research-anchor">
        正在调查 · {anchor || '当前画布'}
        <br />
        {nodes.length} 个节点 · {edges.length} 条关系 · {model.pair ? '本机推理' : '离线分析'}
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
            <strong>
              {v.question} {v.model && <small> · {v.model}</small>}
            </strong>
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
            {v.previous?.map((t) => (
              <button
                key={t.id}
                disabled={busy || !threads.some((x) => x.id === t.id)}
                onClick={() => choose(t.id)}
              >
                恢复 · {t.title}
              </button>
            ))}
            {v.draft && !files.some((f) => f.id === v.draft?.id) ? (
              <Editor file={v.draft} save={save} />
            ) : (
              <>
                {v.draft && <Link to={graphHref(v.draft.id)}>已保存 · 查看成果</Link>}
                {v.sources.map((s, j) => (
                  <Link
                    key={s.id}
                    className="source-row"
                    to={
                      s.path
                        ? new URLSearchParams(v.frame.url).has('until') && s.history?.[0]?.sha
                          ? repo + '/blob/' + s.history[0].sha + '/' + s.path
                          : link(s.path)
                        : graphHref(s.id)
                    }
                  >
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
          '社群成员',
          '概念共现',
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
      <LocalModel settings={model} set={configure} />
      {status && <p role="status">{status}</p>}
      <small>会话导出包含当时画布上的文档摘录与个人关系，请核对后分享。</small>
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
              if (!file || file.size > 128 * 1024 * 1024) throw Error()
              const [t] = await decode(await file.text())
              if (typeof t.title !== 'string' || !Array.isArray(t.turns) || !t.turns.length) throw Error()
              for (const v of t.turns) {
                delete v.previous
                const f = v.frame
                if (
                  ![v.answer, v.question, f.url, f.anchor, f.date].every((s) => typeof s === 'string') ||
                  new URLSearchParams(f.url).get('view') !== 'graph' ||
                  (f.summary !== undefined && typeof f.summary !== 'string') ||
                  (f.summaryIds !== undefined &&
                    (!Array.isArray(f.summaryIds) || !f.summaryIds.every((id) => typeof id === 'string'))) ||
                  (f.snapshot !== undefined && typeof f.snapshot !== 'string') ||
                  (v.model !== undefined && typeof v.model !== 'string') ||
                  !Array.isArray(v.commands) ||
                  v.commands.some(
                    (c) =>
                      c.edges !== undefined &&
                      (!Array.isArray(c.edges) || !c.edges.every((e) => typeof e === 'string')),
                  ) ||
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
              await record(t)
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
