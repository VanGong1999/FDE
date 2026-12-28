import type { Turn } from './research'

const defaults = {
  manual: { tokens: 400, daily: 32000, rpm: 4 },
  background: { tokens: 200, daily: 8000, rpm: 1 },
}
export type ModelSettings = { pair: string; auto: boolean; limits: typeof defaults }
export const initialModel: ModelSettings = { pair: '', auto: false, limits: defaults }

export async function synthesize(settings: ModelSettings, turn: Turn, automatic: boolean) {
  const mode = automatic ? 'background' : 'manual'
  const evidence = turn.sources
    .slice(0, 10)
    .map((n, i) => ({ number: i + 1, name: n.name, excerpt: n.abstract?.slice(0, 320) }))
  if (!evidence.length) throw Error('缺少可引用来源')
  const response = await fetch('http://127.0.0.1:18761/ask', {
    method: 'POST',
    credentials: 'omit',
    referrerPolicy: 'no-referrer',
    redirect: 'error',
    signal: AbortSignal.timeout(120000),
    headers: { 'Content-Type': 'application/json', 'X-FDE-Pair': settings.pair },
    body: JSON.stringify({
      mode,
      ...settings.limits[mode],
      context: {
        question: turn.question,
        topic: turn.frame.anchor,
        graph: turn.answer.slice(0, 1400),
        evidence,
      },
    }),
  })
  const { text, model } = await response.json()
  if (!response.ok) throw Error(text)
  const refs = Array.from(String(text).matchAll(/\[(\d+)\]/g), (m) => Number(m[1]))
  if (!refs.length || refs.some((i) => i < 1 || i > evidence.length))
    throw Error('本机回答缺少有效引用，已保留原始证据')
  turn.model = model
  if (turn.draft) turn.draft.body = text + '\n\n' + turn.draft.body
  else turn.answer = text + '\n\n图谱依据\n' + turn.answer
}
