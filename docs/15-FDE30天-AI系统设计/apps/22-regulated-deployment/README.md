# 应用 22 · 根据医患对话安全起草就诊记录

模型从笔录中起草一份就诊记录，代码会丢弃没有人说过的任何内容，记录系统会拒绝该记录，除非治疗临床医生签署了确切的文本。

[阅读案例](../../02-engineering/recipes/4-evals-and-safety/22-regulated-deployment/README.md)

## 运行与测试

在本章根目录下进入 `apps/22-regulated-deployment`，再执行以下命令。

Python 3.9 或更高版本。无需安装任何内容，也无需 API 密钥。

```bash
python3 app.py
```

```bash
python3 -m unittest -v
```

如需改用 Claude，请参阅 [接入真实模型](../README.md)。只发送虚构的访问。

## 七个步骤对应的代码

| 步骤 | 文件 | 它的作用 |
|---|---|---|
| 1. 需求澄清 | [step1_clarify.py](step1_clarify.py) | 谁签署，什么可能留下，什么版本一号不会做 |
| 2. 量级估算 | [step2_numbers.py](step2_numbers.py) | 负载、GPU 成本、节省的分钟数和盈亏平衡编辑率 |
| 3. 数据与权限 | [step3_data.py](step3_data.py) | 保留、删除、无文本的一次性写入审核日志 |
| 4. 请求路径 | [step4_request_path.py](step4_request_path.py) | 与证据相关的草案、事实核查、签名写入记录 |
| 5. 效果评测 | [step5_evals.py](step5_evals.py) | 植入陷阱、无符号写入、出口和日志泄漏测试、编辑率 |
| 6. 故障模式 | [step6_failures.py](step6_failures.py) | 模型已关闭，重试上传 |
| 7. 上线计划 | [step7_rollout.py](step7_rollout.py) | 带三个签核、关闭开关的先导门 |

网络边界、签名密钥和记录系统在内存中进行模拟。事实核查是文字和数字的匹配，比临床简单得多。所有数据都是编造的。这是一个教学应用，而不是生产代码。
