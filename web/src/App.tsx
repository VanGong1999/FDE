import { lazy, Suspense, useEffect, useState, useMemo } from 'react'
import { BrowserRouter, Link, Navigate, useLocation } from 'react-router-dom'
import {
  BookMarked,
  Bookmark,
  BookOpen,
  Boxes,
  ChevronRight,
  CircleCheck,
  Compass,
  ExternalLink,
  Files,
  Globe,
  History,
  House,
  Menu,
  MessagesSquare,
  Moon,
  Network,
  PanelLeft,
  Route,
  Search,
  Sun,
  X,
} from 'lucide-react'
import Home, { Plan } from './guide/Home'
import { Library, Personal, SearchPanel } from './guide/Library'
import { Resources } from './guide/Resources'
import { link, shelf, repo, useStudy, type Group } from './guide/data'
import { contentUrl } from './lib/paths'
import './guide/style.css'

const Reader = lazy(() => import('./guide/Reader'))
const Ontology = lazy(() => import('./ontology/Reader'))
const Graph = lazy(() => import('./guide/Graph'))
const menu = [
  [
    '学习导航',
    [
      ['home', '学习首页', House],
      ['plan', '学习路径', Route],
      ['library', '知识目录', BookOpen],
      ['graph', '知识图谱', Network],
      ['resources', '精选资源', Globe],
    ],
  ],
  [
    '实战专区',
    [
      ['09', '面试题库', MessagesSquare],
      ['15', 'AI 系统设计', Boxes],
      ['14', 'Palantir 本体论', Compass],
      ['templates', '交付模板', Files],
    ],
  ],
  [
    '我的学习',
    [
      ['saved', '我的收藏', Bookmark],
      ['recent', '阅读记录', History],
      ['done', '已读文档', CircleCheck],
    ],
  ],
] as const
const sections = menu.flatMap(([, items]) => [...items])
function Site() {
  const location = useLocation()
  const params = new URLSearchParams(location.search)
  const legacy = location.hash.startsWith('#/docs/')
    ? new URL(location.hash.slice(2), 'https://local/')
    : null
  const path = params.get('doc')
  const view = params.get('view') || 'home'
  const group = params.get('group') || ''
  const [groups, setGroups] = useState<Group[]>([])
  const [failed, setFailed] = useState(false)
  const [drawer, setDrawer] = useState(false)
  const [search, setSearch] = useState(false)
  const { dark, change, compact, saved, done, visit } = useStudy()
  const pages = useMemo(() => groups.flatMap((g) => g.items), [groups])
  const page = pages.find((p) => p.path === path)
  const current = groups.find((g) => g.items.some((p) => p.path === path))
  const active = path
    ? 'library'
    : view === 'library' && sections.some(([key]) => key === group)
      ? group
      : view
  const title = sections.find(([key]) => key === active)?.[1] || '学习首页'
  useEffect(() => {
    const controller = new AbortController()
    fetch(contentUrl('library.json'), { signal: controller.signal })
      .then((r) => r.json())
      .then(setGroups)
      .catch(() => {
        if (!controller.signal.aborted) setFailed(true)
      })
    return () => controller.abort()
  }, [])
  useEffect(() => {
    if (page) visit(page.path)
    document.title = (page?.title || title) + ' · FDE 知识库'
  }, [page, title, visit])
  useEffect(() => {
    function keys(e: KeyboardEvent) {
      if (current?.key === '14') return
      if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === 'k') {
        e.preventDefault()
        setSearch((s) => !s)
      }
      if (e.key === 'Escape') setDrawer(false)
    }
    document.addEventListener('keydown', keys)
    return () => document.removeEventListener('keydown', keys)
  }, [current])
  useEffect(() => {
    if (!location.hash || location.hash.startsWith('#/')) window.scrollTo(0, 0)
  }, [location.search, location.hash])
  const error = (
    <div className="empty">
      页面无法加载。<a href="./">返回首页</a>
    </div>
  )
  const loading = <div className="empty">正在打开知识库…</div>
  if (!path && legacy) {
    const anchor = legacy.searchParams.get('id')
    let decoded: string
    try {
      decoded = decodeURIComponent(legacy.pathname.slice(1))
    } catch {
      return error
    }
    return <Navigate replace to={link(decoded) + (anchor ? '#' + anchor : '')} />
  }
  if (failed) return error
  if (!groups.length) return loading
  const oldDay = path?.match(/^docs\/15-FDE30天-AI系统设计\/(\d{2})-Day\d+-/)
  if (oldDay && !page) {
    const recipe = pages.find(
      (p) =>
        p.path.includes('/recipes/') &&
        p.path
          .split('/')
          .at(-2)
          ?.startsWith(oldDay[1] + '-'),
    )
    if (recipe) return <Navigate replace to={link(recipe.path)} />
  }
  if (path && page && current?.key === '14')
    return (
      <Suspense fallback={loading}>
        <Ontology key={path} docPath={path} />
      </Suspense>
    )
  return (
    <div
      className={'guide' + (dark ? ' night' : '') + (compact ? ' collapsed' : '') + (drawer ? ' drawer' : '')}
    >
      <a className="skip" href="#content">
        跳到正文
      </a>
      {drawer && <button className="veil" onClick={() => setDrawer(false)} aria-label="收起导航" />}
      <aside
        className="rail"
        onClick={(e) => {
          if ((e.target as Element).closest('a')) setDrawer(false)
        }}
      >
        <div className="brand-line">
          <Link className="guide-brand" to="./">
            <img src={contentUrl('mark.svg')} alt="" width="32" height="32" />
            <b>FDE 知识库</b>
          </Link>
          <button className="mobile icon-btn" aria-label="关闭导航" onClick={() => setDrawer(false)}>
            <X size={16} />
          </button>
        </div>
        <nav>
          {menu.map(([label, items]) => (
            <div key={label} className="menu-group">
              <div>{label}</div>
              {items.map(([key, text, Icon]) => (
                <Link
                  key={key}
                  aria-current={key === active ? 'page' : undefined}
                  title={text}
                  to={label === '实战专区' ? shelf(key) : key === 'home' ? './' : '?view=' + key}
                >
                  <Icon />
                  <span>{text}</span>
                  {key === 'saved' && saved.length > 0 && <small>{saved.length}</small>}
                  {key === 'done' && done.length > 0 && <small>{done.length}</small>}
                </Link>
              ))}
            </div>
          ))}
        </nav>
        <div className="rail-bottom">
          <a href={repo + '/blob/main/CONTRIBUTING.md'} target="_blank" rel="noreferrer" title="参与共建">
            <BookMarked size={16} />
            <span>参与共建</span>
            <ExternalLink size={13} />
          </a>
        </div>
      </aside>
      <div className="workspace">
        <header className="toolbar">
          <button
            aria-label="展开或收起侧栏"
            className="desktop icon-btn"
            onClick={() => change({ compact: !compact })}
          >
            <PanelLeft />
          </button>
          <button aria-label="打开导航" className="mobile icon-btn" onClick={() => setDrawer(true)}>
            <Menu />
          </button>
          <div className="crumbs">
            <Link to="./">FDE 知识库</Link>
            <ChevronRight size={13} />
            {current ? <Link to={shelf(current.key)}>{current.name}</Link> : title}
          </div>
          <button className="find" aria-label="全站搜索" onClick={() => setSearch(true)}>
            <Search size={15} />
            <span>搜索文档、视频、资源</span>
            <kbd>⌘ K</kbd>
          </button>
          <button
            className="icon-btn"
            onClick={() => change({ dark: !dark })}
            title={dark ? '切换浅色' : '切换深色'}
          >
            {dark ? <Sun /> : <Moon />}
          </button>
          <a className="github" href={repo} target="_blank" rel="noreferrer" aria-label="GitHub 仓库">
            <svg viewBox="0 0 24 24" width="18" height="18" fill="currentColor">
              <path d="M12 1a11 11 0 0 0-3.48 21.44c.55.1.75-.24.75-.53v-2.05c-3.06.67-3.7-1.3-3.7-1.3-.5-1.27-1.23-1.61-1.23-1.61-1-.68.08-.67.08-.67 1.1.08 1.69 1.14 1.69 1.14.98 1.68 2.57 1.2 3.2.92.1-.7.39-1.2.7-1.47-2.44-.28-5.01-1.22-5.01-5.44 0-1.2.43-2.18 1.13-2.95-.11-.28-.49-1.4.11-2.91 0 0 .92-.3 3.03 1.12a10.5 10.5 0 0 1 5.5 0c2.1-1.42 3.03-1.12 3.03-1.12.6 1.51.22 2.63.11 2.91.7.77 1.13 1.75 1.13 2.95 0 4.23-2.58 5.15-5.03 5.43.4.34.75 1 .75 2.04v3.01c0 .3.2.64.76.53A11 11 0 0 0 12 1Z" />
            </svg>
            <span>GitHub</span>
          </a>
        </header>
        <main id="content" key={view === 'graph' && !path ? 'graph' : location.search}>
          <Suspense fallback={loading}>
            {path ? (
              page && current ? (
                <Reader page={page} group={current} pages={pages} />
              ) : (
                error
              )
            ) : view === 'plan' ? (
              <Plan expanded pages={pages} />
            ) : view === 'resources' ? (
              <Resources />
            ) : view === 'library' ? (
              <Library groups={groups} group={group} />
            ) : view === 'graph' ? (
              <Graph />
            ) : ['saved', 'recent', 'done'].includes(view) ? (
              <Personal pages={pages} view={view} />
            ) : (
              <Home groups={groups} pages={pages} />
            )}
          </Suspense>
        </main>
      </div>
      {search && <SearchPanel pages={pages} close={() => setSearch(false)} />}
    </div>
  )
}
export default function App() {
  return (
    <BrowserRouter basename={import.meta.env.BASE_URL}>
      <Site />
    </BrowserRouter>
  )
}
