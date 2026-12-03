<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/ai-fde/overview/
  原文标题: Documentation | AI FDE > Overview
  所属栏目: ai-fde
  抓取时间: 2026-12-02
-->

# AI FDE

AI 前置部署工程师（AI FDE）是一个交互式智能体，可通过对话式命令为您操作 Foundry。AI FDE 会将自然语言请求转换为 Foundry 操作，让您能够执行数据转换、管理代码仓库、构建和维护本体等。您还可以向 AI FDE 提供来自 Foundry 的上下文，以促进相关操作并为其提供参考信息。

## 要求

AI FDE 要求在您的租户（Palantir 实例）中启用 [AIP（AI 平台）](/docs/foundry/aip/enable-aip-features/)]。此外，建议启用[全局分支](/docs/foundry/global-branching/overview/)]，以支持通过 AI FDE 编辑本体。请联系您的 Palantir 管理员，为您的租户（Palantir 实例）启用 AIP 和全局分支。

## AI FDE 的工作方式

当您用自然语言提出请求时，AI FDE 会执行以下步骤：

1. 分析您的意图和所提供的上下文。
2. 确定要执行的适当 Foundry 操作。
3. 通过原生工具支持执行所请求的操作。
4. 返回结合上下文的说明和文档。

所有操作均遵守用户现有的权限，包括应用和数据访问权限。您可以选择要使用的特定模型，以及提供给模型的工具和数据，确保 AI FDE 只能访问执行所请求操作所需的能力。

### 可自定义的工具

AI FDE 可以使用与用户在平台中可执行操作相匹配的工具，包括创建对象类型、编写转换和运行构建等。对于需要与开发工具、API 和真实环境中的基础设施可靠交互的生产系统而言，使用工具的能力至关重要。AI FDE 会显示用于在 Foundry 中执行操作的工具，并在[对话大纲](/docs/foundry/ai-fde/navigation/#chat-outline)中记录当前会话期间使用的所有提示词和工具。

### 上下文管理

AI FDE 让用户对模型可以访问的信息拥有完全的控制权和可见性。在初始状态下，AI FDE 仅加载最少量的上下文，为模型提供有关 Foundry 概念的一般知识，而不授予其访问用户数据的权限。这一基础配置确保系统在每次交互开始时都处于干净状态。这种受控的上下文方式可以防止无关信息削弱模型推理效果所导致的“上下文污染”；通过从受控的基础状态开始，AI FDE 能够对模型的能力和知识边界实施精确治理。

用户可以通过多种方式扩展上下文，包括拖放文件夹、数据集或文档来提供相关信息。[进一步了解上下文管理。](/docs/foundry/ai-fde/navigation/#manage-context)

### 闭环操作

AI FDE 采用*闭环*操作模式，由模型执行操作、观察结果，并根据反馈确定下一步操作。这形成了一个持续的反馈循环，将一次操作的输出作为后续决策的输入，从而支持复杂的多步骤工作流。

AI FDE 可以执行各种操作来验证自身的更改，包括但不限于：

* 运行转换预览，以验证转换代码。
* 运行函数预览，以验证函数行为。
* 在 Pipeline Builder 中运行[单元测试](/docs/foundry/pipeline-builder/dataexpectations-unit-tests/)，以验证数据管道逻辑。
* 查看持续集成（CI）检查，以验证在代码仓库中编写的代码。

## 能力

AI FDE 可以访问多种[模式和能力](/docs/foundry/ai-fde/modes-and-capabilities/)，从而执行广泛的操作。您可以在请求输入字段下方的**工具**菜单中，自定义可供 AI FDE 使用的工具。

AI FDE 能够根据自然语言描述执行多种任务，包括：

* **数据集成：**构建或修改数据管道（Python 转换或 [Pipeline Builder](/docs/foundry/pipeline-builder/overview/)）。
* **数据连接：**创建、管理和调试 [数据连接](/docs/foundry/data-connection/core-concepts/) 数据源、出口策略及其他能力。
* **本体编辑：**创建或更新构成您本体的对象、链接和操作。
* **函数编辑：**在 [AIP 逻辑](/docs/foundry/logic/overview/)、TypeScript 或 Python 中编写 Foundry 函数，并使用 [AIP Evals](/docs/foundry/aip-evals/overview/) 对其进行测试。
* **探索：**以只读方式进行调查；在进行更改前了解您的平台中已有的内容。创建 [Workflow Lineage](/docs/foundry/workflow-lineage/refactor-and-understand-workflows/) 图，以了解和管理现有资源。
* **治理：**审核权限、访问控制、标记和数据保护。
* **OSDK React：**构建使用本体 SDK（OSDK）连接 Foundry 数据的 React 应用程序或自定义小部件。
* **平台问答：**询问有关 Foundry 工作原理的一般性问题。

默认情况下，AI FDE 会对所有工作流使用分支化。AI FDE 将在全局分支提案或代码仓库拉取请求中提出更改，以供审核。

## 模型支持

要供 AI FDE 使用，必须为您的租户（Palantir 实例）启用相应模型。AI FDE 一等支持 Anthropic、OpenAI、Google 和 xAI 模型，同时支持原生工具 API。

***

注意：AIP 功能的可用性可能随时变更，并且可能因客户而异。
