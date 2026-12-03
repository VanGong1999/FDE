import { resolveDocLink, resolveDocPath } from './docPath.ts'

function assertEqual(actual: unknown, expected: unknown) {
  if (actual !== expected) {
    throw new Error(`Expected ${String(expected)}, got ${String(actual)}`)
  }
}

const docs = [
  'docs/13-读懂Ontology系列/README.md',
  'docs/13-读懂Ontology系列/01-从数据中心走向决策中心.md',
]

assertEqual(
  resolveDocPath('./01-从数据中心走向决策中心.md', docs),
  'docs/13-读懂Ontology系列/01-从数据中心走向决策中心.md',
)

assertEqual(resolveDocPath('docs/13-读懂Ontology系列/README.md', docs), docs[0])
assertEqual(resolveDocPath('./missing.md', docs), null)
assertEqual(
  resolveDocLink('docs/14-Palantir-Ontology官方文档/README.md', 'zh/ontology/ontology.md'),
  'docs/14-Palantir-Ontology官方文档/zh/ontology/ontology.md',
)
assertEqual(
  resolveDocLink('docs/14-Palantir-Ontology官方文档/zh/ontology/ontology.md', '/docs/foundry/ontology/overview/'),
  null,
)
assertEqual(
  resolveDocPath('docs/14-Palantir-Ontology官方文档/zh/ontology/ontology.md', []),
  'docs/14-Palantir-Ontology官方文档/zh/ontology/ontology.md',
)

console.log('docPath tests passed')
