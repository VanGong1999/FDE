import { bundle, type BundleRequest } from './okf'
self.onmessage = async ({ data }: MessageEvent<BundleRequest>) => {
  try {
    const bytes = await bundle(data)
    self.postMessage({ bytes })
  } catch (e) {
    self.postMessage({ error: (e as Error).message })
  }
}
