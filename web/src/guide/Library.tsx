import { libraryFiles } from './archive'
import { Archive } from './Artifacts'
import { graphHref } from './graph-model'
import { useEffect, useState, useRef } from 'react'
import { Link } from 'react-router-dom'
import {
  BookOpen,
  Bookmark,
  CheckCircle2,
  ChevronRight,
  Clock3,
  FileText,
  History,
  Search,
  X,
} from 'lucide-react'
import { contentUrl } from '../lib/paths'
import { resources, link, shelf, useStudy, type Page, type Group } from './data'
import { ResourceRow, Save } from './Resources'
export function Row({ page, excerpt }: { page: Page; excerpt?: string }) {
  const done = useStudy((s) => s.done.includes(page.path))
  return (
    <div className="doc-row">
      {done ? <CheckCircle2 size={16} className="on" /> : <FileText size={15} />}
      <Link to={link(page.path)}>
        <strong>{page.title}</strong>
        {excerpt && <p>{excerpt}</p>}
        <small>
          {page.path.split('/')[1].replace(/^\d+-/, '').replace('templates', '交付模板')}
          {page.section && ' / ' + page.section}
        </small>
      </Link>
      <span>{page.path.includes('中文全集') ? '全集' : page.minutes + ' 分钟'}</span>
      <Save path={page.path} />
    </div>
  )
}

export function Library({ groups, group }: { groups: Group[]; group: string }) {
  const [query, setQuery] = useState('')
  const [section, setSection] = useState(new URLSearchParams(location.search).get('section') || '')
  const [topics, setTopics] = useState<{
    topics: { id: string; name: string; summary?: string; count: number }[]
    entities: { name: string; id: string }[]
  }>()
  useEffect(() => {
    fetch(contentUrl('topics.json'))
      .then((r) => r.json())
      .then(setTopics)
      .catch(() => {})
  }, [])
  const current = groups.find((g) => g.key === group)
  const pages =
    current?.items.filter(
      (p) =>
        (!section || p.section === section) &&
        (p.title + p.path).toLowerCase().includes(query.trim().toLowerCase()),
    ) || []
  const sections = [...new Set(current?.items.map((p) => p.section).filter(Boolean))]
  return (
    <div className={'library ' + (current ? 'two-col' : '')}>
      <section className="box">
        <div className="box-head">
          <h2>
            <BookOpen />
            知识目录
          </h2>
          <span>{groups.length} 个分区</span>
        </div>
        <Archive />
        <Link className="source-row" style={{ paddingInline: 14 }} to="?view=graph&review=1">
          知识体检 · 核对来源与重复内容 ↗
        </Link>
        {topics && (
          <div className="investigation">
            <details>
              <summary>调查主题 · {topics.topics.length} 个引用社群</summary>
              {topics.topics.map((c) => (
                <div key={c.id}>
                  <Link to={'?view=graph&chat=1&community=' + encodeURIComponent(c.id)}>
                    {c.name} · {c.count} 篇 ↗
                  </Link>
                  <p>{c.summary}</p>
                </div>
              ))}
            </details>
            <details>
              <summary>调查概念 · {topics.entities.length} 个实体</summary>
              <div className="research-row">
                {topics.entities.map((n) => (
                  <Link key={n.id} to={graphHref(n.id) + '&chat=1'}>
                    {n.name} ↗
                  </Link>
                ))}
              </div>
            </details>
          </div>
        )}
        <div className="directory">
          {groups.map((g) => (
            <Link key={g.key} to={shelf(g.key)} aria-current={group === g.key ? 'page' : undefined}>
              <em>{g.key === 'templates' ? 'T' : g.key}</em>
              <strong>{g.name}</strong>
              <small>{g.items.length}</small>
              <ChevronRight size={14} />
            </Link>
          ))}
        </div>
      </section>
      {current && (
        <section className="box">
          <div className="box-head">
            <h2>{current.name}</h2>
            <Link to={graphHref('group:' + current.key) + '&chat=1'}>调查分区 ↗</Link>
            <span>{pages.length} 篇</span>
          </div>
          <div className="filter-group">
            <label className="filter">
              <Search size={15} />
              <input
                type="search"
                value={query}
                onChange={(e) => setQuery(e.target.value)}
                placeholder="筛选标题或路径"
              />
            </label>
            {!!sections.length && (
              <select value={section} onChange={(e) => setSection(e.target.value)} aria-label="细分主题">
                <option value="">全部主题</option>
                {sections.map((s) => (
                  <option key={s}>{s}</option>
                ))}
              </select>
            )}
          </div>
          {pages.map((p) => (
            <Row page={p} key={p.path} />
          ))}
          {!pages.length && <p className="empty">没有匹配的文章，请更换关键词或主题。</p>}
        </section>
      )}
    </div>
  )
}

export function Personal({ pages, view }: { pages: Page[]; view: string }) {
  const { saved, done, recent, change } = useStudy()
  const history = view === 'recent'
  const ids = history ? recent : view === 'done' ? done : saved
  const items = ids.map((path) => pages.find((p) => p.path === path)).filter((p): p is Page => !!p)
  const external = resources.filter((r) => ids.includes(r.url))
  return (
    <section className="box">
      <div className="box-head">
        <h2>
          {history ? <History /> : view === 'done' ? <CheckCircle2 /> : <Bookmark />}
          {history ? '阅读记录' : view === 'done' ? '已读文档' : '我的收藏'}
        </h2>
        {history && recent.length > 0 && (
          <button
            onClick={() => {
              if (confirm('清空此浏览器中的阅读记录？')) change({ recent: [] })
            }}
          >
            清空记录
          </button>
        )}
      </div>
      <p className="caption">仅保存在当前浏览器。{history ? '最多保留最近打开的 60 篇文档。' : ''}</p>
      {items.map((p) => (
        <Row page={p} key={p.path} />
      ))}
      {external.map((r) => (
        <ResourceRow key={r.url} item={r} />
      ))}
      {!items.length && !external.length && (
        <p className="empty">
          这里还没有内容。<Link to="?view=library">浏览知识目录 →</Link>
        </p>
      )}
    </section>
  )
}

let cache: Promise<Record<string, string>> | undefined
function getBodies() {
  return (cache ??= fetch(contentUrl('search.json'))
    .then((r) => {
      if (!r.ok) throw Error()
      return r.json()
    })
    .catch((e) => {
      cache = undefined
      throw e
    }))
}
export function SearchPanel({ pages, close }: { pages: Page[]; close: () => void }) {
  const modal = useRef<HTMLDialogElement>(null)
  const [query, setQuery] = useState('')
  const [full, setFull] = useState(false)
  const [bodies, setBodies] = useState<Record<string, string>>()
  const [failed, setFailed] = useState(false)
  const [limit, setLimit] = useState(25)
  useEffect(() => {
    const el = modal.current!
    el.showModal()
    return () => el.close()
  }, [])
  useEffect(() => {
    if (full) getBodies().then(setBodies, () => setFailed(true))
  }, [full])
  const term = query.trim().toLowerCase()
  const saved = libraryFiles().filter((a) => term && (a.title + a.body).toLowerCase().includes(term))
  const matched = pages.filter((p) => (p.title + ' ' + p.path).toLowerCase().includes(term))
  const more =
    term && full && bodies ? pages.filter((p) => bodies[p.path]?.includes(term) && !matched.includes(p)) : []
  const docs = [...matched, ...more]
  const links = resources.filter(
    (r) => term && (r.title + r.topic + r.source + r.format).toLowerCase().includes(term),
  )
  return (
    <dialog
      ref={modal}
      className="finder"
      aria-label="全站搜索"
      onCancel={close}
      onClick={(e) => {
        if (e.target === modal.current) close()
      }}
    >
      <div
        onClick={(e) => {
          if ((e.target as Element).closest('a')) close()
        }}
      >
        <label className="search-top">
          <Search size={18} />
          <input
            autoFocus
            aria-label="搜索关键词"
            type="search"
            value={query}
            placeholder="搜索文档、面试题、视频…"
            onChange={(e) => {
              setQuery(e.target.value)
              setLimit(25)
            }}
            onKeyDown={(e) => {
              if (e.key === 'Enter' && !e.nativeEvent.isComposing && term)
                modal.current?.querySelector<HTMLAnchorElement>('.doc-row a,.res-title')?.click()
            }}
          />
          <button className="icon-btn" aria-label="关闭搜索" onClick={close}>
            <X size={16} />
          </button>
        </label>
        <div className="options">
          <label>
            <input
              type="checkbox"
              checked={full}
              onChange={(e) => {
                setFailed(false)
                setFull(e.target.checked)
              }}
            />{' '}
            搜索正文
          </label>
          {full && !bodies
            ? failed
              ? '正文索引加载失败，仍可搜索标题'
              : '正在加载全文索引…'
            : term
              ? saved.length + ' 个成果 · ' + docs.length + ' 篇文档 · ' + links.length + ' 个资源'
              : '输入标题或选择关键词'}
        </div>
        <div className="matches">
          {!term ? (
            <div className="terms">
              {['什么是 FDE', 'RAG', '面试', 'Agent', '评测', '客户', 'Ontology', 'SQL', 'YouTube'].map(
                (s) => (
                  <button key={s} onClick={() => setQuery(s)}>
                    {s}
                  </button>
                ),
              )}
            </div>
          ) : (
            <>
              {saved.map((a) => (
                <div className="doc-row" key={a.id}>
                  <FileText size={15} />
                  <Link to={graphHref(a.id)}>
                    <strong>{a.title}</strong>
                    <small>{a.kind} · 我的图谱成果</small>
                  </Link>
                </div>
              ))}
              {docs.slice(0, limit).map((p) => {
                const text = full ? bodies?.[p.path] : undefined
                const pos = text?.indexOf(term) ?? -1
                return (
                  <Row
                    key={p.path}
                    page={p}
                    excerpt={pos < 0 ? undefined : text?.slice(Math.max(0, pos - 26), pos + 54)}
                  />
                )
              })}
              {links.map((item) => (
                <ResourceRow item={item} key={item.url} small />
              ))}
              {limit < docs.length && (
                <button className="more" onClick={() => setLimit(limit + 50)}>
                  显示更多结果
                </button>
              )}
              {!saved.length && !docs.length && !links.length && (
                <div className="empty">
                  <Clock3 size={18} />
                  没找到匹配内容，尝试更短的关键词{full ? '' : '或开启正文搜索'}。
                </div>
              )}
            </>
          )}
        </div>
      </div>
    </dialog>
  )
}
