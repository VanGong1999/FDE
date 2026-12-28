import { readdir, readFile, writeFile, mkdir } from 'node:fs/promises'
import { writeConnections } from './connections.mjs'
import path from 'node:path'

export async function buildLibrary(root, tracks) {
  const docs = path.join(root, 'docs')
  const folders = (await readdir(docs)).filter((n) => /^\d\d-/.test(n) || n === 'templates').sort()
  const library = []
  const bodies = {}
  const corpus = new Map()
  const aliases = new Map(tracks.flatMap((t) => t.docs.map((d) => [d.path, d.title])))
  const order = new Map([...aliases.keys()].map((p, i) => [p, i]))
  for (const folder of folders) {
    const key = folder === 'templates' ? 'templates' : folder.slice(0, 2)
    const name =
      key === 'templates'
        ? '交付模板'
        : tracks
            .find((t) => t.docs.some((d) => d.path.startsWith('docs/' + folder + '/')))
            ?.name.replace(/^\d+\s*/, '') || folder.slice(3)
    const items = []
    const files = (await readdir(path.join(docs, folder), { recursive: true }))
      .filter((f) => f.endsWith('.md') && !f.startsWith('en/') && !f.startsWith('.'))
      .sort((a, b) =>
        a.replace('README.md', '!').localeCompare(b.replace('README.md', '!'), 'zh-CN', { numeric: true }),
      )
    for (const file of files) {
      const docPath = 'docs/' + folder + '/' + file
      const raw = await readFile(path.join(root, docPath), 'utf8')
      corpus.set(docPath, raw)
      const heading = raw.match(/^#\s+(.+)$/m)?.[1]?.replace(/[*`]/g, '')
      const alias = aliases.get(docPath)
      const fallback = file.endsWith('conditional-formatting.md') ? '条件格式' : path.basename(file, '.md')
      const label = file === 'README.md' ? name + ' · 目录' : alias || heading || fallback
      const title = label
        .replace(/^\d+\s+(?!天)/, '')
        .replaceAll('\\[', '[')
        .replaceAll('\\]', ']')
      const section = file.includes('/') ? file.split('/')[key === '14' ? 1 : 0].replace(/^\d+[-.]/, '') : ''
      items.push({ title, path: docPath, section, minutes: Math.max(1, Math.ceil(raw.length / 480)) })
      if (!file.includes('中文全集'))
        bodies[docPath] = raw
          .replace(/<!--[\s\S]*?-->/g, '')
          .replace(/\s+/g, ' ')
          .toLowerCase()
    }
    if (!['09', '10', '14', '15'].includes(key))
      items.sort((a, b) => (order.get(a.path) ?? Infinity) - (order.get(b.path) ?? Infinity))
    library.push({ key, name, items })
  }
  const out = path.join(root, 'web/public')
  await mkdir(out, { recursive: true })
  await writeFile(path.join(out, 'library.json'), JSON.stringify(library))
  await writeFile(path.join(out, 'search.json'), JSON.stringify(bodies))
  await writeConnections(root, library, corpus)
  console.log(
    'Library:',
    library.reduce((sum, group) => sum + group.items.length, 0),
    'pages',
  )
}
