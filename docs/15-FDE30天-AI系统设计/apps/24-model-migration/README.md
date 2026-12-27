# 应用 24 · 将 300 条提示词和 200 万用户迁移到新模型

路由器将每个提示固定到提示版本和过时的模型快照。新模型悄悄地将其 JSON 包装在代码块中；重放捕获它，立即修复通过，并且可以用一个标志回滚金丝雀。

[阅读案例](../../02-engineering/recipes/4-evals-and-safety/24-model-migration/README.md)

## 运行与测试

在本章根目录下进入 `apps/24-model-migration`，再执行以下命令。

Python 3.9 或更高版本。无需安装任何内容，也无需 API 密钥。

```bash
python3 app.py
```

```bash
python3 -m unittest -v
```

如需改用 Claude，请参阅 [接入真实模型](../README.md)。然后“旧”和“新”都调用相同的真实模型，因此植入的差异仅显示在离线状态。

## 七个步骤对应的代码

| 步骤 | 文件 | 它的作用 |
|---|---|---|
| 1. 需求澄清 | [step1_clarify.py](step1_clarify.py) | 截止日期和完成的意义 |
| 2. 量级估算 | [step2_numbers.py](step2_numbers.py) | 每次通话的实际费用以及适合该日期的计划 |
| 3. 数据与权限 | [step3_data.py](step3_data.py) | 提示注册、输出合约、回放案例 |
| 4. 请求路径 | [step4_request_path.py](step4_request_path.py) | 钉表、粘性金丝雀、影子运行、回滚 |
| 5. 效果评测 | [step5_evals.py](step5_evals.py) | 代码检查，裁判模型交换双方，根据提示做出判决 |
| 6. 故障模式 | [step6_failures.py](step6_failures.py) | 下游解析器、别名检查、后期回退 |
| 7. 上线计划 | [step7_rollout.py](step7_rollout.py) | 金丝雀步骤和自动回滚触发器 |

四个虚构的提示相当于三百个提示。所有数据都是编造的。这是一个教学应用，而不是生产代码。
