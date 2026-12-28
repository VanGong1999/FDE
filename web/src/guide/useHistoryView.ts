import { useState, useEffect } from 'react'
import { contentUrl } from '../lib/paths'
import type { HistoryView } from '../types/graph'
export function useHistoryView(date: string) {
  const [snapshot, show] = useState<HistoryView>()
  const [failure, fail] = useState('')
  useEffect(() => {
    if (!date) return
    const controller = new AbortController()
    const timer = setTimeout(async () => {
      fail('')
      try {
        if (!/^\d{4}-\d{2}-\d{2}$/.test(date)) throw Error()
        const r = await fetch(contentUrl('atlas/' + date + '.gz'), { signal: controller.signal })
        if (!r.ok) throw Error()
        const raw = await r.arrayBuffer()
        const stream = new Blob([raw]).stream()
        const value = await new Response(
          new Uint8Array(raw)[0] === 31 ? stream.pipeThrough(new DecompressionStream('gzip')) : stream,
        ).json()
        if (value.date !== date || !value.graph?.nodes || !value.bodies) throw Error()
        if (!controller.signal.aborted) show(value)
      } catch {
        if (!controller.signal.aborted) fail(date)
      }
    }, 140)
    return () => {
      clearTimeout(timer)
      controller.abort()
    }
  }, [date])
  return { snapshot: snapshot?.date === date ? snapshot : undefined, failed: !!date && failure === date }
}
