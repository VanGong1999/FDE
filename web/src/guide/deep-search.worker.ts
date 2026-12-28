import { retrieve, type RequestData } from './retrieval'

let data: Promise<Record<string, string>> | undefined
let latest = 0
self.onmessage = async ({ data: request }: MessageEvent<RequestData & { url: string }>) => {
  latest = request.id
  try {
    data ??= fetch(request.url).then((response) => {
      if (!response.ok) throw Error()
      return response.json()
    })
    const bodies = await data
    if (request.id !== latest) return
    const results = retrieve(request, bodies)
    self.postMessage({ id: request.id, total: results.length, results: results.slice(0, 60) })
  } catch {
    data = undefined
    self.postMessage({ id: request.id, failed: true })
  }
}
