# FDE 知识库前端

站点使用 React、Vite 和 React Router。文章来自仓库的 Markdown，未登录读者的进度、字号、主题、收藏和阅读记录只保存在本浏览器。

## 本地运行

在 `web/` 目录使用 Node.js 22.13+ 和 npm。

```bash
npm ci
npm run dev
```

启动或构建时，`generate-graph.mjs` 用 `_sidebar.md` 提供栏目名和标题别名，再从文档生成图谱。`library.mjs` 递归扫描编号目录与模板，生成完整目录与正文搜索索引，略过本体论英文副本。合并版保留入口，全文只索引独立文章。正文索引在读者勾选「搜索正文」时才下载。阅读时间按每分钟约 480 个字符估算。

`prepare-content.mjs` 把 `docs/`、`pictures/` 复制到静态目录。更新文档后重启开发服务或运行 `npm run generate && npm run prepare-content`。

## 内容维护

- 编辑 [资源导航](../docs/00-导读/FDE资源导航.md) 的三张表即可更新网页资源。保持列顺序，视频应指向具体节目，热门文章需给出原帖和统计日期。
- 转岗路线在 [data.ts](src/guide/data.ts) 中定义，修改时同时核对产出、文档路径和对应练习。
- 站内链接支持 `?doc=docs/01-角色认知/什么是FDE.md` 和旧版 `#/docs/…md`。学习路径、资源、目录分别为 `?view=plan`、`?view=resources`、`?view=library`。
- 新文档使用相对链接。Mermaid 采用严格模式按需渲染，长图可放大，遇到渲染失败可查看原始定义。

## 知识图谱

| 工程设计 | FDE 实现 |
| --- | --- |
| [图谱浏览与逐层展开](https://mem.nowledge.co/docs/knowledge-graph) | 分区与概念总览，文章的一跳和两跳邻居，邻居视图最多 65 个节点，全图和社群可显示完整成员。节点和关系也可通过文本列表操作。 |
| [Ontology 类型与实体](https://mem.nowledge.co/docs/ontology) | 文档按用途分类，概念词典和别名由仓库维护。标题或小节命中时生成概念关系，保留命中文本。 |
| [Memory Links](https://mem.nowledge.co/docs/concepts/memory-links) | Markdown 明确引用保留来源行号，手工审核的建议先读和实践关系存放在 `scripts/connections.mjs`。读者可为两篇文章添加个人连线及理由。 |
| [Graph Analysis](https://mem.nowledge.co/docs/api/graph/analysis/get) | 构建时对非目录文章间的正文引用运行 Louvain，按社群内连接度为社群选取代表文章。 |
| [Graph Search](https://mem.nowledge.co/docs/api/graph/search/get) 与 [Shortest Path](https://mem.nowledge.co/docs/api/graph/shortest-path/get) | 浏览器端按标题、别名和路径匹配。按可选方向计算最少跳数，逐跳展示关系并高亮。分区收录边不参与路径计算。 |
| [Library](https://mem.nowledge.co/docs/library) 与 [Knowledge evolution](https://mem.nowledge.co/docs/concepts/evolves) | 正文导航可直接定位图谱节点，详情支持回到原文，并通过 GitHub 文件历史追溯修订。 |
| [Graph Intelligence 会话上下文](https://mem.nowledge.co/docs/api/agent/graph-intelligence/message/post) 与 [数据可携带性](https://mem.nowledge.co/docs/data-portability) | URL 保存节点、视角和筛选，可在本地保存浏览入口。JSON 导出记录当时可见数据及证据，可供分析脚本或工具消费。 |

图谱构建由 `scripts/connections.mjs` 负责，新增文档随正常构建收录。Palantir 引用能匹配仓库内的译文时，边指向译文。列表中的「涉及概念」属于词典规则匹配，关系证据会显示命中的标题；「引用」来自 Markdown 链接。系统沿用 GitHub Pages 的静态发布模式，结构分析在构建时完成，路径查询和个人连线在读者浏览器中执行。

### 免费离线调查

- 从知识目录选择主题或概念，或从正文进入图谱。核心视图优先显示结晶和高连接度节点。全图启用 3D 投影，拖动旋转，节点高度取决于可见连接度。计算社群会根据当前启用的关系重新运行 Louvain，排除分区收录边。彩色社群按钮选中画布上的对应成员。时间轴使用当前文件路径首次出现在 Git 历史中的日期，保留当前文档及关系，不还原旧版本正文。
- Cmd/Ctrl 点击、多选按钮或套索可批量选择。调查面板使用浏览器内的关键词匹配、图遍历、PageRank、跨社群统计和带来源的摘录。路径分析仅遍历画布内关系，详情面板的查找路径可跨画布。个人关系名可使用“替代、补充、佐证、反驳”记录演化。分歧依据显式标注，不自动判断论点真假。
- 调查按轮次保存问题、选择、节点和关系标识、筛选、回答与高亮步骤。JSON 可分享，可能包含个人内容。新会话附带压缩的可见节点、关系、分区颜色和路径快照，旧版会话依赖原库标识。导出会带上当时可见的个人关系和文档摘录，请核对后分享。导入的草稿作为文本展示。个人笔记、会话与成果保存在当前浏览器的 localStorage，清除站点数据会删除记录。确认保存后可从知识目录编辑，或通过全站搜索和图谱定位。结晶要求至少三个按原文 URL 或文档路径去重的非目录来源。
- Pages 默认不启动模型。网站没有付费接口和托管推理。主题导读由维护者在本机用已缓存的 Qwen3-8B-4bit 生成，每个社群最多使用六份代表文档。默认自由提问使用本地检索与规则分析。可选本机模式能补充生成式回答。构建时验证来源归属和正文 SHA-256，过期导读会被隐藏。

在已缓存 MLX 模型与 Python 依赖的 Mac 上更新导读，检查生成结果后提交 `scripts/community-notes.json`。普通构建和 CI 无需模型。

```bash
npm run generate
HF_HUB_OFFLINE=1 uv run --offline --no-project --with mlx-lm python scripts/summarize-local.py
npm run generate
```

### 可选的本机问答

静态导读无需启动任何进程。如需在自己的 Mac 上进行实时问答，在 web 目录运行以下命令，需要已有的 MLX 和本机 Qwen3-8B-4bit 缓存。也可设置环境变量 `FDE_QWEN_SIZE=1.7B` 使用较小模型。

```bash
uv run --offline --no-project --with mlx-lm python scripts/local-investigation.py
```

在调查对话的“本机模型与处理额度”中输入本次启动的临时配对码。仅接受网站和本地开发页向 `127.0.0.1:18761` 发起的配对请求。请勿公开端口或分享配对码。浏览器若限制本地网络连接，可使用本地预览页。关闭终端进程即可停止推理。

- 手动提问与后台导读分别限制单次生成量、滚动 24 小时 token 和每分钟请求数，额度按进程计数。后台导读需单独勾选，只在调查面板打开且有选区时触发。
- 模型只接收问题、主题、可见图谱分析和最多十条证据摘录。缺少有效编号的回复会回退到原始分析，编号有效也需要人工核对事实。草稿仍须手动保存。
- 图谱中的“概念共现”以文档共同提及为依据。主题内的共现限制在当前社群，日期表示这些文档的入库时间。详情中可核对共同来源和跨主题引用。

## 发布前验证

```bash
npm run lint
GITHUB_PAGES=true npm run build
npm run verify
GITHUB_PAGES=true npm run preview
```

打开终端打印的 `/FDE/` 地址，检查手机导航、搜索、收藏、路径切换和图表放大。自动检查会比对源文件与静态副本、校验学习路径、渲染普通文章与本体论译文、检查站内附件和资源表。外部链接内容与图表视觉效果需要单独检查。

### 溯源层

普通浏览只加载文档关系。打开“溯源层”可按原始记录（Trace）、知识单元（Unit）、结晶（Crystal）选择画布节点。提交节点可打开对应版本的正文，调查轮次能回到原会话。正文摘录来自当前文件，时间筛选不会把摘录替换为旧版本文本。

此站按 FDE 的资料结构实现七类语义节点，包括来源、记忆、实体、社群、会话、消息和修订。十一类关系覆盖收录、引用、提及、先修、示例、个人连线、共现、演化、派生、社群归属和会话归属。导出视图保留业务分类，并以 `semanticType` 和 `form` 标明语义类型及知识形式。这是本站的数据模型，不保证与 Nowledge Mem 的内部数据库格式互通。

### 深搜、复核与知识包

- 图谱搜索默认匹配标题、别名和路径。打开“深搜”才会在 Web Worker 中读取站点全文索引，多关键词取交集。直接命中排在前面，强匹配的图谱邻居作为补充，结果标注文档摘录和匹配原因。每次最多显示 60 条，索引加载失败会保留快速检索。排序在本地运行，无需模型。
- “知识体检”比较保存时的来源与当前资料库。复核使用当前 Git 提交或本地内容标识，不改原始摘录。编辑成果会清除原有复核状态。标题或正文在统一大小写、全半角和空白后相同会提示，仍可手动保存。独立文档指当前库中未直接连接其他非目录正文的文档。
- “导出视图”提供完整 JSON 和 [OKF 0.2](https://github.com/GoogleCloudPlatform/knowledge-catalog/blob/main/okf/SPEC.md) 压缩包。知识包可限定到选区，默认排除个人内容。解压后打开根目录 index.md。文档导出摘录与 Git 链接，来源齐全且已复核的个人成果标为 stable，其他成果标为 draft。回放只导出当轮快照内容。JSON 仍包含可见的个人数据。
- 设计参考 [Giving a Memory System Reflexes](https://nowledge-labs.ai/blog/reflexes-for-memory)、[Building memory systems for AI agents](https://nowledge-labs.ai/blog/building-memory-systems-for-ai-agents) 和 [Nowledge Mem 的 OKF 导出](https://nowledge-labs.ai/blog/open-knowledge-format)。

“独立文档”可展开查看最多三条建议连线。候选按共同概念和标题、摘录中的词汇排序，稀有词和标题重合权重较高。没有足够线索时保留空结果。只有点击“核对连线”、确认理由并保存后，关系才写入当前浏览器。
