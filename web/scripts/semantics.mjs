import { writeFile } from 'node:fs/promises'
import path from 'node:path'
const words = new Intl.Segmenter('zh', { granularity: 'word' })
const stop = new Set(
  '一个 这个 其他 通过 可以 如何 使用 进行 包括 以及 这些 需要 用于 例如 如果 可能 已经 页面 以下 相关 能够 其中 有关 任何 我们 他们 怎么 选择 这里 只有 提供 支持 创建 添加 介绍 内容 显示 the and with from for this com www https docs palantir'.split(
    ' ',
  ),
)
const terms = (s) =>
  Array.from(words.segment(s.toLowerCase()))
    .filter(
      (t) => t.isWordLike && t.segment.length > 1 && !stop.has(t.segment) && !/^[0-9_]+$/.test(t.segment),
    )
    .map((t) => t.segment)
const dot = (a, b) => {
  let sum = 0
  for (let i = 0; i < a.length; i++) sum += a[i] * b[i]
  return sum
}
function unit(a) {
  const n = Math.sqrt(dot(a, a)) || 1
  return a.map((x) => x / n)
}
function encoded(a) {
  return Buffer.from(Int8Array.from(unit(a), (x) => Math.round(127 * x))).toString('base64')
}

// Orthogonal iteration on the sparse TF-IDF matrix. Project terms and documents
// into the same latent space, leaving query projection and cosine scoring to the worker.
export async function semanticIndex(dir, nodes, edges, corpus) {
  const docs = nodes.filter((n) => n.path && !n.navigation),
    df = new Map()
  const counts = docs.map((n) => {
    const tf = new Map()
    const plain = corpus
      .get(n.path)
      .replace(/<!--[^]*?-->|https?:\/\/\S+|\]\([^)]*\)|\x60\x60\x60[^]*?\x60\x60\x60/g, ' ')

    for (const term of terms(plain)) tf.set(term, (tf.get(term) || 0) + 1)
    for (const term of terms(n.name + ' ' + (n.section || ''))) tf.set(term, (tf.get(term) || 0) + 15)
    for (const t of tf.keys()) df.set(t, (df.get(t) || 0) + 1)
    return tf
  })
  const cols = new Map()
  const rows = counts.map((tf) => {
    const row = [...tf]
      .filter(([t]) => df.get(t) >= 2 && df.get(t) < docs.length * 0.45)
      .map(([t, f]) => [t, (1 + Math.log(f)) * Math.log(docs.length / df.get(t))])
    const w = unit(row.map((x) => x[1]))
    return row.map(([t], i) => {
      if (!cols.has(t)) cols.set(t, cols.size)
      return [cols.get(t), w[i]]
    })
  })
  let seed = 73
  const random = () => (seed = (Math.imul(seed, 1664525) + 1013904223) | 0) / 2147483648
  let basis = Array.from({ length: Math.min(80, docs.length) }, () => Float64Array.from(docs, random))
  const project = (v) => {
    const u = new Float64Array(cols.size)
    for (let i = 0; i < rows.length; i++) for (const [j, x] of rows[i]) u[j] += v[i] * x
    return u
  }
  for (let round = 0; round < 5; round++)
    for (let d = 0; d < basis.length; d++) {
      const u = project(basis[d])
      const v = Float64Array.from(rows, (row) => {
        let s = 0
        for (const [j, x] of row) s += x * u[j]
        return s
      })
      for (let k = 0; k < d; k++) {
        const b = basis[k],
          f = dot(v, b)
        for (let i = 0; i < v.length; i++) v[i] -= b[i] * f
      }
      basis[d] = unit(v)
    }
  const vectors = docs.map((_, i) => unit(basis.map((b) => b[i])))
  const termBasis = basis.map(project)
  const dictionary = Object.fromEntries([...cols].map(([t, i]) => [t, encoded(termBasis.map((b) => b[i]))]))
  await writeFile(
    path.join(dir, 'vectors.json'),
    JSON.stringify({
      dictionary,
      documents: Object.fromEntries(docs.map((n, i) => [n.id, encoded(vectors[i])])),
    }),
  )
  const connected = new Set(edges.flatMap((e) => [e.source + '|' + e.target, e.target + '|' + e.source]))
  const pairs = []
  docs.forEach((n, i) => {
    const best = []
    for (let j = 0; j < docs.length; j++) {
      if (i === j || connected.has(n.id + '|' + docs[j].id)) continue
      const cosine = dot(vectors[i], vectors[j])
      if (cosine < 0.52) continue
      const importance = (t) =>
        Math.log(1 + counts[i].get(t)) * Math.log(1 + counts[j].get(t)) * Math.log(docs.length / df.get(t))
      const shared = [...counts[i].keys()]
        .filter((t) => counts[j].has(t) && df.get(t) < docs.length * 0.09)
        .sort((a, b) => importance(b) - importance(a))
      if (shared.length < 2) continue
      best.push({
        id: docs[j].id,
        score: Math.round(cosine * 100),
        terms: shared.slice(0, 4),
        cross: n.group !== docs[j].group,
      })
    }
    best.sort((a, b) => b.score - a.score)
    n.near = best.slice(0, 6)
    const cross = best.find((b) => b.cross)
    if (cross && !pairs.some((p) => p.id === n.id || p.source === cross.id))
      pairs.push({ ...cross, source: n.id })
  })
  return pairs.sort((a, b) => b.score - a.score).slice(0, 50)
}

export function entities(corpus, known) {
  const found = new Map()
  const seen = new Set(known.flat().map((s) => s.toLowerCase()))
  for (const [id, text] of corpus) {
    if (id.includes('中文全集')) continue
    for (const match of text.matchAll(
      /([A-Z][a-zA-Z]+(?:[ -](?:[A-Z][a-zA-Z]+|of|as|and)){1,5})\s*[（(]([A-Z]{2,7})[）)]/g,
    )) {
      const [, full, alias] = match
      if (
        seen.has(alias.toLowerCase()) ||
        full
          .split(/[ -]/)
          .map((w) => w[0])
          .join('')
          .replace(/[a-z]/g, '') !== alias
      )
        continue
      const key = full.toLowerCase()
      if (!found.has(key)) found.set(key, { full, alias, ids: new Set() })
      found.get(key).ids.add(id)
    }
  }
  return [...found.values()].map(({ full, alias, ids }) => ({ full, alias, ids: [...ids] }))
}
