export const nodeLabels = {
  group: '分区',
  revision: '修订',
  unit: '摘录',
  topic: '社群',
  message: '调查轮次',
  memory: '笔记',
  crystal: '结晶',
  report: '报告',
  blog: '博客',
  thread: '会话',
  concept: '概念',
  article: '文章',
  exercise: '面试',
  case: '案例',
  template: '模板',
  reference: '本体文档',
} as const

export const edgeLabels = {
  contains: '收录',
  evolves: '演化',
  derived: '源自',
  member: '属于社群',
  message: '属于会话',
  reference: '引用',
  mentions: '涉及概念',
  prerequisite: '建议先读',
  example: '实践示例',
  personal: '个人连线',
  related: '概念共现',
} as const

export interface GraphNode {
  id: string
  name: string
  kind: keyof typeof nodeLabels
  path?: string
  origin?: string
  commit?: string
  group?: string
  section?: string
  aliases?: string[]
  sourceUrl?: string
  date?: string
  history?: { sha: string; date: string }[]
  abstract?: string
  is_crystal?: boolean
  near?: Similarity[]
  navigation?: boolean
}

export interface GraphEdge {
  id: string
  source: string
  target: string
  kind: keyof typeof edgeLabels
  evidence: string
  proof?: string[]
  date?: string
  label?: string
}

export interface KnowledgeGraph {
  dates?: string[]
  discoveries?: (Similarity & { source: string })[]
  events?: { id: string; date: string; sha: string; kind: string; before?: string; after: string }[]

  nodes: GraphNode[]
  edges: GraphEdge[]
  communities: { id: string; name: string; members: string[]; summary?: string; sources?: string[] }[]
}

export type Similarity = { id: string; score: number; terms: string[]; cross: boolean }
export type HistoryView = { date: string; sha: string; graph: KnowledgeGraph; bodies: Record<string, string> }
