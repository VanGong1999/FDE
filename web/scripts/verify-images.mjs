import assert from 'node:assert/strict'
import { execFileSync } from 'node:child_process'
import { readFileSync } from 'node:fs'
import { fileURLToPath } from 'node:url'

const root = fileURLToPath(new URL('../../', import.meta.url))
const files = execFileSync('git', ['ls-files', '-z'], { cwd: root }).toString().split('\0').filter(Boolean)

const legacy = files.filter((file) => /\.(?:png|jpe?g|gif|bmp|tiff?|avif|apng|ico)$/i.test(file))
assert.deepEqual(legacy, [], 'Convert repository bitmap assets to WebP before committing.')

const images = files.filter((file) => /\.webp$/i.test(file))
for (const image of images) {
  const bytes = readFileSync(root + image)
  assert.equal(bytes.toString('ascii', 0, 4), 'RIFF', image)
  assert.equal(bytes.toString('ascii', 8, 12), 'WEBP', image)
  assert.equal(bytes.readUInt32LE(4) + 8, bytes.length, image)
}
console.log({ webpImages: images.length })
