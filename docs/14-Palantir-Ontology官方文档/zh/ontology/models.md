<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/ontology/models/
  原文标题: Documentation | Ontology building > Models in the Ontology
  所属栏目: ontology
  抓取时间: 2026-12-02
-->
# 本体中的模型

组织正希望利用人工智能（AI）和机器学习（ML）来加速决策并改善决策质量。然而，将 AI/ML 投入实际运行的现实情况十分复杂，典型投资回报率很少能达到预期。

Foundry 提供了弥合这一差距所需的关键能力：可信的数据基础、用于根据组织目标评估和比较模型的工具，以及将模型部署到面向用户的运营工作流中的功能。本页重点介绍最后一步：将经过评估的模型部署到生产环境中。

## 端到端工作流

从高层次来看，要利用本体在 Foundry 中实现 AI/ML 的生产化并支持实时推理，需要完成以下端到端步骤：

1. 在 Foundry 中[创建模型](/docs/foundry/integrate-models/integrate-overview/)](url)。
2. 配置[直接模型部署](/docs/foundry/manage-models/create-a-model-deployment/)](url)。
3. [为模型发布一个简单的封装函数](/docs/foundry/model-integration/model-functions-guide/)](url)，并[选择性地从另一个函数调用该函数](/docs/foundry/functions/functions-on-models/)](url)，以编排围绕模型构建的复杂逻辑。
4. 在 [Workshop](/docs/foundry/workshop/functions-use/)](url)、[Vertex](/docs/foundry/vertex/overview/)](url) 和其他面向终端用户的应用程序中使用该函数进行实时推理。

本体对象也可以由数据集作为后端支持，这些数据集利用模型进行批处理推理——[了解如何在代码仓库中使用模型](/docs/foundry/model-integration/tutorial-train-code-repositories/)](url)。

## 优势

正如将数据集映射到本体概念能够为工作流开发和决策带来[优势](/docs/foundry/ontology/why-ontology/)](url)一样，将模型映射到本体也能带来多项优势：

* **可解释性**。由于所有建模结果都以现实世界概念（对象类型的属性）来定义，因此终端用户无需理解机器学习即可使用建模结果。用户只需与*预测*、*估算*或*分类*等简单概念进行交互。
* **规模经济**。建模工作不必成为为特定用例量身定制的独立项目，而可以随着时间推移相互借鉴。例如，为一个用例生成的预测可以立即用于后续用例，从而减少重复工作，并更快地为终端用户创造价值。
* **大规模连接性**。通过纳入 ML 模型，本体不仅会成为组织在数据方面的单一事实来源，也会成为组织在*逻辑*方面的单一事实来源。模型编码了组织对未来事物可能如何变化的预期。通过这种方式，本体将成为整个企业的“数字孪生”，从而能够以依靠大量分散建模工作永远无法实现的方式，模拟整个组织中的变化。
