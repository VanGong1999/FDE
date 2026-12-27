import { useEffect, useState, useRef } from 'react'
import { useNavigate } from 'react-router-dom'
import graph from '../data/knowledge-graph.json'
import { ForceGraphPanel } from '../components/ForceGraphPanel'
import type { KnowledgeGraph } from '../types/graph'
import { link } from './data'
export default function Graph() {
  const ref = useRef<HTMLDivElement>(null)
  const [size, setSize] = useState({ width: 0, height: 0 })
  const navigate = useNavigate()
  useEffect(() => {
    const observer = new ResizeObserver(([e]) =>
      setSize({ width: e.contentRect.width, height: e.contentRect.height }),
    )
    observer.observe(ref.current!)
    return () => observer.disconnect()
  }, [])
  return (
    <section className="box">
      <div className="box-head">
        <h2>知识图谱</h2>
        <span>每个分区取前 6 篇 · 缩放查看，点选阅读</span>
      </div>
      <div ref={ref} style={{ height: '70dvh' }}>
        <ForceGraphPanel onOpen={(path) => navigate(link(path))} graph={graph as KnowledgeGraph} {...size} />
      </div>
    </section>
  )
}
