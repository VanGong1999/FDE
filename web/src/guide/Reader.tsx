import { Network } from 'lucide-react'
import { graphHref } from './graph-model'
import { useEffect, useRef, useState, useMemo, isValidElement, type ReactNode } from 'react'
import { Link, useLocation } from 'react-router-dom'
import ReactMarkdown from 'react-markdown'
import remarkGfm from 'remark-gfm'
import {
  ArrowLeft,
  ArrowRight,
  Check,
  ChevronLeft,
  ChevronRight,
  Copy,
  ExternalLink,
  Maximize2,
  Minus,
  Plus,
  X,
} from 'lucide-react'
import { prepareText } from '../ontology/catalog'
import { contentUrl, resolveMarkdownAsset } from '../lib/paths'
import { resolveDocLink } from '../lib/docPath'
import { extractToc } from '../lib/markdownToc'
import { useStudy, repo, link, studyPlan, shelf, type Page, type Group } from './data'
import { Save } from './Resources'
import './reading.css'

let ready: Promise<typeof import('mermaid').default> | undefined
function Diagram({ source }: { source: string }) {
  const [svg, setSvg] = useState('')
  const [failed, setFailed] = useState(false)
  const [zoom, setZoom] = useState(1)
  const dialog = useRef<HTMLDialogElement>(null)
  useEffect(() => {
    let active = true
    ready ??= import('mermaid').then(({ default: mermaid }) => {
      mermaid.initialize({
        startOnLoad: false,
        securityLevel: 'strict',
        suppressErrorRendering: true,
        flowchart: { htmlLabels: false },
        theme: 'base',
        themeVariables: {
          fontFamily: 'system-ui,sans-serif',
          fontSize: '14px',
          primaryColor: '#f1f6fc',
          primaryBorderColor: '#6586a8',
          primaryTextColor: '#20354c',
          lineColor: '#7188a1',
          secondaryColor: '#fbf0df',
          tertiaryColor: '#eff7f5',
        },
      })
      return mermaid
    })
    ready
      .then(async (m) => {
        if (!active) return
        const { svg } = await m.render('chart' + crypto.randomUUID().replaceAll('-', ''), source)
        if (active) setSvg(svg)
      })
      .catch(() => {
        if (active) setFailed(true)
      })
    return () => {
      active = false
    }
  }, [source])
  if (failed)
    return (
      <details>
        <summary>图表加载失败，查看原始定义</summary>
        <pre>{source}</pre>
      </details>
    )
  return (
    <figure className="diagram">
      {svg ? (
        <>
          <button
            aria-label="放大图表"
            onClick={() => {
              setZoom(1)
              dialog.current?.showModal()
            }}
          >
            <Maximize2 size={15} />
          </button>
          <div dangerouslySetInnerHTML={{ __html: svg }} />
          <dialog ref={dialog} aria-label="图表预览">
            <div className="zoom-tools">
              <button title="缩小" disabled={zoom <= 1} onClick={() => setZoom(zoom - 0.5)}>
                <Minus size={16} />
              </button>
              {zoom * 100}%
              <button title="放大" disabled={zoom >= 4} onClick={() => setZoom(zoom + 0.5)}>
                <Plus size={16} />
              </button>
              <button title="关闭图表" onClick={() => dialog.current?.close()}>
                <X size={18} />
              </button>
            </div>
            <div className="zoom-scroll">
              <div
                style={{ width: zoom * 100 + '%', height: zoom * 100 + '%' }}
                dangerouslySetInnerHTML={{ __html: svg.replaceAll(/chart[a-f0-9]{32}/g, '$&zoom') }}
              />
            </div>
          </dialog>
        </>
      ) : (
        '正在绘制图表…'
      )}
    </figure>
  )
}
function CopyButton({ text }: { text: string }) {
  const [label, setLabel] = useState('复制')
  return (
    <button
      title={label}
      className="copy-btn"
      onClick={async () => {
        try {
          await navigator.clipboard.writeText(text)
          setLabel('已复制')
        } catch {
          setLabel('请手动复制')
        }
        setTimeout(() => setLabel('复制'), 1800)
      }}
    >
      <Copy size={13} />
      {label}
    </button>
  )
}
function Code({ children }: { children?: ReactNode }) {
  if (!isValidElement<{ className?: string; children: string }>(children)) return <pre>{children}</pre>
  const text = String(children.props.children)
  if (children.props.className === 'language-mermaid') return <Diagram source={text} />
  return (
    <div className="code-sample">
      <CopyButton text={text} />
      <pre>{children}</pre>
    </div>
  )
}
export function Content({ raw, page, pages }: { raw: string; page: Page; pages: Page[] }) {
  const markdown = prepareText(raw)
  const toc = extractToc(markdown)
  const ids = new Map(toc.map((t) => [t.line, t.id]))
  const { hash } = useLocation()
  useEffect(() => {
    if (!hash) return
    try {
      document.getElementById(decodeURIComponent(hash.slice(1)))?.scrollIntoView()
    } catch {
      /* Ignore malformed external fragments. */
    }
  }, [hash])
  return (
    <div className="read-grid">
      <article className="prose">
        {!/^#\s/m.test(markdown) && <h1>{page.title}</h1>}
        <ReactMarkdown
          skipHtml
          remarkPlugins={[remarkGfm]}
          components={{
            pre: Code,
            h2: ({ children, node }) => <h2 id={ids.get(node?.position?.start.line ?? 0)}>{children}</h2>,
            h3: ({ children, node }) => <h3 id={ids.get(node?.position?.start.line ?? 0)}>{children}</h3>,
            table: ({ children }) => (
              <div className="wide">
                <table>{children}</table>
              </div>
            ),
            img: ({ src, alt }) => (
              <img src={resolveMarkdownAsset(page.path, src || '')} alt={alt} loading="lazy" />
            ),
            a: ({ href = '', children }) => {
              if (href.startsWith('#')) return <a href={href}>{children}</a>
              if (/^(https?:|mailto:)/i.test(href))
                return (
                  <a target="_blank" rel="noreferrer" href={href}>
                    {children}
                  </a>
                )
              const [base, anchor] = href.split('#')
              const file = base.split('?')[0]
              const path = resolveDocLink(page.path, file.endsWith('/') ? file + 'README.md' : file)
              if (path && !path.startsWith('docs/'))
                return (
                  <a href={repo + '/blob/main/' + path} target="_blank" rel="noreferrer">
                    {children}
                  </a>
                )
              if (path && pages.some((p) => p.path === path))
                return <Link to={link(path) + (anchor ? '#' + anchor : '')}>{children}</Link>
              if (path && file.endsWith('/')) {
                const dir = path.slice(0, -'README.md'.length)
                const first = pages.find((p) => p.path.startsWith(dir))
                if (!first)
                  return (
                    <a href={repo + '/tree/main/' + dir} target="_blank" rel="noreferrer">
                      {children}
                    </a>
                  )
                const key = dir.split('/')[1].split('-')[0]
                return (
                  <Link
                    to={shelf(key) + (first.section ? '&section=' + encodeURIComponent(first.section) : '')}
                  >
                    {children}
                  </Link>
                )
              }
              return (
                <a target="_blank" rel="noreferrer" href={resolveMarkdownAsset(page.path, href)}>
                  {children}
                </a>
              )
            },
          }}
        >
          {markdown}
        </ReactMarkdown>
      </article>
      {toc.length > 0 && (
        <details className="toc" open={typeof window !== 'undefined' && window.innerWidth > 1050}>
          <summary>本页目录</summary>
          {toc.map((t) => (
            <a key={t.id} className={'depth' + t.level} href={'#' + t.id}>
              {t.text.replace(/[*`]/g, '')}
            </a>
          ))}
        </details>
      )}
    </div>
  )
}
export default function Reader({ page, group, pages }: { page: Page; group: Group; pages: Page[] }) {
  const { size, change, done, toggle, route } = useStudy()
  const [raw, setRaw] = useState('')
  const [error, setError] = useState(false)
  const path = page.path
  const read = done.includes(path)
  const plan = studyPlan(route, done)
  const step = plan.docs.indexOf(path)
  const items = group.items
  const i = items.indexOf(page)
  useEffect(() => {
    const controller = new AbortController()
    fetch(contentUrl(path), { signal: controller.signal })
      .then((r) => {
        if (!r.ok || r.headers.get('content-type')?.startsWith('text/html')) throw Error()
        return r.text()
      })
      .then(setRaw)
      .catch(() => {
        if (!controller.signal.aborted) setError(true)
      })
    return () => controller.abort()
  }, [path])
  const content = useMemo(
    () => (raw ? <Content raw={raw} page={page} pages={pages} /> : null),
    [raw, page, pages],
  )
  return (
    <div className="box reader" style={{ fontSize: size }}>
      <div className="read-controls">
        <Link to={shelf(group.key)}>
          <ArrowLeft />
          目录
        </Link>
        <span>约 {page.minutes} 分钟</span>
        <Link to={graphHref(path)} className="investigate" title="在图谱中查看"><Network size={15}/>图谱</Link>
        <a className="edit" href={repo + '/blob/main/' + path} target="_blank" rel="noreferrer">
          GitHub 原文
          <ExternalLink />
        </a>
        <button
          className="icon-btn"
          title="减小字号"
          disabled={size <= 13}
          onClick={() => change({ size: size - 1 })}
        >
          <Minus />
        </button>
        {size}
        <button
          className="icon-btn"
          title="增大字号"
          disabled={size >= 20}
          onClick={() => change({ size: size + 1 })}
        >
          <Plus />
        </button>
        {group.key === 'templates' && raw && <CopyButton text={raw} />}
        <Save path={path} />
        <button
          className={'mark ' + (read ? 'on' : '')}
          onClick={() => toggle('done', path)}
          aria-pressed={read}
        >
          <Check />
          {read ? '已读' : '标为已读'}
        </button>
      </div>
      {error ? (
        <p className="empty">无法读取文档，请刷新重试。</p>
      ) : (
        content || <p className="empty">加载中…</p>
      )}
      {step >= 0 && (
        <div className="plan-action">
          <Link to="?view=plan">
            学习路径 · 第 {step + 1} / {plan.docs.length} 篇
          </Link>
          <Link
            className="primary"
            onClick={() => {
              if (!read) toggle('done', path)
            }}
            to={plan.docs[step + 1] ? link(plan.docs[step + 1]) : '?view=plan'}
          >
            {plan.docs[step + 1] ? '完成并读下一篇' : '完成并查看进度'}
            <ArrowRight size={14} />
          </Link>
        </div>
      )}
      <div className="neighbors">
        {items[i - 1] ? (
          <Link to={link(items[i - 1].path)}>
            <ChevronLeft />
            {items[i - 1].title}
          </Link>
        ) : (
          <span />
        )}
        {items[i + 1] && (
          <Link to={link(items[i + 1].path)}>
            {items[i + 1].title}
            <ChevronRight />
          </Link>
        )}
      </div>
    </div>
  )
}
