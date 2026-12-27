# 应用 14 · 开放权重模型每秒处理 2,000 个请求需要多少 GPU

根据Token确定队列大小，然后运行一个小型模拟：请求由所需的 GPU 内存接纳，整个队列立即显示“忙”。

[阅读案例](../../02-engineering/recipes/3-serving-and-cost/14-gpu-fleet-sizing/README.md)

## 运行与测试

在本章根目录下进入 `apps/14-gpu-fleet-sizing`，再执行以下命令。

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
| 1. 需求澄清 | [step1_clarify.py](step1_clarify.py) | 峰值负载、请求大小、延迟限制、满时会发生什么 |
| 2. 量级估算 | [step2_numbers.py](step2_numbers.py) | 三遍中的 GPU 数量、灵敏度、成本 |
| 3. 数据与权限 | [step3_data.py](step3_data.py) | 每个请求的 KV 缓存内存、计算限制或内存限制 |
| 4. 请求路径 | [step4_request_path.py](step4_request_path.py) | Token准入、负载最小的路由、繁忙回复、冷启动缓冲区 |
| 5. 效果评测 | [step5_evals.py](step5_evals.py) | 开环负载测试：零挂起请求、零交叉响应 |
| 6. 故障模式 | [step6_failures.py](step6_failures.py) | 区域丢失、GPU 故障、重试预算 |
| 7. 上线计划 | [step7_rollout.py](step7_rollout.py) | 阴影、5%、25%、100% 和回滚 |

不涉及 GPU：模型服务器是模拟的。所有数字都是编造的。这是一个教学应用，而不是生产代码。
