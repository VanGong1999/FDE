import { execFileSync } from 'node:child_process'
import { mkdir, writeFile } from 'node:fs/promises'
import { gzipSync } from 'node:zlib'
import path from 'node:path'

export function changes(before, after) {
  const lines = (s) =>
    s
      .replace(/!\[[^\]]*\]\([^)]*\)/g, '')
      .replace(/\[([^\]]+)\]\([^)]*\)/g, '$1')
      .split(/\n|。/)
      .map((x) => x.trim())
      .filter((x) => x.length >= 10 && x.length <= 320 && !/^[!#|<[]/.test(x))
  const old = new Set(lines(before)),
    current = new Set(lines(after))
  const removed = [...old].filter((x) => !current.has(x)),
    added = [...current].filter((x) => !old.has(x))
  if (!added.length) return
  const normalize = (x) => x.replace(/禁止|不得|不能|不允许|允许|必须|不可|不|无需|需要|应当|可以|\s/g, '')
  const negative = (x) => /禁止|不得|不能|不允许|不可|不支持|无需/.test(x)
  for (const a of removed.slice(0, 200)) {
    const b = added.find((x) => normalize(x) === normalize(a) && negative(x) !== negative(a))
    if (b) return { kind: '可能矛盾', before: a, after: b }
  }
  const grams = (s) => new Set(s.match(/.(?=..)/gu)?.map((_, i) => s.slice(i, i + 3)))
  let best = 0.45,
    pair
  for (const a of removed.slice(0, 80)) {
    const left = grams(a)
    for (const b of added.slice(0, 80)) {
      const right = grams(b)
      const rank = (2 * [...left].filter((g) => right.has(g)).length) / (left.size + right.size)
      if (rank > best) {
        best = rank
        pair = { kind: '替代候选', before: a, after: b }
      }
    }
  }
  return pair || (!removed.length ? { kind: '补充候选', after: added[0] } : undefined)
}
export async function history(root, writeConnections) {
  const dir = path.join(root, 'web/public/atlas')
  await mkdir(dir, { recursive: true })
  const git = (...args) =>
    execFileSync('git', args, { cwd: root, maxBuffer: 128 * 1024 * 1024, encoding: 'utf8' })
  const days = new Map()
  for (const line of git('log', '--format=%as %H', '--', 'docs').trim().split('\n')) {
    const [date, sha] = line.split(' ')
    if (sha && !days.has(date)) days.set(date, sha)
  }
  const blobs = new Map(),
    events = []
  let previous = new Map()
  for (const [date, sha] of [...days].reverse()) {
    const entries = git('ls-tree', '-rz', sha, '--', 'docs')
      .split('\0')
      .flatMap((row) => {
        const [meta, id] = row.split('\t')
        if (!/^docs\/(?:\d\d-[^/]+|templates)\/(?!en\/|\.).+\.md$/.test(id)) return []
        return [[id, meta.split(' ')[2]]]
      })
    const missing = [...new Set(entries.map(([, hash]) => hash).filter((h) => !blobs.has(h)))]
    if (missing.length) {
      const buf = execFileSync('git', ['cat-file', '--batch'], {
        cwd: root,
        input: missing.join('\n') + '\n',
        maxBuffer: 128 * 1024 * 1024,
      })
      let start = 0
      for (const hash of missing) {
        const end = buf.indexOf(10, start),
          size = Number(buf.toString('ascii', start, end).split(' ')[2])
        blobs.set(hash, buf.toString('utf8', end + 1, end + 1 + size))
        start = end + size + 2
      }
    }
    const corpus = new Map(),
      groups = new Map()
    for (const [id, hash] of entries) {
      const raw = blobs.get(hash),
        [, folder, ...parts] = id.split('/'),
        key = folder === 'templates' ? folder : folder.slice(0, 2)
      if (!groups.has(key))
        groups.set(key, { key, name: key === 'templates' ? '交付模板' : folder.slice(3), items: [] })
      groups.get(key).items.push({
        path: id,
        title: raw.match(/^#\s+(.+)$/m)?.[1].replace(/[*\x60]/g, '') || path.basename(id, '.md'),
        section: parts.length > 1 ? parts[0] : '',
      })
      corpus.set(id, raw)
      if (previous.has(id) && previous.get(id) !== raw && !id.includes('中文全集')) {
        const change = changes(previous.get(id), raw)
        if (change) events.push({ id, date, sha, ...change })
      }
    }
    const graph = await writeConnections(root, [...groups.values()], corpus, sha)
    await writeFile(
      path.join(dir, date + '.gz'),
      gzipSync(JSON.stringify({ date, sha, graph, bodies: Object.fromEntries(corpus) })),
    )
    previous = corpus
  }
  return { dates: [...days.keys()].sort(), events: events.reverse() }
}
