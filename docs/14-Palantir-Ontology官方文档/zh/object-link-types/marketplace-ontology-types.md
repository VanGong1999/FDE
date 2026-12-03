<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-link-types/marketplace-ontology-types/
  原文标题: Documentation | Object and link types > Add Ontology types to a Marketplace product
  所属栏目: object-link-types
  抓取时间: 2026-12-02
-->
# 将对象类型和链接类型添加到 Marketplace 产品

使用 [Foundry DevOps](/docs/foundry/devops/overview/)] 将您的对象类型和链接类型纳入 [Marketplace 产品](/docs/foundry/devops/core-concepts/#product)]，供其他用户安装和复用。[了解如何创建您的第一个产品。](/docs/foundry/foundry-devops/create-products/)]

## 不支持的功能

大多数[对象属性类型](/docs/foundry/object-link-types/properties-overview/)]都支持用于 Marketplace 产品，但以下功能尚不可用：

* [Cipher](/docs/foundry/cipher/overview/)]
* 地理时间
* 向量

对象本身无法通过 Marketplace 打包。这意味着，例如，由操作所做的对象编辑无法打包到 Marketplace 产品中。不过，可以对数据集和对象类型进行打包，以便在安装 Marketplace 产品后创建新对象。

Marketplace 产品支持[无底层数据源的对象类型](/docs/foundry/object-link-types/create-object-type/#create-an-object-type-without-a-backing-datasource)]。

如果您需要上述任何不受支持的功能，请联系 Palantir Support。

## 将对象类型添加到产品

要将对象类型添加到产品，请先[创建产品](/docs/foundry/foundry-devops/create-products/)]。[添加输出](/docs/foundry/foundry-devops/create-products/#add-outputs)]，然后选择 **添加本体实体** 选项。

随后，系统会提示您选择一个对象类型。选择对象类型后，您会看到与该对象类型相关联的链接对象类型的建议，您可以将这些对象类型添加到产品中。


## 将链接类型添加到产品

要将链接类型添加到产品，请先[创建产品](/docs/foundry/foundry-devops/create-products/)]，然后选择 **链接类型** 内容类型。

随后，系统会提示您选择一个链接类型，如下所示。


虽然您可以直接选择链接类型，但我们建议先添加对象类型，然后通过[信息面板](/docs/foundry/foundry-devops/create-products/#add-outputs)]选择相关链接，如下所示。


## 将共享属性添加到产品

要将共享属性类型添加到产品，请先[创建产品](/docs/foundry/foundry-devops/create-products/)]。然后，选择 **共享属性** 内容类型，如下所示。

随后，系统会提示您选择一个共享属性。


## 将接口类型添加到产品

要将接口类型添加到产品，请先[创建产品](/docs/foundry/foundry-devops/create-products/)]。然后，选择 **接口** 内容类型，如下所示。

随后，系统会提示您选择一个接口。
