import type { Artifact } from './research'
export const key = 'fde-artifacts-v1'
export function libraryFiles(): Artifact[] {
  try {
    return JSON.parse(localStorage.getItem(key) || '[]')
  } catch {
    return []
  }
}
