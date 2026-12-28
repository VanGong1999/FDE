import { useRef, useState, useEffect } from 'react'
import { Download, X } from 'lucide-react'
import type { Artifact } from './research'
import type { GraphNode, GraphEdge } from '../types/graph'
import type { BundleRequest } from './okf'

export default function GraphExport({
  catalog,
  nodes,
  edges,
  selected,
  files,
  json,
  replay,
}: {
  catalog: GraphNode[]
  nodes: GraphNode[]
  edges: GraphEdge[]
  selected: string[]
  files: Artifact[]
  json: () => void
  replay: boolean
}) {
  const modal = useRef<HTMLDialogElement>(null)
  const worker = useRef<Worker | null>(null)
  const [privateData, include] = useState(false),
    [only, restrict] = useState(false),
    [busy, wait] = useState(false),
    [error, warn] = useState('')
  useEffect(() => () => worker.current?.terminate(), [])
  function cancel() {
    worker.current?.terminate()
    wait(false)
    modal.current?.close()
  }
  function download() {
    wait(true)
    warn('')
    try {
      const w = new Worker(new URL('./okf.worker.ts', import.meta.url), { type: 'module' })
      worker.current = w
      w.onerror = () => {
        warn('导出失败，请缩小范围或重试。')
        wait(false)
        w.terminate()
      }
      w.onmessage = ({ data }) => {
        w.terminate()
        wait(false)
        if (data.error) {
          warn(data.error)
          return
        }
        const href = URL.createObjectURL(new Blob([data.bytes], { type: 'application/zip' }))
        const a = document.createElement('a')
        a.href = href
        a.download = 'fde-okf.zip'
        a.click()
        setTimeout(() => URL.revokeObjectURL(href), 1500)
        cancel()
      }
      const scope = only ? nodes.filter((n) => selected.includes(n.id)) : nodes
      w.postMessage({
        nodes: scope,
        catalog: privateData && !replay ? catalog : undefined,
        edges,
        files: !privateData || replay ? [] : files.filter((f) => scope.some((n) => n.id === f.id)),
        privateData,
        at: new Date().toISOString(),
      } satisfies BundleRequest)
    } catch {
      warn('当前浏览器无法启动导出任务。')
      wait(false)
    }
  }
  return (
    <>
      <button
        className="graph-button"
        onClick={() => {
          include(false)
          restrict(false)
          warn('')
          modal.current?.showModal()
        }}
      >
        <Download size={15} />
        导出视图
      </button>
      <dialog ref={modal} className="graph-export investigation" onCancel={cancel}>
        <div className="research-row">
          <h3>导出知识图谱</h3>
          <button aria-label="关闭导出" onClick={cancel}>
            <X size={15} />
          </button>
        </div>
        <p>
          当前画布 · {nodes.length} 个节点 · {edges.length} 条关系
        </p>
        <h4>开放知识包 · OKF 0.2</h4>
        <p>
          下载可离线浏览的 Markdown 压缩包，含目录、关系、来源与复核状态。从 index.md
          开始阅读。文档保留摘录和原文入口。{replay ? '回放仅导出快照内容。' : ''}
        </p>
        <label>
          <input
            type="checkbox"
            disabled={busy || !selected.length}
            checked={only}
            onChange={(e) => restrict(e.target.checked)}
          />{' '}
          仅导出已选节点 · {selected.length}
        </label>
        <label>
          <input
            type="checkbox"
            disabled={busy}
            checked={privateData}
            onChange={(e) => include(e.target.checked)}
          />{' '}
          包含个人笔记、成果、会话及个人连线
        </label>
        <button className="primary" disabled={busy} onClick={download}>
          {busy ? '正在打包…' : '下载 Markdown 知识包'}
        </button>
        {error && <p role="alert">{error}</p>}
        <h4>原始视图 · JSON</h4>
        <p>保留完整画布、筛选与选区，包含可见的个人内容。</p>
        <button
          disabled={busy}
          onClick={() => {
            json()
            cancel()
          }}
        >
          下载完整 JSON
        </button>
      </dialog>
    </>
  )
}
