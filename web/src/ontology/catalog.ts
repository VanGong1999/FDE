import index from '../../../docs/14-Palantir-Ontology官方文档/README.md?raw'

export const root = 'docs/14-Palantir-Ontology官方文档/'
export const home = 'README.md'
export const collection = 'Palantir-Foundry-Ontology-中文全集.md'
export const glossary = 'GLOSSARY.md'
export const notes = index.split('## 栏目导航')[0].split('## 目录结构')[1]
export const groups = index
  .split(/^### /m)
  .slice(1)
  .map((section) => {
    const name = section.split(/\s*\/|（\d+ 页）/)[0].trim()
    const pages = Array.from(
      section.matchAll(/^\| \d+ \| \[(.*?)\]\((zh\/[^)]+\.md)\) \| \[EN\]\(([^)]+)\)/gm),
      ([, title, file, url]) => ({ name, title: (title || '条件格式').replace(/\\/g, ''), file, url }),
    )
    return { name, pages }
  })
export const pages = groups.flatMap((group) => group.pages)
export const byUrl = new Map(pages.map((page) => [page.url, page.file]))
export const hrefFor = (file: string) => '?doc=' + encodeURIComponent(root + file)

export function prepareText(raw: string) {
  // Keep code examples intact when converting Foundry callouts to GFM quotes.
  const normalized = raw
    .split(/(^```[^\n]*\n[\s\S]*?^```[ \t]*$)/gm)
    .map((part, i) =>
      i % 2
        ? part
        : part
            .replace(/(\]\((?:\/docs\/|#)[^\n)]*\))\]/g, '$1')
            // CommonMark needs whitespace after emphasized punctuation before a Chinese character.
            .replace(/\*\*([^*\n]+?)\*\*/g, (pair: string, inner: string, offset: number, source: string) => {
              const after = source[offset + pair.length]
              const before = source[offset - 1]
              const text = inner.trim()
              if (!text) return pair
              const left = /^[\p{P}\p{S}]/u.test(text) && before && /\p{Script=Han}/u.test(before)
              const right = /[\p{P}\p{S}]$/u.test(text) && after && /\p{Script=Han}/u.test(after)
              return (left ? '\u2009' : '') + '**' + text + '**' + (right ? '\u2009' : '')
            })
            .replace(/<br\s*\/?>/gi, '  \n'),
    )
    .join('')
  return normalized.replace(
    /^([ \t]*):::callout\{theme="(\w+)"(?: title="(.*?)")?\}[ \t]*\n([\s\S]*?)^\1:::[ \t]*$/gm,
    (_, indent: string, theme: string, title: string, body: string) => {
      const labels: Record<string, string> = {
        warning: '注意',
        danger: '警告',
        success: '建议',
        neutral: '提示',
      }
      const lines = [
        '<!--' + theme + '-->',
        '',
        '**' + (title || labels[theme] || '提示') + '**',
        '',
        ...body.trimEnd().split('\n'),
      ]
      return (
        '\n' +
        lines
          .map((line) => indent + '> ' + (line.startsWith(indent) ? line.slice(indent.length) : line))
          .join('\n') +
        '\n'
      )
    },
  )
}

export function indexCollection(raw: string) {
  const result = new Map<string, string>()
  for (const section of raw.split(/^## 📄 /m)) {
    const url = section.match(/^\*原文：(.*)\*$/m)?.[1]
    const key = url && byUrl.get(url)
    if (key) result.set(key, section.toLowerCase())
  }
  return result
}
