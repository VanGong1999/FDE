<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/functions/functions-on-objects/
  原文标题: Documentation | Functions on objects > Overview
  所属栏目: functions
  抓取时间: 2026-12-02
-->
# 对象上的函数（FOO）

Foundry 中的函数原生支持访问和修改本体中的对象与链接数据。在本体中定义对象类型和链接类型后，可以将这些类型导入函数存储库，从而自动生成代码绑定。这些代码绑定支持：

* 将对象类型和对象集类型作为[参数](/docs/foundry/functions/types-reference/#ontology-types)传入函数
* 按需搜索对象集
* 使用[本体编辑](/docs/foundry/functions/edits-overview/)修改对象

凭借这种对本体的原生支持，Foundry 中的函数远超越常用的功能即服务（FaaS）平台，原生支持数据存储、检索和修改，同时所有操作均受 Foundry 在数据安全性、数据血缘和透明度方面的保障。

“对象上的函数”（有时称为“FOO”）这一说法被宽泛地用于指通过参数或对象搜索读取对象数据的函数；但 Foundry 中并不存在一种有别于其他函数的正式“对象上的函数”概念。

## 按语言划分的对象 API

用于读取对象的 API 取决于函数所使用的编程语言：

* TypeScript v1 函数使用从 `@foundry/ontology-api` 包导出的 `Objects.search()` API 搜索对象。请参阅[对象集（TSv1）](/docs/foundry/functions/api-object-sets/)和[对象与链接（TSv1）](/docs/foundry/functions/api-objects-links/)]。
* TypeScript v2 函数通过[本体 SDK](/docs/foundry/ontology-sdk/overview/)客户端查询本体。请参阅 [TypeScript v2 函数入门](/docs/foundry/functions/typescript-v2-getting-started/)]，然后参阅 [TypeScript OSDK 参考文档](/docs/foundry/ontology-sdk/typescript-osdk/)]，了解完整的查询词汇集。
* Python 函数通过[本体 SDK](/docs/foundry/ontology-sdk/overview/)客户端查询本体。请参阅 [Python 中的对象函数](/docs/foundry/functions/python-functions-on-objects/)]，然后参阅 [Python OSDK 参考文档](/docs/foundry/ontology-sdk/python-osdk/)]。

如果尚未确定使用哪种语言，请参阅[按语言划分的功能支持](/docs/foundry/functions/language-feature-support/)]和 [TypeScript v1 与 TypeScript v2 对比](/docs/foundry/functions/language-feature-support/#typescript-v1-vs-typescript-v2)]。

[了解如何开始使用对象上的函数。](/docs/foundry/functions/foo-getting-started/)]
