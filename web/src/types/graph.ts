export type NodeType = 'hub' | 'track' | 'doc'

export interface GraphNode {
  id: string
  name: string
  type: NodeType
  group: number
  val: number
  color: string
  path: string | null
  trackId?: string
  docCount?: number
}

export interface GraphLink {
  source: string | GraphNode
  target: string | GraphNode
}

export interface KnowledgeGraph {
  nodes: GraphNode[]
  links: GraphLink[]
}
