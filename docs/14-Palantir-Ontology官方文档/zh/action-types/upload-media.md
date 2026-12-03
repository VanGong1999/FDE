<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/action-types/upload-media/
  原文标题: Documentation | Action types > Upload media
  所属栏目: action-types
  抓取时间: 2026-12-02
-->
# 上传媒体

操作支持通过操作表单或表格上传媒体文件。对于 Foundry 中的大多数用例，推荐将文件上传到媒体引用属性。

媒体引用属性（由 [媒体集](/docs/foundry/data-integration/media-sets/)）相较于附件属性具有多项优势：

* **可扩展性：** 支持数十亿个文件，并提供高效的存储和检索能力。
* **内置转换：** 支持多种媒体转换和大语言模型能力，且开箱即用。
* **高级预览：** 为受支持的格式提供内置渲染和丰富的预览功能。
* **格式支持：** 支持针对标准格式和专用格式（如 NITF、GeoTIFF 和 DICOM）定制的工作流。

用户可以通过文件选择器界面上传媒体文件；操作成功提交后，文件将持久保存到媒体集中。

:::callout{theme="warning"}
[格式转换](/docs/foundry/media-sets-advanced-formats/media-overview/#additional-input-formats)仅会在操作完成且媒体文件已上传到媒体集后发生。
:::

## 配置

有关配置媒体引用属性和设置媒体上传操作的详细说明，请参阅[配置媒体引用属性](/docs/foundry/object-link-types/base-types/#configure-media-reference-properties)和[上传媒体](/docs/foundry/media-sets-advanced-formats/upload-media/)。

## 权限

通过操作上传媒体的权限由[操作提交条件](/docs/foundry/action-types/submission-criteria/)管理。如果用户满足操作提交条件，则上传媒体时无需拥有底层媒体集上的任何权限。

:::callout{theme="warning"}
媒体集首次添加到对象类型或由操作类型引用时，将检查对该媒体集的编辑权限。将媒体集添加到您的本体后，会将访问控制权从媒体集委托给本体。这意味着，任何能够管理对象类型上操作的人，都可以控制谁能够向该媒体集上传媒体。
:::
