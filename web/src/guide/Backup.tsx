import { useRef, useState } from 'react'
import { decode, downloadJSON, persist, portable } from './vault'
import { filesKey, read, type Thread, type Artifact } from './research'
import type { GraphEdge } from '../types/graph'

const linksKey = 'fde-graph-links-v1',
  viewsKey = 'fde-graph-sessions-v1'
type View = { name: string; url: string; at: string }
function merge<T>(current: T[], incoming: T[], key: (item: T) => string) {
  const ids = new Set(current.map(key))
  return [
    ...current,
    ...incoming.filter((item) => {
      const k = key(item)
      if (ids.has(k)) return false
      ids.add(k)
      return true
    }),
  ]
}
export default function Backup({ threads }: { threads: Thread[] }) {
  const dialog = useRef<HTMLDialogElement>(null)
  const [msg, say] = useState('')
  const [busy, wait] = useState(false)
  async function backup() {
    wait(true)
    try {
      downloadJSON(
        {
          ...(await portable(threads)),
          workspace: 1,
          files: read(filesKey),
          links: read(linksKey),
          views: read(viewsKey),
        },
        'fde-workspace-' + new Date().toISOString().slice(0, 10) + '.json',
      )
      say('备份已生成，请确认文件已下载并妥善保管。')
    } catch {
      say('无法生成完整备份，请检查调查快照是否可用。')
    } finally {
      wait(false)
    }
  }
  async function recover(file: File) {
    wait(true)
    try {
      if (file.size > 128 * 1024 * 1024) throw Error()
      const text = await file.text(),
        data = JSON.parse(text)
      if (
        data.workspace !== 1 ||
        data.format !== 'fde-v2' ||
        ![data.files, data.links, data.views, data.threads].every(Array.isArray)
      )
        throw Error()
      const list = await decode(text)
      const strings = (...args: unknown[]) => args.every((x) => typeof x === 'string')
      for (const a of data.files as Artifact[]) {
        if (
          !a.id.startsWith('local:') ||
          !strings(a.title, a.body, a.date, a.anchor) ||
          !['笔记', '博客', '报告', '结晶'].includes(a.kind) ||
          !a.sources.every((s) => strings(s.id, s.name)) ||
          (a.versions && !a.versions.every((v) => strings(v.body, v.date))) ||
          (a.review && (!a.review.versions || !strings(a.review.at)))
        )
          throw Error()
      }
      for (const e of data.links as GraphEdge[])
        if (e.kind !== 'personal' || !strings(e.id, e.source, e.target, e.evidence, e.label)) throw Error()
      for (const v of data.views as View[])
        if (
          !strings(v.name, v.at) ||
          !v.url.startsWith('?') ||
          new URLSearchParams(v.url).get('view') !== 'graph'
        )
          throw Error()
      const pending = merge(threads, list, (t) => t.id).slice(threads.length)
      const values: [string, unknown][] = [
        [filesKey, merge(read<Artifact>(filesKey), data.files, (x) => x.id)],
        [linksKey, merge(read<GraphEdge>(linksKey), data.links, (x) => x.id)],
        [viewsKey, merge(read<View>(viewsKey), data.views, (x) => x.url)],
      ]
      const previous = values.map(([key]) => [key, localStorage.getItem(key)] as const)
      try {
        for (const [key, value] of values) localStorage.setItem(key, JSON.stringify(value))
        await persist(pending)
      } catch (err) {
        for (const [key, value] of previous)
          if (value === null) localStorage.removeItem(key)
          else localStorage.setItem(key, value)
        throw err
      }
      location.reload()
    } catch {
      say('恢复失败。请检查文件格式、128 MB 大小限制和可用存储空间。')
    } finally {
      wait(false)
    }
  }
  return (
    <>
      <button onClick={() => dialog.current?.showModal()}>备份</button>
      <dialog ref={dialog} className="atlas-dialog backup-box">
        <header>
          <b>本地工作区</b>
          <button onClick={() => dialog.current?.close()}>关闭</button>
        </header>
        <p>
          清除站点数据会删除个人成果、调查、连线与视图。请定期下载备份，文件包含私人正文与调查快照，请勿公开。
        </p>
        <button className="graph-button" disabled={busy} onClick={backup}>
          下载工作区备份
        </button>
        <p>仅从可信备份恢复。合并后自动刷新，重复 ID 保留本机版本。</p>
        <input
          type="file"
          disabled={busy}
          accept=".json"
          aria-label="恢复工作区"
          onChange={(e) => {
            const file = e.target.files?.[0]
            if (file) void recover(file)
            e.target.value = ''
          }}
        />
        <p role="status">{msg}</p>
      </dialog>
    </>
  )
}
