export type Vectors = { dictionary: Record<string, string>; documents: Record<string, string> }
const decode = (s: string) => Int8Array.from(atob(s), (c) => c.charCodeAt(0))
export function semanticScores(query: string, index: Vectors) {
  const words = new Intl.Segmenter('zh', { granularity: 'word' })
  const terms = [
    ...new Set(
      Array.from(words.segment(query.toLowerCase()))
        .map((w) => w.segment)
        .filter((t) => Object.hasOwn(index.dictionary, t)),
    ),
  ]
  const scores = new Map<string, number>()
  if (!terms.length) return scores
  const vectors = terms.map((t) => decode(index.dictionary[t]))
  const q = Float64Array.from(vectors[0], (_, i) => vectors.reduce((sum, v) => sum + v[i], 0))
  const length = Math.hypot(...q)
  for (const [id, data] of Object.entries(index.documents)) {
    const v = decode(data)
    const score = v.reduce((s, x, i) => s + x * q[i], 0) / (Math.hypot(...v) * length)
    if (score >= 0.4) scores.set(id, score)
  }
  return new Map([...scores].sort((a, b) => b[1] - a[1]).slice(0, 15))
}
