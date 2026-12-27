# 应用 20 · 如何证实助手上周表现变差并找出原因

对两周的虚构流量进行跟踪和评分。该应用会找到一种变得更糟的问题，列出随之更改的版本，并一次回滚一个版本以找出原因。

[阅读案例](../../02-engineering/recipes/4-evals-and-safety/20-llm-observability/README.md)

## 运行与测试

在本章根目录下进入 `apps/20-llm-observability`，再执行以下命令。

Python 3.9 或更高版本。无需安装任何内容，也无需 API 密钥。

```bash
python3 app.py
```

```bash
python3 -m unittest -v
```

如需改用 Claude，请参阅 [接入真实模型](../README.md)。只有单个演示判断调用使用该模型；批量模拟保持离线状态。

## 七个步骤对应的代码

| 步骤 | 文件 | 它的作用 |
|---|---|---|
| 1. 需求澄清 | [step1_clarify.py](step1_clarify.py) | “更糟”意味着什么以及仍然需要问什么 |
| 2. 量级估算 | [step2_numbers.py](step2_numbers.py) | 样本量看下降，判断成本，分层配额 |
| 3. 数据与权限 | [step3_data.py](step3_data.py) | 版本清单、修订、在跟踪 ID 上连接的表 |
| 4. 请求路径 | [step4_request_path.py](step4_request_path.py) | 非阻塞导出、采样、评分 |
| 5. 效果评测 | [step5_evals.py](step5_evals.py) | 警报必须捕获并归因的植入回归 |
| 6. 故障模式 | [step6_failures.py](step6_failures.py) | 每切片警报、固定问题组合、一次一个回滚 |
| 7. 上线计划 | [step7_rollout.py](step7_rollout.py) | 舞台门和评分而不存储文本 |

示例数据均为虚构，代码仅供教学使用。
