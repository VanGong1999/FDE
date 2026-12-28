import { useEffect, useRef, useState } from 'react'
import type { RequestData, Match } from './retrieval'
import { contentUrl } from '../lib/paths'

export function useDeepSearch(
  enabled: boolean,
  { historical, bodies, query, nodes, edges, type, exclude }: Omit<RequestData, 'id'>,
) {
  const worker = useRef<Worker | null>(null)
  const counter = useRef(0)
  const [reply, set] = useState<{
    id: number
    query: string
    type: string
    exclude: string
    nodes: typeof nodes
    edges: typeof edges
    results?: Match[]
    total?: number
    failed?: boolean
  }>()
  useEffect(() => () => worker.current?.terminate(), [])
  useEffect(() => {
    const id = ++counter.current
    if (!enabled || !query.trim()) return
    const timer = setTimeout(() => {
      try {
        worker.current ??= new Worker(new URL('./deep-search.worker.ts', import.meta.url), { type: 'module' })
        worker.current.onmessage = (e) => {
          if (e.data.id === counter.current) set({ ...e.data, query, type, exclude, nodes, edges })
        }
        worker.current.onerror = () => {
          worker.current?.terminate()
          worker.current = null
          set({ id, query, type, exclude, nodes, edges, failed: true })
        }
        worker.current.postMessage({
          id,
          historical,
          bodies,
          query,
          type,
          exclude,
          url: new URL(contentUrl('search.json'), location.href).href,
          nodes,
          edges,
        })
      } catch {
        set({ id, query, type, exclude, nodes, edges, failed: true })
      }
    }, 220)
    return () => clearTimeout(timer)
  }, [enabled, historical, bodies, query, nodes, edges, type, exclude])
  return enabled &&
    reply?.query === query &&
    reply.type === type &&
    reply.exclude === exclude &&
    reply.nodes === nodes &&
    reply.edges === edges
    ? reply
    : undefined
}
