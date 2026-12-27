# 应用 15 · 800 毫秒内响应的诊所电话智能体

轮班经理逐条流式传输回复，当呼叫者插话时停止，如果没有口头同意，则不会预订任何内容。

[阅读案例](../../02-engineering/recipes/3-serving-and-cost/15-voice-agent-latency/README.md)

## 运行与测试

在本章根目录下进入 `apps/15-voice-agent-latency`，再执行以下命令。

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
| 1. 需求澄清 | [step1_clarify.py](step1_clarify.py) | 延迟目标和以代码形式编写的紧急规则 |
| 2. 量级估算 | [step2_numbers.py](step2_numbers.py) | 顺序延迟预算与流式传输、负载、每次调用成本 |
| 3. 数据与权限 | [step3_data.py](step3_data.py) | 用于报价的插槽缓存、用于写入的记录系统、身份检查 |
| 4. 请求路径 | [step4_request_path.py](step4_request_path.py) | 轮次管理器：轮次结束、条款流、插入、确认预订 |
| 5. 效果评测 | [step5_evals.py](step5_evals.py) | 登机口为零：错过紧急情况、未经确认的预订、提前披露 |
| 6. 故障模式 | [step6_failures.py](step6_failures.py) | 慢模型、慢工具、无法理解的调用者 |
| 7. 上线计划 | [step7_rollout.py](step7_rollout.py) | 下班后优先、登机口、每个诊所的开关 |

没有音频：语音是文本，时间是假设的。所有数据都是编造的。这是一个教学应用，而不是生产代码。
