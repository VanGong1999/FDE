import { readFileSync, readdirSync, existsSync } from 'node:fs'
import assert from 'node:assert/strict'
import { createElement } from 'react'
import { renderToStaticMarkup } from 'react-dom/server'
import { MemoryRouter } from 'react-router-dom'
import { createServer } from 'vite'

const vite = await createServer({
  server: { middlewareMode: true, hmr: false },
  optimizeDeps: { noDiscovery: true },
})
try {
  const { routes, resources, formats, studyPlan } = await vite.ssrLoadModule('/src/guide/data.ts')
  const { Content } = await vite.ssrLoadModule('/src/guide/Reader.tsx')
  const read = (file) => readFileSync(file, 'utf8')
  const catalog = JSON.parse(read('public/library.json'))
  const bodies = JSON.parse(read('public/search.json'))
  const pages = catalog.flatMap((g) => g.items)
  const paths = new Set(pages.map((p) => p.path))
  const expected = readdirSync('../docs', { recursive: true })
    .filter((f) => /^(\d\d-|templates\/)/.test(f) && f.endsWith('.md') && !f.includes('/en/'))
    .map((f) => 'docs/' + f)
  assert.deepEqual([...paths].sort(), expected.sort(), 'Index should match all local learning materials')
  assert.equal(paths.size, pages.length)
  assert.equal(new Set(resources.map((r) => r.url)).size, resources.length)
  for (const format of formats) assert.ok(resources.some((r) => r.format === format))
  const guide = read('../docs/00-导读/FDE资源导航.md')
  assert.equal(resources.length, [...guide.matchAll(/^\| \[.+?\]\(https:/gm)].length)
  for (const [i, route] of routes.entries()) {
    const { docs } = studyPlan(i, [])
    assert.equal(docs.length, new Set(docs).size, route.name)
    assert.equal(studyPlan(i, docs).next, undefined)
    for (const path of docs) assert.ok(paths.has(path), path)
  }
  const issues = []
  let diagrams = 0,
    articles = 0
  for (const page of pages) {
    const { path, title } = page
    const raw = read('../' + path)
    assert.equal(read('public/' + path), raw, path)
    if (!path.includes('中文全集')) assert.ok(bodies[path], path)
    assert.ok(title && !title.includes('待补'), path)
    if (path.startsWith('docs/14-')) continue
    articles++
    const html = renderToStaticMarkup(
      createElement(MemoryRouter, {}, createElement(Content, { page, pages, raw })),
    )
    const count = html.split('<figure class="diagram">').length - 1
    diagrams += count
    if (count !== raw.split('```mermaid').length - 1) issues.push([path, 'diagram', count])
    for (const [, target] of html.matchAll(/(?:href|src)="([^"]+)"/g)) {
      const url = new URL(target, 'http://local/')
      if (url.hostname !== 'local' || target.startsWith('#')) continue
      const doc = url.searchParams.get('doc')
      if (doc && !paths.has(doc)) issues.push([path, 'missing page', doc])
      if (!doc && url.pathname !== '/' && !existsSync('public' + decodeURIComponent(url.pathname)))
        issues.push([path, 'missing attachment', target])
    }
  }
  assert.deepEqual(issues, [])
  console.log({ indexed: paths.size, articles, diagrams, paths: routes.length, resources: resources.length })
} finally {
  await vite.close()
}
