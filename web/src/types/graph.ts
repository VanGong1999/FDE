export const nodeLabels = {
  group: '分区',
  concept: '概念',
  article: '文章',
  exercise: '面试',
  case: '案例',
  template: '模板',
  reference: '本体文档',
} as const

export const edgeLabels = {
  contains: '收录',
  reference: '引用',
  mentions: '涉及概念',
  prerequisite: '建议先读',
  example: '实践示例',
  personal: '个人连线',
} as const

export interface GraphNode {
  id: string
  name: string
  kind: keyof typeof nodeLabels
  path?: string
  group?: string
  section?: string
  aliases?: string[]
  sourceUrl?: string
  navigation?: boolean
}

export interface GraphEdge {
  id: string
  source: string
  target: string
  kind: keyof typeof edgeLabels
  evidence: string
  label?: string
}

export interface KnowledgeGraph {
  nodes: GraphNode[]
  edges: GraphEdge[]
  communities: { id: string; name: string; members: string[] }[]
}
