// Each entry describes a worked example or the information moving between stages.
export const flows: Record<string, string[]> = {
  'action-types': [
    '提交一次操作',
    '填写参数|选择任务和技师',
    '校验提交条件|检查是否可分配',
    '应用规则|更新任务链接',
  ],
  'action-types/action-log': [
    '操作日志的用途',
    '成功提交|指派维修技师',
    '记录决策|操作人、时间与参数',
    '分析日志|按技师统计指派次数',
  ],
  functions: ['函数示例', '输入|维护任务集合', '业务逻辑|筛选未完成的任务', '返回值|待办任务数量'],
  interfaces: [
    '通过接口统一查询',
    '对象类型|飞机、车辆',
    '实现共同接口|可维护资产',
    '按接口读取|资产编号、状态',
  ],
  'object-link-types/object-types-overview': [
    '从数据到实例',
    '数据集|设备清单',
    '对象类型|飞机',
    '对象实例|机号 032',
  ],
  'object-link-types/properties-overview': ['属性映射', '列名|aircraft_id', '属性|飞机编号', '属性值|032'],
  'object-link-types/link-types-overview': [
    '双向遍历同一条链接',
    '航班|JFK → SFO',
    '分配关系|指定飞机 ↔ 承运航班',
    '飞机|Boeing 737-123',
  ],
  'object-link-types/value-formatting': [
    '格式化前后',
    '原始值|weight 12 · value 100000',
    '显示规则|单位与紧凑货币格式',
    '显示值|12 kg · $100K',
  ],
  'ontology/derived-properties': [
    '查询时计算员工总数',
    '公司对象|Acme',
    '遍历雇佣链接|查到 3 名员工',
    '聚合计数|员工总数为 3',
  ],
  'ontology/overview-semantic-search': [
    '按含义检索',
    '查询文本|口罩',
    '嵌入模型|生成查询向量',
    '近邻搜索|匹配「面部遮挡物」',
  ],
  'ontology/ontology-augmented-generation': [
    '用本体补充回答依据',
    '提出问题|哪架飞机需要检修？',
    '检索对象|关联任务和飞机',
    '生成回答|根据检索结果作答',
  ],
  'object-indexing': [
    'OSv2 索引写入',
    '数据来源|数据源更新与操作编辑',
    'Object Data Funnel|编排索引写入',
    '对象数据库|提供可查询的对象',
  ],
  'object-edits': ['物化对象数据', '后备数据|原始记录', '对象状态|合并用户编辑', '物化数据集|供下游使用'],
  'object-explorer': [
    '探索对象集',
    '选择对象类型|飞机',
    '按属性过滤|机型为 A320',
    '沿链接探索|查看关联维护任务',
  ],
  'object-views': ['从单个对象查看详情', '选择对象|飞机 032', '对象视图|机型与运行状态', '关联对象|维护记录'],
  'foundry-rules': ['温度告警示例', '输入|传感器时间序列', '规则|温度超过阈值', '输出|生成告警'],
  machinery: [
    '流程分析示例',
    '事件记录|接单、派工、完成',
    '流程图|连接状态变化',
    '分析|定位等待时间过长的环节',
  ],
  map: ['在地图上呈现对象', '对象属性|机场坐标', '地图图层|按位置绘制机场', '样式|按航班量调整点大小'],
  vertex: ['图分析示例', '起点|出发机场', '遍历航线|查找中转机场', '终点|到达机场'],
  vulcan: ['查看工程模型', '工程数据|CAD 或点云', 'Vulcan|渲染三维场景', '交互|查看部件细节'],
  'ai-fde': [
    '对话式工作流示例',
    '描述目标|整理设备清单',
    '提供上下文|指定相关数据集',
    '核对结果|检查转换后的字段',
  ],
  v1: ['Object Storage v1', '数据集|数据更新', 'Phonograph|索引与查询集中处理', '应用|读取对象'],
  v2: [
    'Object Storage v2',
    '数据源与编辑|Funnel 编排索引',
    '对象数据库|存储索引结果',
    'OSS 查询服务|向应用返回对象',
  ],
  source: ['数据来源', '底层数据集|原始记录', '受限视图|按策略过滤', '对象类型|映射可见数据'],
  marking: ['底层标记的传播', '底层数据集|带有标记 A', '受限视图|视图中剥离 A', '物化数据集|仍须满足 A'],
  controls: ['强制控制叠加', '底层数据集|标记 A', '对象类型|配置标记 B', '物化数据集|同时要求 A 和 B'],
  add: [
    '添加后备数据源',
    '对象类型|打开数据源配置',
    '添加后备数据源|选择设备清单',
    '可映射的列|aircraft_id、model',
  ],
  column: ['从列创建属性', '数据源列|aircraft_id', '添加为新属性|推断类型', '属性元数据|检查 ID、名称与类型'],
  baseline: ['生成基线序列', '输入|原始时间序列', '滚动聚合|窗口为 1000 天', '新增序列|$baseline'],
  reduce: [
    '从位置列表提取街道名',
    'locations|多条位置记录',
    '属性归约器|取日期最近的位置',
    '结构体主字段|返回单个街道名',
  ],
  links: ['查看链接类型', '对象类型|Overview', '链接类型图|选择一条链接', '链接类型视图|概览与数据源'],
  timeout: [
    '覆盖指定版本的配置',
    'TypeScript 函数|选定函数版本',
    '配置覆盖|调整超时时间',
    '发布新版本|核对配置是否沿用',
  ],
  layout: [
    '管理员保存默认布局',
    '调整结果表|列与布局',
    'Set as default layout|设为默认布局',
    'For all users|应用于所有用户',
  ],
  property: ['属性元数据', '属性编辑器|选择对象类型', '属性列表|选择属性类型', '元数据|进入对应配置页'],
  hints: ['配置渲染提示', '属性编辑器|选中属性', '属性窗格|查找渲染提示', '勾选或取消|核对索引影响'],
  remove: [
    '暂存删除的入口',
    '对象类型侧边栏|右上角 ···',
    '删除|打开确认框',
    '核对删除范围|对象类型与关联链接类型',
  ],
  series: ['向地图添加属性或序列', '选择面板|找到属性或序列', '悬停|打开 ··· 菜单', '添加|在地图中显示'],
  reviewer: [
    '审核规则提案',
    '① 过滤列表|设置筛选条件',
    '② 对象列表|选择一项提案',
    '③ 提案审核器|批准或拒绝提案',
  ],
  resources: [
    '选择迁移资源',
    '对象类型|选择迁移范围',
    '关联资源|按需纳入链接或操作',
    '分配角色|指定用户组与角色',
  ],
  suggest: [
    '检查角色建议',
    '建议来源|管理员或数据源角色',
    '候选成员|核对用户和用户组',
    '确认范围|检查默认角色',
  ],
  roles: ['分配本体角色', '选择建议|查看资源与成员', '调整角色|按需修改默认角色', '确认迁移|检查影响并应用'],
  runways: ['限制中间步骤', '起点|机场', 'Runway|仅保留指定的 5 条跑道', '后续步骤|沿选定链接继续搜索'],
  flights: ['中转路线示例', '出发机场|SFO', '中转机场|符合筛选条件的航班', '到达机场|JFK'],
  parameter: [
    '按名称筛选示例',
    'Name 可选值|A、B、C',
    '选中 B|Name 等于 B',
    'Stock Series|仅显示名称为 B 的对象',
  ],
  keys: ['设置标识与展示字段', '属性编辑器|飞机', '主键|唯一的飞机编号', '标题键|用于显示的飞机名称'],
}

const placements: Record<string, [RegExp, string][]> = {
  'ontology-manager': [[/^从对象类型 .*见下图/, 'links']],
  'object-link-types/property-reducers': [[/^例如，在同时配置结构体/, 'reduce']],
  'object-link-types/edit-object-type': [[/^在对象类型视图侧边栏.*下图/, 'remove']],
  'object-link-types/edit-properties': [[/^选择属性类型即可编辑/, 'property']],
  'object-link-types/metadata-render-hints': [[/^您可以在属性编辑器.*下图/, 'hints']],
  'functions/manage-functions': [[/^例如，您可以为 TypeScript 函数配置超时/, 'timeout']],
  'foundry-rules/timeseries-concepts': [[/^Add Timeseries 面板以/, 'baseline']],
  'object-explorer/configure': [[/^属于 .*下图/, 'layout']],
  'object-explorer/search-objects': [[/^此搜索结果页面还包含/, 'results']],
  'action-types/action-reverts': [[/^成功回退后/, 'revert']],
  'map/layer-management': [[/^只要内容均为同一对象类型/, 'layers']],
  'map/visualize-objects': [[/^也可以从选择面板添加/, 'series']],
  'map/visualize-tracks': [[/^您还可以通过更改.*Latitude/, 'tracks']],
  'dynamic-scheduling/scheduling-suggestion-functions': [[/^在下图中，建议函数/, 'suggestion']],
  'dynamic-scheduling/scheduling-search-functions': [
    [/^下图展示了返回调度块/, 'blocks'],
    [/^下图展示了返回时间段/, 'intervals'],
    [/^执行搜索函数后/, 'matches'],
  ],
  'foundry-rules/workshop-application': [[/^提案审核器页面/, 'reviewer']],
  'ontology-manager/ontology-roles-migration': [
    [/^1\. .*下图展示了迁移向导/, 'resources'],
    [/^下图显示了迁移向导/, 'suggest'],
    [/^下图展示了如何在迁移/, 'roles'],
  ],
  'map/visualize-timeline': [
    [/^在 .*下图使用菱形/, 'shape'],
    [/^您还可以通过更改.*下图/, 'latitude'],
  ],
  'vertex/timeline': [[/^您也可以使用属性和度量.*下图/, 'year']],
  'object-link-types/conditional-formatting': [[/^\*\*条件格式/, 'format']],
  'dynamic-scheduling/scheduling-gantt-chart-widget': [[/^下图概述/, 'gantt']],
  'dynamic-scheduling/program-scheduling-overview': [[/^下图概述/, 'program']],
  'ontologies/oss-limitations': [[/^下图说明/, 'oss']],
  'action-types/parameters-filter': [[/^下图显示/, 'parameter']],
  'vertex/saved-search-around-v2': [
    [/^你还可以通过选择 .*交叉对象/, 'runways'],
    [/^结果包括从 San Francisco/, 'flights'],
  ],
  'ontology/core-concepts': [[/^下图展示/, 'model']],
  'object-backend': [
    [/^下图.*Phonograph/, 'v1'],
    [/^(下图|下面).*Object Storage v2/, 'v2'],
  ],
  'dynamic-scheduling/scheduling-ontology-primitives': [
    [/^下图展示/, 'simple'],
    [/^在上述双对象/, 'model'],
  ],
  'object-edits/materializations': [
    [/^下图展示了底层/, 'source'],
    [/^下图对此/, 'marking'],
    [/^下图展示了一个/, 'controls'],
  ],
  'object-link-types/create-object-type': [
    [/^\* 然后，选择如下图/, 'add'],
    [/^在屏幕左侧的数据源.*见下图/, 'column'],
    [/^现在，您已经创建/, 'keys'],
  ],
}

export function figureLocations(file: string, markdown: string) {
  const key = file
    .replace(/^zh\//, '')
    .replace(/\.md$/, '')
    .replace(/^([^/]+)\/(?:\1|overview|interface-overview)$/, '$1')
  const positions = new Map<number, string>()
  const rules = placements[key]
  const intro = ['ontology', 'dynamic-scheduling', 'ontology/why-ontology'].includes(key) ? 'model' : key
  markdown.split('\n').forEach((line, i) => {
    const match = rules?.find(([pattern]) => pattern.test(line))
    if (match) positions.set(i + 1, match[1])
    else if (!rules && !positions.size && (intro === 'model' || flows[intro]) && /^# /.test(line))
      positions.set(i + 1, intro)
  })
  return positions
}
