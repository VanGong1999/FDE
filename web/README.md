# FDE 知识库前端

站点使用 React、Vite 和 React Router。文章来自仓库的 Markdown，未登录读者的进度、字号、主题、收藏和阅读记录只保存在本浏览器。

## 本地运行

在 `web/` 目录使用 Node.js 22.13+ 和 npm。

```bash
npm ci
npm run dev
```

启动或构建时，`generate-graph.mjs` 根据 `_sidebar.md` 生成知识图谱和栏目统计。`library.mjs` 递归扫描编号目录与模板，生成完整目录与正文搜索索引，略过本体论英文副本。合并版保留入口，全文只索引独立文章。正文索引在读者勾选「搜索正文」时才下载。阅读时间按每分钟约 480 个字符估算。

`prepare-content.mjs` 把 `docs/`、`pictures/` 复制到静态目录。更新文档后重启开发服务或运行 `npm run generate && npm run prepare-content`。

## 内容维护

- 编辑 [资源导航](../docs/00-导读/FDE资源导航.md) 的三张表即可更新网页资源。保持列顺序，视频应指向具体节目，热门文章需给出原帖和统计日期。
- 转岗路线在 [data.ts](src/guide/data.ts) 中定义，修改时同时核对产出、文档路径和对应练习。
- 站内链接支持 `?doc=docs/01-角色认知/什么是FDE.md` 和旧版 `#/docs/…md`。学习路径、资源、目录分别为 `?view=plan`、`?view=resources`、`?view=library`。
- 新文档使用相对链接。Mermaid 采用严格模式按需渲染，长图可放大，遇到渲染失败可查看原始定义。

## 发布前验证

```bash
npm run lint
GITHUB_PAGES=true npm run build
npm run verify
GITHUB_PAGES=true npm run preview
```

打开终端打印的 `/FDE/` 地址，检查手机导航、搜索、收藏、路径切换和图表放大。自动检查会比对源文件与静态副本、校验学习路径、渲染普通文章与本体论译文、检查站内附件和资源表。外部链接内容与图表视觉效果需要单独检查。
