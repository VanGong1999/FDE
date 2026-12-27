# 应用 09 · 核对发票与采购订单的智能体

每张供应商发票都按照自己的工作流程运行：每一步都会被保存，每笔付款都带有一个密钥，因此崩溃或丢失回复永远不会发送两次资金。

[阅读案例](../../02-engineering/recipes/2-agents/09-durable-agent-workflows/README.md)

## 运行与测试

在本章根目录下进入 `apps/09-durable-agent-workflows`，再执行以下命令。

Python 3.9 或更高版本。无需安装任何内容，也无需 API 密钥。

```bash
python3 app.py
```

```bash
python3 -m unittest -v
```

要让 Claude 提出结果而不是离线替身，请参阅 [接入真实模型](../README.md)。

## 七个步骤对应的代码

| 步骤 | 文件 | 它的作用 |
|---|---|---|
| 1. 需求澄清 | [step1_clarify.py](step1_clarify.py) | 什么是逃跑，什么是绝对不能发生的 |
| 2. 量级估算 | [step2_numbers.py](step2_numbers.py) | 每晚失败的步骤、盲目重试的成本 |
| 3. 数据与权限 | [step3_data.py](step3_data.py) | 虚假金融系统、运行日志、幂等密钥 |
| 4. 请求路径 | [step4_request_path.py](step4_request_path.py) | 可恢复的步骤、重试、通过代码检查的模型提案、以固定顺序写入 |
| 5. 效果评测 | [step5_evals.py](step5_evals.py) | 在每个步骤边界崩溃并计算重复写入 |
| 6. 故障模式 | [step6_failures.py](step6_failures.py) | 支付平台瘫痪，付款被永久拒绝 |
| 7. 上线计划 | [step7_rollout.py](step7_rollout.py) | 先影子，后付款 |

示例数据均为虚构，代码仅供教学使用。
