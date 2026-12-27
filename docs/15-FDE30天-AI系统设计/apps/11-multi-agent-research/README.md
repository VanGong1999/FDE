# 应用 11 · 20 分钟内写出带引文简报的研究助手

六名读者在时间预算下研究一家目标公司，摘要中只保留与存储来源中的确切报价进行核对的句子。

[阅读案例](../../02-engineering/recipes/2-agents/11-multi-agent-research/README.md)

## 运行与测试

在本章根目录下进入 `apps/11-multi-agent-research`，再执行以下命令。

Python 3.9 或更高版本。无需安装任何内容，也无需 API 密钥。

```bash
python3 app.py
```

```bash
python3 -m unittest -v
```

要使用 Claude 来读取、写入和检查，而不是离线替身，请参阅 [接入真实模型](../README.md)。

## 七个步骤对应的代码

| 步骤 | 文件 | 它的作用 |
|---|---|---|
| 1. 需求澄清 | [step1_clarify.py](step1_clarify.py) | “引用”是什么意思以及截止日期时会发生什么 |
| 2. 量级估算 | [step2_numbers.py](step2_numbers.py) | 读取时间、Token账单、分摊付款时 |
| 3. 数据与权限 | [step3_data.py](step3_data.py) | 存储的来源和调查结果带有准确的引用，由交易围墙 |
| 4. 请求路径 | [step4_request_path.py](step4_request_path.py) | 有预算的读者、闭门作者、引文检查员 |
| 5. 效果评测 | [step5_evals.py](step5_evals.py) | 零虚假引文、人为错误、发现关键事实 |
| 6. 故障模式 | [step6_failures.py](step6_failures.py) | 限速堆积，错误的公司 |
| 7. 上线计划 | [step7_rollout.py](step7_rollout.py) | 回测、公开来源、然后数据室 |

六个读取器使用模拟时钟依次运行，而不是作为真正的并行进程。

示例数据均为虚构，代码仅供教学使用。
