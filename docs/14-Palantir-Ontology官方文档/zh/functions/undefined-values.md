<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/functions/undefined-values/
  原文标题: Documentation | TypeScript v1 > Handle undefined values
  所属栏目: functions
  抓取时间: 2026-12-02
-->
# 处理未定义值

:::callout{theme="success"}
以下文档专门适用于 TypeScript v1 函数。如需更多[稳健的功能](/docs/foundry/functions/language-feature-support/#typescript-v1-vs-typescript-v2)，包括对本体 SDK 和可配置资源请求的支持，我们建议[迁移到 TypeScript v2](/docs/foundry/functions/typescript-v2-migration/)。
:::

下面是两种用于处理访问属性或链接时可能返回的 `undefined` 值的有用模式。

### 显式检查

```typescript
@Function()
public getFullName(employee: Employee): string {
    if (!(employee.firstName && employee.lastName)) {
        throw new UserFacingError("Cannot derive full name because either first or last name is undefined.");
    }
    return employee.firstName + " " + employee.lastName;
}
```

通过检查 `firstName` 和 `lastName` 两个字段均已定义，TypeScript 编译器便能确定最后一行带有 `return` 语句的代码可以正确编译。这种方式的优势在于类型检查更加显式；当存在 `undefined` 值时，你可以抛出更明确的错误，说明具体发生了什么问题。

### 非空断言运算符

你可以使用 TypeScript 的[非空断言运算符 ↗](https://www.typescriptlang.org/docs/handbook/release-notes/typescript-2-0.html#non-null-assertion-operator) (`!`) 来忽略 `undefined` 情况。

```typescript
@Function()
public getFullName(employee: Employee): string {
    return employee.firstName! + " " + employee.lastName!;
}
```

这种方法会直接覆盖 TypeScript 编译器的判断，并断言你所访问的字段均已定义。虽然这样可以编写更简洁的代码，但当其中某个字段实际为 `undefined` 时，可能会导致难以理解的错误。我们建议尽可能进行显式检查。
