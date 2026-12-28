import { useState } from 'react'
import type { ModelSettings } from './local-model'
export default function LocalModel({
  settings,
  set,
}: {
  settings: ModelSettings
  set: (s: ModelSettings) => void
}) {
  const [pair, type] = useState('')
  return (
    <details>
      <summary>本机模型与处理额度 · {settings.pair ? '已启用' : '可选'}</summary>
      <p>
        默认只使用浏览器分析。若已在本机启动离线
        Qwen3，输入终端显示的配对码即可启用。问题和可见证据只发往本机，页面关闭后需重新配对。
      </p>
      <code>cd web && uv run --offline --no-project --with mlx-lm python scripts/local-investigation.py</code>
      {settings.pair ? (
        <button onClick={() => set({ ...settings, pair: '', auto: false })}>停用本机推理</button>
      ) : (
        <>
          <input
            type="password"
            autoComplete="off"
            aria-label="本机配对码"
            value={pair}
            onChange={(e) => type(e.target.value)}
          />
          <button
            disabled={!pair.trim()}
            onClick={() => {
              set({ ...settings, pair: pair.trim() })
              type('')
            }}
          >
            启用本机推理
          </button>
        </>
      )}
      <label>
        <input
          type="checkbox"
          disabled={!settings.pair}
          checked={settings.auto}
          onChange={(e) => set({ ...settings, auto: e.target.checked })}
        />
        选区稳定 5 秒后自动生成导读
      </label>
      <p>进程内滚动 24 小时预算，按输入和最大输出预留，重启后重新计数。</p>
      {(['manual', 'background'] as const).map((mode) => (
        <fieldset key={mode}>
          <legend>{mode === 'manual' ? '手动提问' : '后台导读'}</legend>
          {(['tokens', 'daily', 'rpm'] as const).map((k) => (
            <label key={k}>
              {{ tokens: '单次输出 token', daily: '每日 token', rpm: '每分钟次数' }[k]}
              <input
                type="number"
                min={k === 'daily' ? 0 : k === 'rpm' ? 1 : 64}
                max={k === 'rpm' ? 10 : k === 'daily' ? 200000 : 800}
                value={settings.limits[mode][k]}
                onChange={(e) =>
                  set({
                    ...settings,
                    limits: {
                      ...settings.limits,
                      [mode]: { ...settings.limits[mode], [k]: Number(e.target.value) },
                    },
                  })
                }
              />
            </label>
          ))}
        </fieldset>
      ))}
    </details>
  )
}
