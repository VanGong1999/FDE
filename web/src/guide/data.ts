import { create } from 'zustand'
import { persist } from 'zustand/middleware'
import resourceGuide from '../../../docs/00-导读/FDE资源导航.md?raw'

export type Page = { title: string; path: string; section: string; minutes: number }
export type Group = { key: string; name: string; items: Page[] }
export const repo = 'https://github.com/VanGong1999/FDE'
export const link = (path: string) => '?doc=' + encodeURIComponent(path)
export const shelf = (key: string) => '?view=library&group=' + key
export const doc = (slug: string) => 'docs/' + slug + '.md'
export const project = doc('00-导读/转岗实战-客服工单试点')
export const formats = ['热门文章', 'YouTube', '专业网站']
export const resources = resourceGuide
  .split(/^## /m)
  .slice(1, 4)
  .flatMap((section) => {
    const format = section.split('\n')[0]
    return Array.from(
      section.matchAll(/^\| \[([^\]]+)\]\((https:[^)]+)\) \| (.*?) \| (.*?) \| (.*?) \| (.*?) \|$/gm),
      ([, title, url, source, topic, task, score]) => {
        const [, points, thread] = score.match(/\[(\d+)\]\((https:[^)]+)\)/) || []
        return { format, title, url, source, topic, task, points, thread }
      },
    )
  })
export type Resource = (typeof resources)[number]
const step = (title: string, outcome: string, ...slugs: string[]) => ({
  title,
  outcome,
  docs: slugs.map(doc),
})
const role = step(
  '认识 FDE 与岗位边界',
  '对照经历，找出三项能力差距',
  '01-角色认知/什么是FDE',
  '01-角色认知/FDE与SWE对比',
  '01-角色认知/能力模型与成长路径',
)
const scope = step(
  '拆解需求与设计方案',
  '把模糊需求写成一页项目范围',
  '02-交付方法论/需求发现与问题拆解',
  '02-交付方法论/Discover-Design-Deploy-Review',
  'templates/问题陈述',
)
const ai = step(
  '交付企业 AI 系统',
  '用真实约束设计检索、评测与上线方案',
  '03-AI落地/RAG实战精要',
  '03-AI落地/评测Eval与Guardrails',
  '03-AI落地/生产化清单',
)
const portfolio = step(
  '项目实战与模拟面试',
  '完成一份可演示的工单试点作品',
  '00-导读/转岗实战-客服工单试点',
  '04-面试通关/Take-home与演示',
  '04-面试通关/客户模拟操练',
)
const foundation = step(
  '补齐编程与数据基础',
  '用表格描述一次请求的数据流',
  '00-导读/学习路径-零基础',
  '05-能力补强/零基础编程补课地图',
  '05-能力补强/数据工程基石课程',
)
const delivery = step(
  '从试点走到客户采用',
  '制定验收、回退和培训计划',
  '02-交付方法论/POC到生产',
  'templates/POC验收表',
  '05-能力补强/变更管理与培训设计',
)
export const routes = [
  { name: '后端 / 全栈', steps: [role, scope, ai, portfolio] },
  {
    name: '零基础',
    steps: [
      step(
        '了解岗位与工作场景',
        '用自己的话讲清楚客户问题',
        '01-角色认知/什么是FDE',
        '06-行业案例/01-客服坐席助手',
        '00-导读/术语表',
      ),
      foundation,
      scope,
      portfolio,
    ],
  },
  {
    name: '数据 / 算法',
    steps: [
      role,
      step(
        '把模型指标转成业务指标',
        '定义基线与错误成本',
        '02-交付方法论/客户成果方法论',
        '03-AI落地/LLM评测双环',
        '06-行业案例/06-限域数据分析助手',
      ),
      delivery,
      portfolio,
    ],
  },
  {
    name: '产品 / 售前',
    steps: [
      scope,
      step(
        '建立技术判断力',
        '向客户解释检索、工具与权限',
        '03-AI落地/企业AI落地全景',
        '03-AI落地/Agent与工具调用',
        '05-能力补强/企业SSO与权限模型',
      ),
      delivery,
      portfolio,
    ],
  },
  {
    name: '面试冲刺',
    steps: [
      step(
        '确定岗位与面试重点',
        '整理目标公司和能力清单',
        '04-面试通关/面试全景与公司对照',
        '01-角色认知/公司图谱与岗位差异',
        '04-面试通关/4-6周备面计划',
      ),
      step(
        '练习拆解与系统设计',
        '限时画出一张方案图',
        '04-面试通关/Decomposition拆解面',
        '04-面试通关/技术方案与LLM系统设计',
        '04-面试通关/AI系统设计案例操练',
      ),
      step(
        '准备编码和行为面',
        '用 STAR 方法复盘一次项目取舍',
        '04-面试通关/编码与Learning轮',
        '04-面试通关/代码库Learning操练',
        '04-面试通关/行为面STAR题库',
      ),
      portfolio,
    ],
  },
]
type Settings = {
  route: number
  dark: boolean
  compact: boolean
  size: number
  done: string[]
  saved: string[]
  recent: string[]
}
type Actions = {
  change: (value: Partial<Settings>) => void
  toggle: (key: 'done' | 'saved', path: string) => void
  visit: (path: string) => void
}
export const useStudy = create<Settings & Actions>()(
  persist(
    (set, get) => ({
      route: 0,
      dark: false,
      compact: false,
      size: 15,
      done: [],
      saved: [],
      recent: [],
      change: (value) => set(value),
      toggle: (key, path) => {
        const items = get()[key]
        set({ [key]: items.includes(path) ? items.filter((item) => item !== path) : [path, ...items] })
      },
      visit: (path) => set({ recent: [path, ...get().recent.filter((p) => p !== path)].slice(0, 60) }),
    }),
    { name: 'fde-study-v1' },
  ),
)
export function studyPlan(route: number, done: string[]) {
  const steps = routes[route].steps
  const docs = steps.flatMap((step) => step.docs)
  const next = docs.find((path) => !done.includes(path))
  return { steps, docs, next, completed: docs.filter((path) => done.includes(path)).length }
}
