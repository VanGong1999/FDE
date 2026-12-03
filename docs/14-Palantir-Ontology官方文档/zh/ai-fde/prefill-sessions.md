<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/ai-fde/prefill-sessions/
  原文标题: Documentation | AI FDE > Pre-fill sessions with URL parameters
  所属栏目: ai-fde
  抓取时间: 2026-12-02
-->
# 使用 URL 参数预填会话

你可以在新建会话中预先加载提示词和 [Artificial Intelligence Platform (AIP) 技能](/docs/foundry/ai-fde/aip-skills/)，并链接至 AI FDE（AI 前置部署工程师）。使用预填链接可以与其他用户共享可重复使用的起点，也可以从文档、Workshop（低代码应用构建器）模块或其他应用启动 AI FDE。

## 构建预填链接

预填链接由 `/workspace/ai-fde/prefill` 路径以及下列 URL 参数中的任意组合构成。所有参数均为可选参数。用户打开链接时，AI FDE 会使用所提供的上下文创建新会话。

* **`prompt`：** 预填会话的第一条消息。
* **`skillRid`：** 向会话上下文中添加 AIP 技能，例如 `ri.aip-skill.main.skill...`。重复使用此参数可添加多个技能。
* **`autoStart`：** 当 `true` 时，AI FDE 会在页面加载后立即开始工作，无需等待用户发送消息。默认值为 `false`，允许用户在开始前查看和编辑预填的上下文。除非同时设置 `prompt` 或 `skillRid`，否则此参数不起作用。

值必须进行 URL 编码。例如，提示词中的空格必须编码为 `%20`。

## 示例

### 从 Workshop 模块移交任务

你可以在 Workshop 模块中添加一个按钮，使用该模块自身的资源标识符链接至 AI FDE。这样，用户便可以请求修改当前查看的模块，而 AI FDE 会立即开始处理该请求：

```plaintext
/workspace/ai-fde/prefill?prompt=Add+a+filter+on+order+status+to+the+orders+table+in+the+Workshop+module+ri.workshop.main.module.abc123&autoStart=true
```

:::callout{theme="success"}
将较长且可重复使用的说明放入 AIP 技能中，并通过 `skillRid` 引用该技能，然后使用 `prompt` 提供与具体请求相关的信息。相比嵌入链接中的长提示词，技能更易于维护，因为你可以一次更新技能，而无需修改每个使用该技能的链接。你可以直接使用 Workshop 变量（如所选对象或用户的文本输入）构建 `prompt` 值，使每个链接都能反映当前上下文。
:::

### 分享带技能的提示词模板

你可以预填一份结构化请求，供用户填写后再发送，并为其附加技能。这有助于确保结果符合团队标准：

```plaintext
/workspace/ai-fde/prefill?skillRid=ri.aip-skill.main.skill.abc123&prompt=Build+a+pipeline+that+ingests+[source]+into+the+[object+type]+object+type
```

### 新团队成员入门

你可以链接到一个会话，引导新团队成员了解某个项目，而不自动启动会话。这使用户能够先调整提示词：

```plaintext
/workspace/ai-fde/prefill?skillRid=ri.aip-skill.main.skill.abc123&prompt=Give+me+an+overview+of+this+project%27s+pipelines+and+ontology
```

:::callout{theme="neutral"}
使用 `autoStart=true` 启动的会话与任何其他会话遵循相同的[工具审批](/docs/foundry/ai-fde/navigation/#tool-configuration)]设置，因此在工具进行更改前，仍会要求用户进行审批。
:::
