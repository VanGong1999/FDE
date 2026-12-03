export function resolveDocPath(input: string | null | undefined, knownPaths: string[]): string | null {
  if (!input) return null

  const value = decodeURIComponent(input).replace(/^#\/?/, '').replace(/^\.?\//, '')
  if (!value) return null

  const direct = knownPaths.find((path) => path === value)
  if (direct) return direct
  if (value.startsWith('docs/') && value.endsWith('.md')) return value

  const filename = value.split('/').pop()
  if (!filename) return null

  const matches = knownPaths.filter((path) => path.split('/').pop() === filename)
  return matches.length === 1 ? matches[0] : null
}

export function resolveDocLink(currentDocPath: string, href: string): string | null {
  if (!href || /^(https?:|data:|mailto:|#)/i.test(href)) return null

  const value = decodeURIComponent(href)
  const candidate = value.startsWith('/')
    ? value.replace(/^\//, '')
    : joinPath(currentDocPath.split('/').slice(0, -1).join('/'), value)

  if (!candidate.endsWith('.md')) return null
  return candidate
}

function joinPath(...parts: string[]): string {
  const stack: string[] = []
  for (const part of parts.join('/').split('/')) {
    if (!part || part === '.') continue
    if (part === '..') {
      stack.pop()
      continue
    }
    stack.push(part)
  }
  return stack.join('/')
}
