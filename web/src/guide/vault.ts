import { read, threadsKey, type Thread } from './research.ts'
import { unpack } from './snapshot.ts'

function database() {
  return new Promise<IDBDatabase>((resolve, reject) => {
    const r = indexedDB.open('fde-graph-v2', 1)
    r.onupgradeneeded = () => {
      r.result.createObjectStore('threads')
      r.result.createObjectStore('frames')
    }
    r.onerror = () => reject(r.error)
    r.onsuccess = () => resolve(r.result)
  })
}
async function transact<T>(mode: IDBTransactionMode, run: (tx: IDBTransaction) => () => T) {
  const db = await database()
  try {
    return await new Promise<T>((resolve, reject) => {
      const tx = db.transaction(['threads', 'frames'], mode)
      tx.onabort = () => reject(tx.error)
      const result = run(tx)
      tx.oncomplete = () => resolve(result())
    })
  } finally {
    db.close()
  }
}
export async function persist(list: Thread[]) {
  const frames = new Map<string, string>()
  const threads = await Promise.all(
    list.map(async (t) => ({
      ...t,
      turns: await Promise.all(
        t.turns.map(async (turn) => {
          const value = turn.frame.snapshot
          if (!value || value.startsWith('ref:')) return turn
          const bytes = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(value))
          const key = 'ref:' + btoa(String.fromCharCode(...new Uint8Array(bytes)))
          frames.set(key, value)
          return { ...turn, frame: { ...turn.frame, snapshot: key } }
        }),
      ),
    })),
  )
  await transact('readwrite', (tx) => {
    frames.forEach((value, key) => tx.objectStore('frames').put(value, key))
    for (const t of threads) tx.objectStore('threads').put(t, t.id)
    return () => true
  })
  return threads
}
export async function loadThreads() {
  const old = read<Thread>(threadsKey)
  if (old.length) {
    await persist(old)
    localStorage.removeItem(threadsKey)
  }
  return transact('readonly', (tx) => {
    const r = tx.objectStore('threads').getAll()
    return () =>
      (r.result as Thread[]).sort((a, b) =>
        b.turns.at(-1)!.frame.date.localeCompare(a.turns.at(-1)!.frame.date),
      )
  })
}
export async function frameValue(key: string): Promise<string> {
  if (!key.startsWith('ref:')) return key
  const result = await transact('readonly', (tx) => {
    const r = tx.objectStore('frames').get(key)
    return () => r.result
  })
  if (!result) throw Error('缺少快照')
  return result
}
export async function portable(threads: Thread[]) {
  const frames: string[] = []
  const unique = new Map<string, number>()
  const list = []
  for (const t of threads) {
    const turns = []
    for (const turn of t.turns) {
      const value = turn.frame.snapshot
      if (value && !unique.has(value)) unique.set(value, frames.push(await frameValue(value)) - 1)
      turns.push({ ...turn, frame: { ...turn.frame, snapshot: value ? '#' + unique.get(value) : undefined } })
    }
    list.push({ ...t, turns })
  }
  return { format: 'fde-v2', frames, threads: list }
}
export async function decode(text: string): Promise<Thread[]> {
  const data = JSON.parse(text)
  const threads: Thread[] = data.format === 'fde-v2' ? data.threads : [data]
  const checked = new Set<string>()
  for (const t of threads) {
    if (
      !t.id.startsWith('thread:') ||
      typeof t.title !== 'string' ||
      !Array.isArray(t.turns) ||
      !t.turns.length
    )
      throw Error()
    for (const turn of t.turns) {
      const f = turn.frame
      if (
        ![turn.answer, turn.question, f.url, f.anchor, f.date].every((s) => typeof s === 'string') ||
        !f.url.startsWith('?') ||
        new URLSearchParams(f.url).get('view') !== 'graph' ||
        !Array.isArray(turn.sources) ||
        !Array.isArray(turn.commands) ||
        ![f.ids, f.edges, f.selection, ...turn.commands.map((c) => c.ids)].every(
          (ids) => Array.isArray(ids) && ids.every((id) => typeof id === 'string'),
        )
      )
        throw Error()
      if (f.snapshot === undefined) continue
      if (data.format === 'fde-v2') {
        if (!/^#\d+$/.test(f.snapshot)) throw Error()
        f.snapshot = data.frames[Number(f.snapshot.slice(1))]
      }
      if (!f.snapshot || typeof f.snapshot !== 'string' || f.snapshot.startsWith('ref:')) throw Error()
      if (!checked.has(f.snapshot)) {
        await unpack(f.snapshot)
        checked.add(f.snapshot)
      }
    }
  }
  return threads
}
export function downloadJSON(data: unknown, name: string) {
  const url = URL.createObjectURL(new Blob([JSON.stringify(data)], { type: 'application/json' }))
  const a = document.createElement('a')
  a.href = url
  a.download = name
  a.click()
  setTimeout(() => URL.revokeObjectURL(url), 1500)
}
