<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/action-types/function-actions-batched-execution/
  原文标题: Documentation | Function-backed actions > Batched execution
  所属栏目: action-types
  抓取时间: 2026-12-02
-->
# 批处理执行

当操作以批处理方式触发时，例如在 [Workshop 内联编辑](/docs/foundry/workshop-widgets/object-table/#inline-edits-cell-level-writeback) 或在 [Automate](/docs/foundry/automate/execution-settings/) 中，底层函数通常会按顺序针对每个请求调用一次，并且所有编辑都会在操作调用结束时以原子方式应用。

或者，为提高性能或解决编辑冲突，您可以将函数配置为在一次执行中接收整批操作调用。

要启用批处理执行，函数必须接收*一个输入参数*，其中包含*结构体列表*（也称为“映射”或“字典”）。随后，您就可以启用批处理执行，并按照通常向函数顶层输入传递数据的方式，将数据传入此结构体的各个字段。

使用批处理执行时：

* 单次操作调用将触发一次函数执行，列表输入参数中包含*单个条目*。
* 批处理操作调用将触发一次函数执行，列表输入参数中包含*多个条目*。

### 示例

对于由函数提供支持的操作，其签名如下：

```typescript
@OntologyEditFunction()
  public updateDestination(flight: Flight, destination: Airport): void {
    // update flight object
}
```

函数也可以改为接收“一批”请求，并在一次执行中处理所有请求：

```typescript
@OntologyEditFunction()
public updateDestinationBatch(batch: {flight: Flight, destination: Airport}[]): void {
    batch.forEach(({flight, destination}) => {
      // update flight object
    });
}
```

随后，在配置操作类型时，您就可以为此函数启用批处理执行：
