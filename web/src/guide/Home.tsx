import { useState, useEffect } from 'react'
import { Link } from 'react-router-dom'
import {
  ArrowRight,
  ArrowUpRight,
  BookOpen,
  BriefcaseBusiness,
  Check,
  ChevronRight,
  CircleCheck,
  Code2,
  Compass,
  FileText,
  GraduationCap,
  Layers,
  Map,
  MessagesSquare,
  Network,
  RefreshCw,
  Route,
  Target,
  Waypoints,
} from 'lucide-react'
import { resources, routes, studyPlan, useStudy, link, shelf, project, type Group, type Page } from './data'
import { Resources, Save } from './Resources'
const lessons: Record<string, string> = {
  '01': 'forward-deployed-engineering-means',
  '02': 'Zyw-YA0k3xo',
  '03': 'demystifying-evals',
  '00': 'building-effective-agents',
  '04': 'VnIDWlOzb6s',
}
const signs = [Compass, Target, Code2, MessagesSquare]
export function Plan({ expanded = false, pages }: { expanded?: boolean; pages: Page[] }) {
  const { route, change, done, toggle } = useStudy()
  const { steps, docs, completed, next } = studyPlan(route, done)
  return (
    <section className="box plan">
      <div className="box-head">
        <h2>
          <Route />
          转岗学习路径
        </h2>
        {expanded ? (
          <span>建议每阶段 1–2 周</span>
        ) : (
          <Link to="?view=plan">
            完整路径
            <ChevronRight />
          </Link>
        )}
      </div>
      <div className="row-tabs">
        {routes.map(({ name }, i) => (
          <button key={name} aria-pressed={i === route} onClick={() => change({ route: i })}>
            {name}
          </button>
        ))}
      </div>
      <div className="steps">
        {steps.map(({ title, outcome, docs: items }, i) => {
          const related = resources.find((r) => r.url.includes(lessons[items[0].split('/')[1].slice(0, 2)]))
          const Sign = signs[i]
          const count = items.filter((p) => done.includes(p)).length
          const target = items.find((p) => !done.includes(p)) || items[0]
          return (
            <div
              key={i}
              className={
                'stage ' + (count === items.length ? 'finished' : items.includes(next || '') ? 'up-next' : '')
              }
            >
              <Link className="step" to={link(target)}>
                <span className="step-num">
                  {count === items.length ? <Check size={13} /> : String(i + 1).padStart(2, '0')}
                </span>
                <span className="step-icon">
                  <Sign size={18} />
                </span>
                <div>
                  <strong>{title}</strong>
                  <p>{outcome}</p>
                </div>
                <small>
                  {count ? count + '/' : ''}
                  {items.length} 篇
                </small>
                <ChevronRight size={15} />
              </Link>
              {expanded &&
                items.map((path) => (
                  <div key={path} className="lesson">
                    <button
                      className={'icon-btn ' + (done.includes(path) ? 'on' : '')}
                      title={done.includes(path) ? '标为未完成' : '标为已完成'}
                      aria-pressed={done.includes(path)}
                      onClick={() => toggle('done', path)}
                    >
                      <CircleCheck size={16} />
                    </button>
                    <Link to={link(path)}>
                      {pages.find((p) => p.path === path)?.title}
                      {path === next && <em>下一篇</em>}
                    </Link>
                    <Save path={path} />
                  </div>
                ))}
              {expanded && related && (
                <a className="lesson extra" target="_blank" rel="noreferrer" href={related.url}>
                  <ArrowUpRight size={14} />
                  {related.format} · {related.title}
                </a>
              )}
            </div>
          )
        })}
      </div>
      <div className="plan-foot">
        <span>学习进度</span>
        <progress value={completed} max={docs.length} />
        <b>
          {completed} / {docs.length}
        </b>
        <Link to={link(next || project)}>
          {next ? (completed ? '继续学习' : '开始学习') : '实战演练'}
          <ArrowRight size={14} />
        </Link>
      </div>
    </section>
  )
}
const tiles = [
  ['01', '角色认知', Compass],
  ['02', '交付方法', Layers],
  ['03', 'AI 落地', Code2],
  ['04', '面试通关', MessagesSquare],
  ['06', '行业案例', BriefcaseBusiness],
  ['10', '概念课程', GraduationCap],
  ['14', '本体论', Network],
  ['templates', '交付模板', FileText],
  ['15', '系统设计', Waypoints],
] as const
export function Topics({ groups }: { groups: Group[] }) {
  return (
    <section className="box topics">
      <div className="box-head">
        <h2>
          <BookOpen />
          知识分区
        </h2>
        <Link to="?view=library">
          全部目录
          <ChevronRight />
        </Link>
      </div>
      <div className="tiles">
        {tiles.map(([key, name, Icon]) => (
          <Link key={key} to={shelf(key)}>
            <Icon size={17} />
            {name}
            <small>{groups.find((g) => g.key === key)?.items.length}</small>
          </Link>
        ))}
      </div>
    </section>
  )
}
function Timer() {
  const [time, setTime] = useState(60)
  const [running, setRunning] = useState(false)
  useEffect(() => {
    if (!running || time === 0) return
    const timer = setTimeout(() => setTime(time - 1), 1000)
    return () => clearTimeout(timer)
  }, [running, time])
  return (
    <button
      className="timer"
      onClick={() => {
        if (!time) {
          setTime(60)
          setRunning(true)
        } else setRunning(!running)
      }}
    >
      {!time
        ? '时间到 · 重练'
        : running
          ? '暂停 · ' + time + ' 秒'
          : time === 60
            ? '开始 60 秒口述'
            : '继续 · ' + time + ' 秒'}
    </button>
  )
}
export function Practice({ pages }: { pages: Page[] }) {
  const questions = pages.filter((p) => p.path.startsWith('docs/09-') && p.section)
  const [index, setIndex] = useState(
    Math.max(
      0,
      questions.findIndex((p) => p.path.endsWith('11.聊天机器人需求调研.md')),
    ),
  )
  const q = questions[index]
  return (
    <section className="box practice">
      <div className="box-head">
        <h2>
          <MessagesSquare />
          面试一练
        </h2>
        <button
          onClick={() =>
            setIndex((index + 1 + Math.floor(Math.random() * (questions.length - 1))) % questions.length)
          }
        >
          <RefreshCw />
          换一题
        </button>
      </div>
      <span className="tag">{q.section}</span>
      <p>{q.title}</p>
      <div className="practice-bottom">
        <Timer key={q.path} />
        <Link to={link(q.path)}>
          查看参考回答
          <ArrowUpRight size={14} />
        </Link>
        <Save path={q.path} />
      </div>
    </section>
  )
}
export default function Home({ groups, pages }: { groups: Group[]; pages: Page[] }) {
  const { route, done, recent } = useStudy()
  const { next } = studyPlan(route, done)
  const last = pages.find((p) => p.path === recent[0])
  return (
    <>
      <section className="mast">
        <div className="kicker">FORWARD DEPLOYED ENGINEERING</div>
        <h1>FDE 转岗学习指南</h1>
        <p>从理解客户需求到交付 AI 系统，练好现场工程师的基本功。</p>
        <div className="hero-actions">
          <Link className="primary" to={link(last?.path || next || project)}>
            {last ? '继续阅读' : '开始学习'}
            <ArrowRight size={15} />
          </Link>
          <Link to={link(project)}>
            <BriefcaseBusiness size={15} />
            项目实战
          </Link>
        </div>
      </section>
      {last && (
        <Link className="continue" to={link(last.path)}>
          <BookOpen size={14} />
          上次读到 <span>{last.title}</span>
          <ChevronRight size={14} />
        </Link>
      )}
      <div className="home-grid">
        <Plan pages={pages} />
        <Resources small />
        <Topics groups={groups} />
        <Practice pages={pages} />
      </div>
      <Link to="?view=graph" className="map-link">
        <Map size={16} />
        在知识图谱中探索各章节的联系
        <ArrowRight size={15} />
      </Link>
    </>
  )
}
