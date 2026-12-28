#!/usr/bin/env node
import { buildLibrary } from './library.mjs'
import { readFile } from 'node:fs/promises'
import path from 'node:path'
import { fileURLToPath } from 'node:url'

const __dirname = path.dirname(fileURLToPath(import.meta.url))
const root = path.resolve(__dirname, '../..')
function slugify(input) {
  return input
    .trim()
    .toLowerCase()
    .replace(/[^\p{L}\p{N}]+/gu, '-')
    .replace(/^-+|-+$/g, '')
}

function parseSidebar(text) {
  const tracks = []
  let current = null

  for (const rawLine of text.split(/\r?\n/)) {
    const line = rawLine.trim()
    if (!line) continue

    const heading = line.match(/^\*\*(.+?)\*\*(.*)$/)
    if (heading) {
      let name = heading[1].trim()
      const suffix = heading[2].trim()
      // Keep short annotation like course series name, drop long parentheticals
      if (suffix && suffix.length < 24 && !suffix.startsWith('（') && !suffix.startsWith('(')) {
        name = `${name} ${suffix}`.trim()
      }
      if (name === '姊妹知识库' || name === '其他') {
        current = null
        continue
      }
      current = {
        id: `track:${slugify(name)}`,
        name,
        docs: [],
      }
      tracks.push(current)
      continue
    }

    const link = line.match(/^\*\s+\[(.+?)\]\((.+?)\)\s*$/)
    if (!link || !current) continue

    const title = link[1].trim()
    const href = link[2].trim()
    if (!href.startsWith('/docs/') || href.includes('?id=')) continue

    const docPath = href.replace(/^\//, '')
    current.docs.push({
      id: `doc:${docPath}`,
      title,
      path: docPath,
      trackId: current.id,
    })
  }

  return tracks.filter((t) => t.docs.length > 0)
}

async function main() {
  const text = await readFile(path.join(root, '_sidebar.md'), 'utf8')
  await buildLibrary(root, parseSidebar(text))
}

main().catch((error) => {
  console.error(error)
  process.exit(1)
})
