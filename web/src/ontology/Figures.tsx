import { flows } from './diagrams'
import { useState } from 'react'
import { ArrowRight, Plane, Wrench, UserRound, Database, Workflow, Box, ArrowUpRight } from 'lucide-react'
import { hrefFor } from './catalog'

export function Blueprint() {
  return (
    <svg className="blueprint" viewBox="0 0 300 180" fill="none" aria-hidden="true">
      <defs>
        <g id="onto-cube" stroke="currentColor" strokeLinejoin="round">
          <path d="M-28 0 0 15 28 0 28 32 0 47 -28 32Z" fill="currentColor" fillOpacity=".27" />
          <path d="M0 15 28 0V32L0 47Z" fill="currentColor" fillOpacity=".47" />
          <path d="M-28 0 0-15 28 0 0 15Z" fill="white" />
          <path d="M-19 0 0-10 19 0 0 10Z" fill="currentColor" fillOpacity=".18" stroke="none" />
        </g>
      </defs>
      <g stroke="#9dcacb" strokeWidth=".65">
        {Array.from({ length: 11 }, (_, i) => (
          <path key={i} d={`M${12 + i * 14} ${95 + i * 7.5}l140-75 M${12 + i * 14} ${95 - i * 7.5}l140 75`} />
        ))}
      </g>
      <path stroke="#258c87" strokeWidth="1.8" d="M67 100 151 55 235 100 151 145Z" />
      <path stroke="#258c87" strokeDasharray="3 3" d="M67 100H235M151 55V145" />
      <use href="#onto-cube" x="151" y="25" color="#108c82" />
      <use href="#onto-cube" x="67" y="60" color="#4e83bf" />
      <use href="#onto-cube" x="235" y="60" color="#4e83bf" />
      <use href="#onto-cube" x="151" y="99" color="#108c82" />
      {[
        ['109', '77'],
        ['193', '77'],
        ['109', '123'],
        ['193', '123'],
      ].map(([cx, cy]) => (
        <circle key={cx + cy} cx={cx} cy={cy} r="3.5" fill="#fff" stroke="#11867d" strokeWidth="2" />
      ))}
    </svg>
  )
}

const objects = [
  {
    icon: Plane,
    type: '飞机',
    id: 'A320 · 032',
    label: '对象与属性',
    text: '机型是 A320，机号是 032。两项属性描述的是同一架飞机。',
    link: 'object-link-types/object-types-overview',
  },
  {
    icon: Wrench,
    type: '维护任务',
    id: '液压系统检查',
    label: '链接与操作',
    text: '任务通过链接关联飞机和技师。提交「指派技师」操作后，任务与技师之间的链接随之更新。',
    link: 'action-types/overview',
  },
  {
    icon: UserRound,
    type: '维修技师',
    id: '林晓 · T017',
    label: '反向查询',
    text: '从技师林晓出发，沿分配关系可以找到她负责的维护任务，再沿任务链接查到对应飞机。',
    link: 'object-link-types/link-types-overview',
  },
]

export function Model({ simple = false }: { simple?: boolean }) {
  const [selected, select] = useState(simple ? 0 : 1)
  const current = objects[selected]
  return (
    <figure className="model">
      <figcaption>
        飞机维护调度 <span>选择对象查看关系</span>
      </figcaption>
      <div className="entities">
        {objects.slice(0, simple ? 2 : 3).map(({ icon: Icon, type, id }, i) => (
          <div key={type} className="entity">
            {i > 0 && <span className="edge">{i === 1 ? '维护对象' : '指派给'}</span>}
            <button aria-pressed={selected === i} onClick={() => select(i)}>
              <Icon size={23} />
              <strong>{type}</strong>
              <small>{id}</small>
            </button>
          </div>
        ))}
      </div>
      <div className="explain" aria-live="polite">
        <a href={hrefFor('zh/' + current.link + '.md')}>
          {current.label} <ArrowUpRight size={15} />
        </a>
        {simple && selected === 1 ? '任务记录开始和结束时间，通过资源链接指定需要维护的飞机。' : current.text}
      </div>
    </figure>
  )
}

export function Figure({ name }: { name: string }) {
  if (name === 'model' || name === 'simple') return <Model simple={name === 'simple'} />
  if (schedules[name]) return <Schedule name={name} />
  if (name === 'tracks' || name === 'layers') return <GeoFigure layers={name === 'layers'} />
  if (name === 'revert')
    return (
      <figure className="model">
        <figcaption>
          操作回退<span>通知示意</span>
        </figcaption>
        <div className="sample decision">
          <span>
            ✓ 操作已提交<b>回退操作 →</b>
          </span>
          <span>
            确认后<b>✓ 操作已回退</b>
          </span>
        </div>
      </figure>
    )
  if (name === 'results')
    return (
      <figure className="model">
        <figcaption>
          对象浏览器<span>搜索结果布局示意</span>
        </figcaption>
        <div className="sample results">
          <b>A　搜索栏</b>
          <p>B　全部　 C　对象　 D　对象类型　 E　工件</p>
          <div>
            F　侧边栏
            <br />① 所有结果
            <br />
            对象类型筛选器
            <br />
            工件
          </div>
          <div>
            匹配结果
            <br />
            按类别显示
          </div>
        </div>
      </figure>
    )
  if (['shape', 'latitude', 'year'].includes(name)) {
    const year = name === 'year'
    const values = year ? ['2022', '2023', '2024', '2025'] : ['12° N', '24° N', '36° N', '48° N']
    return (
      <figure className="model">
        <figcaption>
          {year ? '按年份着色' : name === 'shape' ? '航班事件' : '按抵达纬度着色'}
          <span>时间轴示例</span>
        </figcaption>
        <div className="sample timeline">
          {values.map((value, i) => (
            <div key={value}>
              {year ? value : ['08:00', '10:00', '12:00', '14:00'][i]}
              <span
                style={{
                  background: name === 'shape' ? '#168575' : ['#585cc2', '#0879b2', '#11956c', '#da8322'][i],
                }}
              />
              {name === 'shape' ? 'F0' + (i + 1) : year ? '事件 ' + (i + 1) : value}
            </div>
          ))}
        </div>
      </figure>
    )
  }
  if (name === 'format')
    return (
      <figure className="model">
        <figcaption>
          JFK 机场的飞机<span>条件格式示例</span>
        </figcaption>
        <div className="sample">
          <table>
            <thead>
              <tr>
                <th>机号</th>
                <th>type</th>
                <th>wifi</th>
              </tr>
            </thead>
            <tbody>
              {[
                ['Q-AAY', 'A320', false],
                ['Q-ABX', 'A321', true],
                ['Q-ACZ', 'A330', true],
              ].map(([id, type, wifi], i) => (
                <tr key={String(id)}>
                  <td>{id}</td>
                  <td>
                    <mark className={'type' + i}>{type}</mark>
                  </td>
                  <td>
                    <mark className={wifi ? 'yes' : 'no'}>{String(wifi)}</mark>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </figure>
    )
  if (name === 'program' || name === 'gantt')
    return (
      <figure className="model">
        <figcaption>
          {name === 'program' ? '项目任务依赖' : '资源排程'}
          <span>甘特图示例</span>
        </figcaption>
        <div className={'sample gantt ' + name}>
          <span>时间</span>
          {['08', '09', '10', '11', '12', '13'].map((h) => (
            <span key={h}>{h}</span>
          ))}
          {(name === 'program' ? ['准备', '检修', '验收'] : ['飞机 01', '飞机 02', '飞机 03']).map(
            (label, i) => (
              <div className="gantt-row" key={label}>
                <span>{label}</span>
                <b style={{ gridColumn: 2 + i * (name === 'program' ? 2 : 1) + ' / span 2' }}>
                  {['入场', '检修', '试飞'][i]}
                </b>
              </div>
            ),
          )}
        </div>
      </figure>
    )
  if (name === 'oss')
    return (
      <figure className="model">
        <figcaption>
          OSS 执行策略<span>默认阈值示意</span>
        </figcaption>
        <div className="sample decision">
          <strong>Search Around 或派生属性计算超过 10 万个对象，或单步加载超过 25 页？</strong>
          <span>
            否 ↓<b>可在内存中执行</b>
          </span>
          <span>
            是 ↓<b>切换至 Spark</b>
          </span>
        </div>
      </figure>
    )
  const [title, ...steps] = flows[name]
  return (
    <figure className="model">
      <figcaption>
        {title}
        <span>示意图</span>
      </figcaption>
      <div className="flow">
        {steps.map((step, i) => {
          const [label, detail] = step.split('|')
          const Icon = [Database, Workflow, Box][i]
          return (
            <div key={label}>
              {i > 0 && <ArrowRight className="connector" size={18} />}
              <Icon size={20} />
              <strong>{label}</strong>
              <small>{detail}</small>
            </div>
          )
        })}
      </div>
    </figure>
  )
}

const schedules: Record<string, string[]> = {
  suggestion: ['Susan 的位置偏好', 'Garden City', 'Sandbar', '首选位置', '非首选位置'],
  blocks: ['返回调度块', '飞机 01', '飞机 02', '检查 A', '检查 B'],
  intervals: ['返回时间段', '时段 A', '时段 B', '08 – 10', '10 – 12'],
  matches: ['搜索组 · 结果概览', '飞机 01', '飞机 02', '匹配 1', '匹配 2'],
}

function Schedule({ name }: { name: string }) {
  const [title, first, second, left, right] = schedules[name]
  return (
    <figure className="model">
      <figcaption>
        {title}
        <span>调度示例</span>
      </figcaption>
      <div className={'sample slots ' + name}>
        <span>时间</span>
        {['08', '09', '10', '11'].map((hour) => (
          <span key={hour}>{hour}</span>
        ))}
        <span>{first}</span>
        <b>{left}</b>
        <span>{second}</span>
        <b>{right}</b>
      </div>
    </figure>
  )
}

function GeoFigure({ layers }: { layers: boolean }) {
  return (
    <figure className="model">
      <figcaption>
        {layers ? '同一对象类型分层展示' : '沿轨迹按纬度着色'}
        <span>地图示意</span>
      </figcaption>
      <svg
        viewBox="0 0 340 110"
        role="img"
        aria-label={layers ? '两组机场以不同颜色显示' : '从低纬到高纬的轨迹点由紫色逐渐过渡到黄色'}
      >
        <path
          d="M0 64L100 32 133 34 220 0M102 0L127 58 182 110M100 110L183 63 340 42M250 110L212 42 275 0"
          fill="none"
          stroke="#d4e0e7"
          strokeWidth="3"
        />
        {!layers && (
          <path
            d="M35 85 78 65 122 75 167 48 201 55 254 28 307 22"
            fill="none"
            stroke="#7895a4"
            strokeDasharray="3 2"
          />
        )}
        {[
          [35, 85],
          [78, 65],
          [122, 75],
          [167, 48],
          [201, 55],
          [254, 28],
          [307, 22],
        ].map(([x, y], i) => (
          <circle
            key={x}
            cx={x}
            cy={y}
            r="5"
            stroke="white"
            fill={
              layers
                ? i < 3
                  ? '#116fa5'
                  : '#088775'
                : ['#7645bc', '#3d83ba', '#3167ab', '#109a87', '#1585a3', '#9dba12', '#e3a222'][i]
            }
          />
        ))}
      </svg>
      <div className="explain">
        {layers ? '蓝色为图层 A 的机场，绿色为移入图层 B 的机场。' : '低纬度（紫） → 高纬度（黄）'}
      </div>
    </figure>
  )
}
