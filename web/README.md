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
- 调查按轮次保存问题、选择、节点和关系标识、筛选、回答与高亮步骤。JSON 可分享，可能包含个人内容。回放依赖当前库仍有相应节点和边，导入的草稿作为文本展示。个人笔记、会话与成果保存在当前浏览器的 localStorage，清除站点数据会删除记录。确认保存后可从知识目录编辑，或通过全站搜索和图谱定位。结晶要求至少三个按原文 URL 或文档路径去重的非目录来源。
- Pages 端没有付费模型接口、密钥、托管推理或后台模型调用。主题导读由维护者在本机用已缓存的 Qwen3-8B-4bit 生成，每个社群最多使用六份代表文档。自由提问使用本地检索与规则分析，无法像在线生成模型一样回答任意问题。构建时验证来源归属和正文 SHA-256，过期导读会被隐藏。

在已缓存 MLX 模型与 Python 依赖的 Mac 上更新导读，检查生成结果后提交 `scripts/community-notes.json`。普通构建和 CI 无需模型。

```bash
npm run generate
HF_HUB_OFFLINE=1 uv run --offline --no-project --with mlx-lm python scripts/summarize-local.py
npm run generate
```

## 发布前验证

```bash
npm run lint
GITHUB_PAGES=true npm run build
npm run verify
GITHUB_PAGES=true npm run preview
```

打开终端打印的 `/FDE/` 地址，检查手机导航、搜索、收藏、路径切换和图表放大。自动检查会比对源文件与静态副本、校验学习路径、渲染普通文章与本体论译文、检查站内附件和资源表。外部链接内容与图表视觉效果需要单独检查。
