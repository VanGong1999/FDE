import { retrieve, type RequestData } from './retrieval'
import { semanticScores, type Vectors } from './vectors'
let data: Promise<Record<string, string>> | undefined
let index: Promise<Vectors | undefined> | undefined
let latest = 0
async function json(url: string) {
  const r = await fetch(url)
  if (!r.ok) throw Error()
  return r.json()
}
self.onmessage = async ({ data: request }: MessageEvent<RequestData & { url: string }>) => {
  latest = request.id
  try {
    const [bodies, vectors] = request.historical
      ? [{}, undefined]
      : await Promise.all([
          (data ??= json(request.url)),
          (index ??= json(new URL('atlas/vectors.json', request.url).href).catch(() => undefined)),
        ])
    if (request.id !== latest) return
    const results = retrieve(request, bodies, vectors ? semanticScores(request.query, vectors) : undefined)
    self.postMessage({ id: request.id, total: results.length, results: results.slice(0, 60) })
  } catch {
    data = undefined
    self.postMessage({ id: request.id, failed: true })
  }
}
