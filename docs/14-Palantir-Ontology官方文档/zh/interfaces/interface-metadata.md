<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/interfaces/interface-metadata/
  原文标题: Documentation | Interfaces > Metadata reference
  所属栏目: interfaces
  抓取时间: 2026-12-02
-->
# 元数据参考

在本体中，接口通过以下元数据表示：

* **RID：** 为 Palantir 中每个资源自动生成的唯一标识符。整个平台各处的错误消息都会引用接口的 RID。
* **图标：** 用作视觉标识符的图片和颜色，用户在应用中查看此接口时会显示出来。接口的图标周围带有虚线，以便在视觉上与对象类型图标区分。例如，可以使用带虚线边框的建筑图标来表示 `Facility` 接口。
* **显示名称：** 任何在用户应用中访问此接口的人都会看到的名称。例如，`Facility` 接口的显示名称可以是“设施”。
* **描述：** 任何人都可以在用户应用中阅读的接口说明文字。例如，`Facility` 接口的描述可以是“用于表示航空公司设施的抽象对象类型接口”。
* **API 名称：** 在代码中以编程方式引用接口时使用的名称。例如，`Facility` 接口的 API 名称可以是 `facility`。
* **状态：** 向用户和本体构建者表明接口在开发流程中所处阶段的信号。它可以是 `active`、`experimental`、`example` 或 `deprecated`。默认情况下，`Facility` 接口将具有 `experimental` 状态。详细了解[状态](/docs/foundry/object-link-types/metadata-statuses/)。
* **可搜索：** 指定接口是否可搜索的布尔值。可搜索接口允许用户一次性加载或搜索该接口的所有对象。可搜索接口最多支持 90 个实现该接口的对象类型，而不可搜索接口最多支持 5,000 个。默认情况下，`Facility` 接口将可搜索。详细了解[接口可搜索性](/docs/foundry/interfaces/interface-overview/#interface-searchability)。
