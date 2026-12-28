import { similarFiles } from './quality'
import { key, libraryFiles } from './archive'
import { useState } from 'react'
import { Link } from 'react-router-dom'
import type { Artifact } from './research'
import { graphHref } from './graph-model'
import { link } from './data'
import './research.css'

export function Editor({
  file,
  save,
  existing = false,
}: {
  file: Artifact
  save: (a: Artifact) => boolean
  existing?: boolean
}) {
  const [title, rename] = useState(file.title)
  const [body, write] = useState(file.body)
  const [editing, edit] = useState(!existing)
  const duplicates = editing ? similarFiles(libraryFiles(), file.id, title, body) : []
  return (
    <section className="investigation">
      <small>
        {file.kind} {file.anchor && ' · ' + file.anchor} · {file.date.slice(0, 10)}
      </small>
      {editing ? (
        <>
          <input aria-label="成果标题" value={title} onChange={(e) => rename(e.target.value)} />
          <textarea aria-label="成果正文" rows={10} value={body} onChange={(e) => write(e.target.value)} />
          {duplicates.length > 0 && (
            <div role="status" className="review-source">
              {duplicates.map(({ file: other, reason }) => (
                <Link key={other.id} className="source-row" to={graphHref(other.id)}>
                  {reason} · 查看已保存的「{other.title}」
                </Link>
              ))}
              仍可保留单独版本。
            </div>
          )}
          <button
            className="primary"
            disabled={!title.trim() || body.trim().length < (file.kind === '结晶' ? 30 : 1)}
            onClick={() => {
              const saved = save({
                ...file,
                review: undefined,
                title,
                body,
                versions: existing
                  ? [{ body: file.body, date: new Date().toISOString() }, ...(file.versions || [])]
                  : file.versions,
              })
              if (existing && saved) edit(false)
            }}
          >
            {duplicates.length ? '仍然保存' : existing ? '保存修改' : '确认保存到资料库'}
          </button>
        </>
      ) : (
        <>
          <h3>{file.title}</h3>
          {file.community && (
            <Link
              className="source-row"
              to={'?view=graph&chat=1&community=' + encodeURIComponent(file.community)}
            >
              调查原主题 · {file.anchor}
            </Link>
          )}
          <div className="research-text">
            {file.body.split(/(\[\[.*?\]\])/).map((part, i) => {
              const ref = file.sources.find((s) => '[[' + s.name + ']]' === part)
              return ref ? (
                <Link key={i} to={graphHref(ref.id)}>
                  {part}
                </Link>
              ) : (
                part
              )
            })}
          </div>
          <button onClick={() => edit(true)}>编辑</button>{' '}
          <Link to={graphHref(file.id) + '&chat=1'}>调查关联</Link>
          {file.versions?.map((v, i) => (
            <details key={i}>
              <summary>{v.date.slice(0, 16)} 修改前</summary>
              <div className="research-text">{v.body}</div>
            </details>
          ))}
        </>
      )}
      {file.sources.map((s, i) => (
        <Link className="source-row" key={s.id} to={s.path ? link(s.path) : graphHref(s.id)}>
          [{i + 1}] {s.name}
        </Link>
      ))}
    </section>
  )
}

export function Archive() {
  const [files, set] = useState(libraryFiles)
  const [error, warn] = useState(false)
  if (!files.length) return null
  return (
    <div className="investigation">
      <h3>我的图谱成果 · {files.length}</h3>
      {error && <p role="alert">存储空间不足，修改未保存。</p>}
      {files.map((a) => (
        <details key={a.id}>
          <summary>
            {a.kind} · {a.title}
          </summary>
          <Editor
            existing
            file={a}
            save={(updated) => {
              const next = files.map((x) => (x.id === updated.id ? updated : x))
              try {
                localStorage.setItem(key, JSON.stringify(next))
                set(next)
                warn(false)
                return true
              } catch {
                warn(true)
                return false
              }
            }}
          />
        </details>
      ))}
    </div>
  )
}
