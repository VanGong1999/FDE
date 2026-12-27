import { useState } from 'react'
import { Link, useSearchParams } from 'react-router-dom'
import { ArrowUpRight, Bookmark, ChevronRight, Flame, Globe, Play, Search } from 'lucide-react'
import { resources, formats, useStudy, type Resource } from './data'
export function Save({ path }: { path: string }) {
  const { saved, toggle } = useStudy()
  const active = saved.includes(path)
  return (
    <button
      type="button"
      className={'icon-btn save' + (active ? ' on' : '')}
      title={active ? '取消收藏' : '收藏'}
      aria-pressed={active}
      onClick={() => toggle('saved', path)}
    >
      <Bookmark size={15} fill={active ? 'currentColor' : 'none'} />
    </button>
  )
}
function Stamp({ item }: { item: Resource }) {
  if (item.format === 'YouTube')
    return (
      <span className="stamp tube">
        <Play size={15} fill="currentColor" />
      </span>
    )
  const source = item.source
  const label =
    source === 'The Pragmatic Engineer'
      ? 'P'
      : source === 'Anthropic'
        ? '✳'
        : source === 'Simon Willison'
          ? 'S'
          : source === 'Palantir'
            ? '◉'
            : '◎'
  return <span className={'stamp stamp-' + source.split(' ')[0]}>{label}</span>
}
export function ResourceRow({ item, small = false }: { item: Resource; small?: boolean }) {
  return (
    <div className="res-row">
      <Stamp item={item} />
      <div className="res-body">
        <a className="res-title" href={item.url} target="_blank" rel="noreferrer">
          {item.title}
          <ArrowUpRight size={13} />
        </a>
        {!small && <p>{item.task}</p>}
        <div className="meta">
          {item.source}
          {item.points ? (
            <a target="_blank" rel="noreferrer" href={item.thread} title="在 Hacker News 上查看讨论">
              <Flame size={12} /> {item.points} 分 · HN
            </a>
          ) : (
            <span>{item.topic}</span>
          )}
        </div>
      </div>
      <Save path={item.url} />
    </div>
  )
}

export function Resources({ small = false }: { small?: boolean }) {
  const [params, setParams] = useSearchParams()
  const [previewFormat, setFormat] = useState(formats[0])
  const format = small ? previewFormat : formats[Number(params.get('tab'))] || formats[0]
  const [query, setQuery] = useState('')
  const items = resources.filter(
    (r) =>
      r.format === format &&
      (r.title + r.topic + r.source + r.task).toLowerCase().includes(query.trim().toLowerCase()),
  )
  return (
    <section className={'box resources ' + (small ? 'preview' : '')}>
      <div className="box-head">
        <h2>
          <Globe />
          精选资源
        </h2>
        {small ? (
          <Link to={'?view=resources&tab=' + formats.indexOf(format)}>
            查看全部
            <ChevronRight />
          </Link>
        ) : (
          <span>{resources.length} 个英文资源</span>
        )}
      </div>
      <div className="row-tabs">
        {formats.map((t) => (
          <button
            key={t}
            aria-pressed={format === t}
            onClick={() => {
              if (small) setFormat(t)
              else setParams({ view: 'resources', tab: String(formats.indexOf(t)) })
              setQuery('')
            }}
          >
            {t === 'YouTube' && <Play size={12} fill="currentColor" />}
            {t}
          </button>
        ))}
      </div>
      {!small && (
        <>
          <label className="filter">
            <Search size={16} />
            <input
              placeholder="按来源、主题或标题筛选"
              type="search"
              value={query}
              onChange={(e) => setQuery(e.target.value)}
            />
          </label>
          <p className="caption">
            {format === formats[0]
              ? 'HN 积分为 Hacker News 历史讨论热度，点击分数查看讨论。'
              : '标题为中文导读，点击在新窗口打开原始内容。'}{' '}
            核对于 2026-12-27
          </p>
        </>
      )}
      {(small ? items.slice(0, 4) : items).map((item) => (
        <ResourceRow key={item.url} item={item} small={small} />
      ))}
      {!items.length && <p className="empty">没有匹配的资源，请尝试其他关键词。</p>}
    </section>
  )
}
