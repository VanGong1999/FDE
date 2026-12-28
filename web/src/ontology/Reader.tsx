import { Network } from 'lucide-react'
import { graphHref } from '../guide/graph-model'
import { useStudy } from '../guide/data'
import { Bookmark, Check, Sun, Moon } from 'lucide-react'
import { useEffect, useMemo, useRef, useState, type ReactNode } from 'react'
import {
  ArrowLeft,
  ArrowRight,
  ArrowUpRight,
  BookOpen,
  ChevronRight,
  Layers,
  Menu,
  Search,
  X,
} from 'lucide-react'
import ReactMarkdown from 'react-markdown'
import remarkGfm from 'remark-gfm'
import { contentUrl, resolveMarkdownAsset } from '../lib/paths'
import { extractToc } from '../lib/markdownToc'
import {
  byUrl,
  indexCollection,
  collection,
  glossary,
  groups,
  home,
  hrefFor,
  notes,
  pages,
  prepareText,
  root,
} from './catalog'
import { Blueprint, Figure, Model } from './Figures'
import { figureLocations } from './diagrams'
import './reader.css'

const shortcuts = [
  ['本体构建', 'ontology/overview'],
  ['核心概念', 'ontology/core-concepts'],
  ['对象与链接', 'object-link-types/link-types-overview'],
  ['操作类型', 'action-types/overview'],
  ['本体架构', 'object-backend/overview'],
  ['动态调度', 'dynamic-scheduling/scheduling-ontology-primitives'],
]
const anchors: Record<string, string> = {
  'object-type': '对象类型',
  property: '属性',
  'link-type': '链接类型',
  'action-type': '操作类型',
  'evolution-of-the-ontology-backend': '本体后端的演进',
  'object-data-funnel': '对象数据漏斗',
}

export function Document({ file, raw }: { file: string; raw: string }) {
  const markdown = useMemo(
    () =>
      prepareText(file === 'zh/object-link-types/conditional-formatting.md' ? '# 条件格式\n\n' + raw : raw),
    [raw, file],
  )
  const toc = useMemo(() => extractToc(markdown), [markdown])
  const figures = figureLocations(file, markdown)
  const headingIds = new Map(toc.map((item) => [item.line, item.id]))
  const lines = markdown.split('\n')
  function illustrated(line: number, content: ReactNode, listItem = false) {
    // Loose Markdown lists can give a paragraph and its parent item the same source line.
    if (!listItem && /^(?:\*|\d+\.) /.test(lines[line - 1])) return content
    const name = figures.get(line)
    return (
      <>
        {content}
        {name && <Figure name={name} />}
      </>
    )
  }
  return (
    <div className="reading">
      {toc.length > 0 && (
        <details className="page-index" open={typeof window !== 'undefined' && window.innerWidth > 1150}>
          <summary>本页目录</summary>
          {toc.map((t) => (
            <a key={t.id} href={'#' + t.id} className={'level' + t.level}>
              {t.text.replace(/[*`\\]/g, '')}
            </a>
          ))}
        </details>
      )}
      <div className="copy">
        <ReactMarkdown
          skipHtml
          remarkPlugins={[remarkGfm]}
          components={{
            blockquote: ({ node, children }) => (
              <blockquote
                data-theme={lines[(node?.position?.start.line ?? 1) - 1]?.match(/^\s*> <!--(\w+)-->/)?.[1]}
              >
                {children}
              </blockquote>
            ),
            h1: ({ node, children }) => illustrated(node?.position?.start.line ?? 0, <h1>{children}</h1>),
            h2: ({ node, children }) => (
              <h2 id={headingIds.get(node?.position?.start.line ?? 0)}>{children}</h2>
            ),
            h3: ({ node, children }) => (
              <h3 id={headingIds.get(node?.position?.start.line ?? 0)}>{children}</h3>
            ),
            p: ({ node, children }) => illustrated(node?.position?.start.line ?? 0, <p>{children}</p>),
            li: ({ node, children }) => (
              <li>{illustrated(node?.position?.start.line ?? 0, children, true)}</li>
            ),
            table: ({ children }) => (
              <div className="table-scroll">
                <table>{children}</table>
              </div>
            ),
            a: ({ href = '', children }) => {
              const url = href.startsWith('/docs/') ? 'https://www.palantir.com' + href : href
              const local = byUrl.get(url)
              if (local) return <a href={hrefFor(local)}>{children}</a>
              if (href.startsWith('#')) {
                const id = href.slice(1)
                const target = toc.find((t) => t.id === id || t.text === anchors[id])
                if (target) return <a href={'#' + target.id}>{children}</a>
                const source = pages.find((p) => p.file === file)
                if (source)
                  return (
                    <a href={source.url + href} target="_blank" rel="noreferrer">
                      {children}
                    </a>
                  )
              }
              return (
                <a href={url} target="_blank" rel="noreferrer">
                  {children}
                </a>
              )
            },
            img: ({ src = '', alt }) => (
              <img
                loading="lazy"
                src={
                  src.startsWith('/docs/resources/')
                    ? 'https://www.palantir.com' + src
                    : resolveMarkdownAsset(root + file, src)
                }
                alt={alt}
              />
            ),
          }}
        >
          {markdown}
        </ReactMarkdown>
      </div>
    </div>
  )
}

function Introduction({ full }: { full: boolean }) {
  return (
    <>
      <div className="intro">
        <div>
          <div className="eyebrow">
            PALANTIR FOUNDRY <span>/</span> ONTOLOGY
          </div>
          <h1>本体论文档{full && ' · 中文全集'}</h1>
          <p>从对象、属性和链接开始，了解如何将业务数据映射到现实实体，并通过操作改变它们的状态。</p>
          <a className="start" href={hrefFor('zh/ontology/core-concepts.md')}>
            阅读核心概念 <ArrowRight size={16} />
          </a>
        </div>
        <Blueprint />
      </div>
      <Model />
      <h2>阅读路径</h2>
      <div className="shortcuts">
        {shortcuts.map(([title, slug], i) => (
          <a key={slug} href={hrefFor('zh/' + slug + '.md')}>
            <span>0{i + 1}</span>
            {title}
            <ArrowUpRight size={16} />
          </a>
        ))}
      </div>
      <details className="about">
        <summary>目录结构与翻译说明</summary>
        <Document file={home} raw={notes} />
        <p>原文版权归 Palantir 所有，中文译文仅供学习与内部参考。示意图为本站补绘。</p>
        <a href={contentUrl(root + collection)} download>
          下载中文全集 Markdown
        </a>
      </details>
    </>
  )
}

export default function Reader({ docPath }: { docPath: string }) {
  const file = docPath.slice(root.length)
  const full = file === collection
  const landing = full || file === home
  const current = pages.findIndex((p) => p.file === file)
  const page = pages[current]
  const { saved, done, toggle, dark, change, size } = useStudy()
  const close = () => window.location.assign(import.meta.env.BASE_URL)
  const [drawer, setDrawer] = useState(false)
  const [query, setQuery] = useState('')
  const [raw, setRaw] = useState('')
  const [error, setError] = useState(false)
  useEffect(() => {
    const previous = document.title
    document.title =
      (page?.title || (full ? '中文全集' : file === glossary ? '术语对照' : '文档首页')) +
      ' · Palantir Foundry 本体论文档'
    return () => {
      document.title = previous
    }
  }, [file, page, full])
  const sidebar = useRef<HTMLElement>(null)
  const activeLink = useRef<HTMLAnchorElement>(null)
  useEffect(() => {
    if (file === home) return
    const controller = new AbortController()
    fetch(contentUrl(docPath), { signal: controller.signal })
      .then((res) => {
        if (!res.ok) throw Error()
        return res.text()
      })
      .then(setRaw)
      .catch(() => {
        if (!controller.signal.aborted) setError(true)
      })
    return () => controller.abort()
  }, [docPath, file])
  useEffect(() => {
    if (query && sidebar.current) sidebar.current.scrollTop = 0
    activeLink.current?.scrollIntoView({ block: 'nearest' })
  }, [drawer, query])
  const bodies = useMemo(() => indexCollection(full ? raw : ''), [raw, full])
  const term = query.trim().toLowerCase()
  const results = term
    ? pages.filter(
        (p) => (p.name + p.title + p.file).toLowerCase().includes(term) || bodies.get(p.file)?.includes(term),
      )
    : []
  const nav = [
    [home, '文档首页'],
    [collection, '中文全集'],
    [glossary, '术语对照'],
  ]
  return (
    <div
      className={'ontology' + (dark ? ' night' : '')}
      style={{ '--read-size': size + 'px' } as React.CSSProperties}
      onKeyDown={(e) => {
        if (e.key === 'Escape') setDrawer(false)
      }}
    >
      <header>
        <button className="mobile" aria-label="打开目录" onClick={() => setDrawer(true)}>
          <Menu size={20} />
        </button>
        <a className="brand" href={hrefFor(home)}>
          <Layers size={23} />
          Palantir Foundry <span>本体论文档</span>
        </a>
        <div className="onto-tools">
          <a className="onto-graph" href={graphHref(docPath)} title="在图谱中查看"><Network size={16}/><span>图谱</span></a>
          <button
            title={saved.includes(docPath) ? '取消收藏' : '收藏'}
            aria-pressed={saved.includes(docPath)}
            onClick={() => toggle('saved', docPath)}
          >
            <Bookmark size={16} />
          </button>
          <button
            title={done.includes(docPath) ? '标为未读' : '标为已读'}
            aria-pressed={done.includes(docPath)}
            onClick={() => toggle('done', docPath)}
          >
            <Check size={16} />
          </button>
          <button title={dark ? '切换浅色' : '切换深色'} onClick={() => change({ dark: !dark })}>
            {dark ? <Sun size={16} /> : <Moon size={16} />}
          </button>
        </div>
        <button className="return" onClick={close}>
          <ArrowLeft size={15} />
          返回知识库
        </button>
      </header>
      {drawer && <button className="shade" aria-label="收起目录" onClick={() => setDrawer(false)} />}
      <aside className={drawer ? 'opened' : ''}>
        <button className="mobile dismiss" onClick={() => setDrawer(false)} aria-label="关闭目录">
          <X size={18} />
        </button>
        <label className="lookup">
          <Search size={16} />
          <input
            type="search"
            aria-label="搜索文档"
            placeholder={full ? '搜索全文' : '搜索标题或栏目'}
            value={query}
            onChange={(e) => setQuery(e.target.value)}
          />
        </label>
        <nav ref={sidebar} aria-label="文档目录">
          {term ? (
            <>
              <div className="count">
                {results.length} 篇匹配{full && !raw && !error && ' · 正在载入全文'}
              </div>
              {results.map((p) => (
                <a href={hrefFor(p.file)} key={p.file}>
                  {p.title}
                  <small>{p.name}</small>
                </a>
              ))}
            </>
          ) : (
            <>
              {nav.map(([key, title]) => (
                <a href={hrefFor(key)} key={key} aria-current={file === key ? 'page' : undefined}>
                  {title}
                </a>
              ))}
              <div className="count">
                {groups.length} 个栏目 · {pages.length} 篇译文
              </div>
              {groups.map((group) => (
                <details key={group.name} open={page?.name === group.name}>
                  <summary>
                    <ChevronRight size={14} />
                    {group.name}
                    <small>{group.pages.length}</small>
                  </summary>
                  {group.pages.map((p) => (
                    <a
                      href={hrefFor(p.file)}
                      key={p.file}
                      ref={p.file === file ? activeLink : undefined}
                      aria-current={p.file === file ? 'page' : undefined}
                    >
                      {p.title}
                    </a>
                  ))}
                </details>
              ))}
            </>
          )}
        </nav>
      </aside>
      <main>
        <article className={landing ? 'landing' : ''}>
          <div className="crumb">
            <BookOpen size={15} />
            <a href={hrefFor(home)}>中文文档</a>
            <ChevronRight size={13} />
            {page?.name || nav.find(([key]) => key === file)?.[1]}
            {page && (
              <a className="source" href={page.url} target="_blank" rel="noreferrer">
                英文原文 <ArrowUpRight size={14} />
              </a>
            )}
          </div>
          {error && <p role="alert">文档加载失败，请刷新重试。</p>}
          {full && (
            <label className="lookup">
              <Search size={17} />
              <input
                type="search"
                aria-label="全文搜索"
                placeholder="搜索全部译文的标题与正文"
                value={query}
                onChange={(e) => setQuery(e.target.value)}
              />
            </label>
          )}
          {full && term ? (
            <div className="hits">
              <p>{raw ? results.length + ' 篇匹配' : '正在加载全文…'}</p>
              {results.map((p) => (
                <a key={p.file} href={hrefFor(p.file)}>
                  {p.title}
                  <small>{p.name}</small>
                </a>
              ))}
            </div>
          ) : landing ? (
            <Introduction full={full} />
          ) : raw ? (
            <Document file={file} raw={raw} />
          ) : (
            !error && '加载中…'
          )}
          {page && (
            <footer>
              {[pages[current - 1], pages[current + 1]].map((p, i) =>
                p ? (
                  <a key={p.file} href={hrefFor(p.file)}>
                    <small>{i ? '下一篇 →' : '← 上一篇'}</small>
                    {p.title}
                  </a>
                ) : (
                  <span key={i} />
                ),
              )}
            </footer>
          )}
        </article>
      </main>
    </div>
  )
}
