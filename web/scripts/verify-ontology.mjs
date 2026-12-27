import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import { createElement } from 'react'
import { renderToStaticMarkup } from 'react-dom/server'
import { createServer } from 'vite'

const vite = await createServer({
  server: { middlewareMode: true, hmr: false },
  optimizeDeps: { noDiscovery: true },
})
try {
  const { Document } = await vite.ssrLoadModule('/src/ontology/Reader.tsx')
  const { root, collection, pages, groups, indexCollection, prepareText } =
    await vite.ssrLoadModule('/src/ontology/catalog.ts')
  const { figureLocations } = await vite.ssrLoadModule('/src/ontology/diagrams.ts')
  const read = (file) => readFileSync('../' + root + file, 'utf8')
  const source = JSON.parse(read('zh/_index.json'))
  const bodies = indexCollection(read(collection))
  assert.deepEqual(
    pages.map((p) => [p.file, p.url]).sort(),
    source.map((p) => ['zh/' + p.file, p.url]).sort(),
  )
  assert.equal(bodies.size, pages.length)
  let illustrated = 0,
    figures = 0,
    callouts = 0
  for (const { file, title } of pages) {
    assert.ok(title && bodies.has(file), file)
    const raw = read(file)
    const html = renderToStaticMarkup(createElement(Document, { file, raw }))
    assert.match(html, /<h1>/, file)
    assert.doesNotMatch(html, /:::callout|本文件为 Palantir 官方文档的中文翻译/, file)
    const count = html.split('<figure').length - 1
    assert.equal(count, figureLocations(file, prepareText(raw)).size, file)
    if (/下图(?!形)/.test(raw)) assert.ok(count > 0, file)
    if (count) illustrated++
    figures += count
    callouts += html.split('<blockquote data-theme').length - 1
  }
  assert.equal(callouts, read(collection).split(':::callout').length - 1)
  console.log({ groups: groups.length, pages: pages.length, illustrated, figures, callouts })
} finally {
  await vite.close()
}
