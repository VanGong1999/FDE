<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/action-types/scale-property-limits/
  原文标题: Documentation | Action types > Scale and property limits
  所属栏目: action-types
  抓取时间: 2026-12-02
-->
# 规模与属性限制

系统设有多项限制，以确保编辑后的对象类型能够快速处理编辑操作并更新面向用户的数据，而不会拖慢实时应用程序。提交的操作如果超出这些限制，将无法成功执行，并向用户显示错误消息。

## 配置限制

`Allow multiple values` 开关允许用户向参数传入一系列值。

| 限制 | 最大值 |
| --- | --- |
| 基本类型列表参数中的元素数量 | 10,000 |
| 对象引用列表参数中的元素数量 | 1,000 |
| 在提交条件中使用列表参数时的元素数量 | 1,000 |

## 编辑限制

| 限制 | 最大值 |
| --- | --- |
| 单次操作提交中可编辑的**对象类型**数量 | 50 |
| 单次操作提交中可编辑的**对象**数量 | 10,000 |
| 操作提交中对**对象**的每项单独编辑 | 32KB (OSv1), 3MB (OSv2) |

## 批处理调用限制

在一次批处理中，一个操作最多可调用 10,000 次。如果该操作由函数提供支持，且函数未配置为使用[批处理执行](/docs/foundry/action-types/function-actions-batched-execution/)]，此限制将降至 20 次。

在执行[编辑限制](#edit-limits)]时，批处理操作调用中所应用的编辑均被视为一个组，无论批处理中的哪个请求导致了这些编辑。

根据调用应用程序的不同，可能还会适用其他限制。

## 支持的属性类型

以下列出了受支持的单值属性类型和数组属性类型，其中部分类型仅受 Object Storage v2（OSv2）支持。

### 单值属性类型

| 属性类型 | 参数类型 | 支持情况 |
| --- | --- | --- |
| Attachment | Attachment | 支持 |
| Boolean | Boolean | 支持 |
| Byte | Integer | 支持 |
| Cipher text | String | 支持 |
| Date | Date | 支持 |
| Decimal | Decimal | 支持 |
| Double | Double | 支持 |
| Float | Double | 支持 |
| Geopoint | Geopoint | 支持 |
| Geoshape | Geoshape | 支持 |
| Geotemporal series reference | Geotemporal series reference | 支持（仅限 OSv2） |
| Integer | Integer | 支持 |
| Long | Long | 支持 |
| Mandatory control | - | 不支持作为属性或在操作中使用 |
| Media reference | Media reference | 支持（仅限 OSv2） |
| String | String | 支持 |
| Short | Integer | 支持 |
| Struct | Struct | 支持（仅限 OSv2） |
| Timestamp | Timestamp | 支持 |
| Time series reference | Time series reference | 支持（仅限 OSv2） |
| Vector | Double list | 支持（仅限 OSv2） |

### 数组属性类型

| 数组属性类型 | 列表参数类型 | 支持情况 |
| --- | --- | --- |
| Attachment | Attachment | 支持 |
| Boolean | Boolean | 支持 |
| Byte | Integer | 支持 |
| Cipher text | String | 支持 |
| Date | Date | 支持 |
| Decimal | Decimal | 支持 |
| Double | Double | 支持 |
| Float | Double | 支持 |
| Geopoint | Geopoint | 支持 |
| Geoshape | Geoshape | 支持 |
| Geotemporal series reference | Geotemporal series reference | 不支持 |
| Integer | Integer | 支持 |
| Long | Long | 支持 |
| Mandatory control | Mandatory control | 支持 |
| Media reference | - | 不支持在操作中使用 |
| String | String | 支持 |
| Short | Integer | 支持 |
| Struct | Struct | 支持（仅限 OSv2） |
| Timestamp | Timestamp | 支持 |
| Time series reference | - | 不支持作为属性或在操作中使用 |
| Vector | - | 不支持作为属性或在操作中使用 |

## 支持的属性

目前，操作无法用于编辑对象的**主键**。修改主键等同于先删除对象，再添加新对象；如果不想通过操作编辑主键，可以使用[规则](/docs/foundry/action-types/rules/#ontology-rules)]直接创建或删除对象。

## 通知接收者

在使用[副作用通知](/docs/foundry/action-types/notifications/)]时，单次操作最多可通知 500 个接收者。当通知内容显示为“来自函数”时，此限制将降至 50 个接收者。有关生成通知时需要考虑的其他限制，请参阅[通知接收者数量上限](/docs/foundry/action-types/notifications/#maximum-recipient-limits)]文档。
