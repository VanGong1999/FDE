import type { GraphNode, GraphEdge } from '../types/graph.ts'
import type { Artifact } from './research.ts'
export function revision(n: GraphNode) {
  return n.history?.[0]?.sha || [n.name, n.abstract].join('\n')
}
export function checkSources(a: Artifact, nodes: Map<string, GraphNode>) {
  return a.sources.flatMap((s) => {
    const live = nodes.get(s.id)
    const stored = a.review?.versions[s.id] ?? revision(s)
    if (live && stored === revision(live)) return []
    return [{ original: s, live, stored }]
  })
}

export function similarFiles(files: Artifact[], id: string, title: string, body: string) {
  const normalize = (s: string) => s.normalize('NFKC').toLowerCase().replace(/\s+/g, '')
  const content = normalize(body)
  const name = normalize(title)
  return files.flatMap((f) => {
    if (f.id === id) return []
    const reason =
      content && normalize(f.body) === content
        ? '正文相同'
        : name && normalize(f.title) === name
          ? '标题相同'
          : ''
    return reason ? [{ file: f, reason }] : []
  })
}

export function disconnected(nodes: GraphNode[], edges: GraphEdge[]) {
  const docs = new Set(nodes.filter((n) => n.path && !n.navigation).map((n) => n.id))
  const linked = new Set<string>()
  for (const e of edges) {
    if (['contains', 'member', 'evolves', 'derived', 'message'].includes(e.kind)) continue
    if (docs.has(e.source) && docs.has(e.target)) {
      linked.add(e.source)
      linked.add(e.target)
    }
  }
  return nodes.filter((n) => docs.has(n.id) && !linked.has(n.id))
}

// Candidate links remain outside the graph until the reader accepts them.
export function suggestions(source: GraphNode, nodes: GraphNode[], edges: GraphEdge[]) {
  const concepts = new Map<string, Set<string>>()
  const connected = new Set([source.id])
  for (const e of edges) {
    if (e.source === source.id) connected.add(e.target)
    if (e.target === source.id) connected.add(e.source)
    if (e.kind !== 'mentions' || !e.target.startsWith('concept:')) continue
    if (!concepts.has(e.source)) concepts.set(e.source, new Set())
    concepts.get(e.source)!.add(e.target)
  }
  const segmenter = new Intl.Segmenter('zh', { granularity: 'word' })
  const stop = new Set(
    '如何 中文 第一 第二 第三 合作 截至 细节 真实 诚实 标题 搭建 基于 公司 产品 行业 业务 帮助 概括 流程 过程 公开 场景 需求 结果 时间 主要 作为 内容 客户 文章 目标 具体 直接 案例 模式 方式 项目 工具 了解 一个 哪些 什么 方法 使用 示例 可以 实现 进行 这些 设计 问题 介绍 系统 文档 需要 它们 以及 方案 应用 通过 数据 相关 配置 所有 其中 当前 原文 下面 页面 对于 以下 选择 例如 创建 不同 用户 对象 允许 支持 添加 显示 包括 类型 来自 可能 关于 本文 其他 用于 查看 the and for with this from https docs com www'.split(
      ' ',
    ),
  )
  const terms = new Set(
    [...segmenter.segment([source.name, source.abstract?.replace(/[a-z]+$/i, '')].join(' ').toLowerCase())]
      .filter(
        (s) => s.isWordLike && s.segment.length >= 2 && !stop.has(s.segment) && !/^\d+$/.test(s.segment),
      )
      .map((s) => s.segment),
  )
  const latin = new Map(
    [...terms].filter((t) => /^[a-z0-9]+$/.test(t)).map((t) => [t, new RegExp('\\b' + t + '\\b', 'i')]),
  )
  const has = (text: string, t: string) => latin.get(t)?.test(text) ?? text.includes(t)
  const candidates = nodes
    .filter((n) => n.path && !n.navigation && !connected.has(n.id))
    .map((n) => ({
      node: n,
      title: n.name.toLowerCase(),
      text: [n.name, n.abstract].join(' ').toLowerCase(),
    }))
  const freq = new Map<string, number>()
  for (const word of terms) freq.set(word, candidates.filter((n) => has(n.text, word)).length)
  return candidates
    .flatMap(({ node, title, text }) => {
      const shared = [...(concepts.get(source.id) || [])]
        .filter((id) => concepts.get(node.id)?.has(id))
        .map((id) => id.slice(8))
      const matched = [...terms]
        .filter((t) => has(text, t) && freq.get(t)! <= 160 && !shared.some((c) => c.toLowerCase() === t))
        .sort((a, b) => Number(has(title, b)) - Number(has(title, a)) || freq.get(a)! - freq.get(b)!)
      const strong = matched.some(
        (t) => has(title, t) && has(source.name.toLowerCase(), t) && freq.get(t)! <= 70,
      )
      const titleMatch = matched.some((t) => has(source.name.toLowerCase(), t))
      if (
        !strong &&
        !(titleMatch && matched.length >= 2) &&
        !(shared.length && matched.length && titleMatch) &&
        shared.length < 2
      )
        return []
      const score =
        shared.length * 5 +
        matched.reduce(
          (s, t) =>
            s +
            (has(title, t) ? 3 : 1) *
              (has(source.name.toLowerCase(), t) ? 3 : 1) *
              Math.log(1 + candidates.length / (freq.get(t)! + 1)),
          0,
        ) +
        (node.group === source.group ? 1 : 0)
      const reason = [
        shared.length ? '共同概念 · ' + shared.join('、') : '',
        matched.length ? '标题或摘录均包含「' + matched.slice(0, 4).join('、') + '」' : '',
      ]
        .filter(Boolean)
        .join('。')
      return [{ node, reason, score }]
    })
    .sort((a, b) => b.score - a.score)
    .slice(0, 3)
}
