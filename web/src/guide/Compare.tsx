import { useEffect, useRef, useState } from 'react'
import Markdown from 'react-markdown'
import gfm from 'remark-gfm'
import type { GraphNode, HistoryView } from '../types/graph'
import { contentUrl } from '../lib/paths'
import { repo } from './data'

function Pane({
  id,
  docs,
  change,
  snapshot,
}: {
  id: string
  docs: GraphNode[]
  change: (id: string) => void
  snapshot?: HistoryView
}) {
  const [body, show] = useState('')
  const panel = useRef<HTMLElement>(null)
  useEffect(() => {
    const controller = new AbortController()
    panel.current?.scrollTo(0, 0)
    if (id && !snapshot)
      fetch(contentUrl(id), { signal: controller.signal })
        .then((r) => {
          if (!r.ok) throw Error()
          return r.text()
        })
        .then(show)
        .catch(() => {
          if (!controller.signal.aborted) show('读取失败，请重新选择文档。')
        })
    return () => controller.abort()
  }, [id, snapshot])
  return (
    <section>
      <select aria-label="选择对读文档" value={id} onChange={(e) => change(e.target.value)}>
        {docs.map((n) => (
          <option key={n.id} value={n.id}>
            {n.name} · {n.section || n.group}
          </option>
        ))}
      </select>
      <article key={id} ref={panel}>
        <Markdown
          remarkPlugins={[gfm]}
          components={{
            img: ({ alt }) => <small>〔插图 · {alt || '见原文'}〕</small>,
            a: ({ children }) => <span>{children}</span>,
          }}
        >
          {snapshot ? snapshot.bodies[id] || '未找到正文' : body || '加载正文…'}
        </Markdown>
        <a href={repo + '/blob/' + (snapshot?.sha || 'main') + '/' + id} target="_blank" rel="noreferrer">
          查看完整原文 ↗
        </a>
      </article>
    </section>
  )
}
export default function Compare({
  docs,
  chosen,
  snapshot,
}: {
  docs: GraphNode[]
  chosen: string[]
  snapshot?: HistoryView
}) {
  const modal = useRef<HTMLDialogElement>(null)
  const [ids, select] = useState<string[]>([])
  const [side, swap] = useState(0)
  return (
    <>
      <button
        disabled={docs.length < 2}
        onClick={() => {
          const first = chosen.filter((id) => docs.some((n) => n.id === id))
          const related = docs.find((n) => n.id === first[0])?.near?.map((s) => s.id) || []
          select([...new Set([...first, ...related, ...docs.map((n) => n.id)])].slice(0, 2))
          swap(0)
          modal.current?.showModal()
        }}
      >
        对读
      </button>
      <dialog ref={modal} className="atlas-dialog compare-box" onClose={() => select([])}>
        <header>
          <b>并排对读 · {snapshot?.date || '当前版本'}</b>
          <button className="swap-side" onClick={() => swap(1 - side)}>
            切换到{side ? '左' : '右'}篇
          </button>
          <button onClick={() => modal.current?.close()}>关闭</button>
        </header>
        <div className={'compare-panes side-' + side}>
          {ids.map((id, i) => (
            <Pane
              key={i + id}
              docs={docs}
              id={id}
              change={(next) => select(ids.map((x, j) => (j === i ? next : x)))}
              snapshot={snapshot}
            />
          ))}
        </div>
      </dialog>
    </>
  )
}
