# 应用 04 · 每天处理 20 万份理赔文档的提取流水线

索赔表到达，代码检查模型读取的内容，并将任何可疑的内容发送给人员。

[阅读案例](../../02-engineering/recipes/1-knowledge-systems/04-document-extraction-review/README.md)

## 运行与测试

在本章根目录下进入 `apps/04-document-extraction-review`，再执行以下命令。

Python 3.9 或更高版本。无需安装任何内容，也无需 API 密钥。

```bash
python3 app.py
```

```bash
python3 -m unittest -v
```

如需改用 Claude，请参阅 [接入真实模型](../README.md)。

## 七个步骤对应的代码

| 步骤 | 文件 | 它的作用 |
|---|---|---|
| 1. 需求澄清 | [step1_clarify.py](step1_clarify.py) | 关键领域、审核人员人数、截止日期 |
| 2. 量级估算 | [step2_numbers.py](step2_numbers.py) | 每通道成本、审阅者能力、逃逸错误 |
| 3. 数据与权限 | [step3_data.py](step3_data.py) | 带有源行、验证和基础的键入字段 |
| 4. 请求路径 | [step4_request_path.py](step4_request_path.py) | 提取、校准分数、审核队列、幂等写入 |
| 5. 效果评测 | [step5_evals.py](step5_evals.py) | 随机审核自动批准的记录，不会丢失任何内容 |
| 6. 故障模式 | [step6_failures.py](step6_failures.py) | 重新投递、死信、积压、激增 |
| 7. 上线计划 | [step7_rollout.py](step7_rollout.py) | 审核率从100%降至7%，仅针对审计证据 |

示例数据均为虚构，代码仅供教学使用。
