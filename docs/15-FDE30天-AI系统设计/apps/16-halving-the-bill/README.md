# 应用 16 · 在不降低质量的前提下将每月 40 万美元的模型 API 费用减半

一个从缓存中处理重复问题的网关，首先尝试一个小模型，并在检查失败时升级，然后逐步节省成本。

[阅读案例](../../02-engineering/recipes/3-serving-and-cost/16-halving-the-bill/README.md)

## 运行与测试

在本章根目录下进入 `apps/16-halving-the-bill`，再执行以下命令。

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
| 1. 需求澄清 | [step1_clarify.py](step1_clarify.py) | 每个功能的节省目标和质量保证金 |
| 2. 量级估算 | [step2_numbers.py](step2_numbers.py) | 账单明细和每个杠杆的节省顺序 |
| 3. 数据与权限 | [step3_data.py](step3_data.py) | 稳定前缀提示布局、缓存密钥、使用日志 |
| 4. 请求路径 | [step4_request_path.py](step4_request_path.py) | 响应缓存、小模型、检查、升级 |
| 5. 效果评测 | [step5_evals.py](step5_evals.py) | 配对比较，缓存中的个人答案为零 |
| 6. 故障模式 | [step6_failures.py](step6_failures.py) | 前缀损坏、漂移警报、延迟批次项目 |
| 7. 上线计划 | [step7_rollout.py](step7_rollout.py) | 控制杆顺序、保留、按功能切换 |

在实时模式下，小路线和大路线都调用相同的模型；交换两个型号名称以进行比较。所有价格和数据均为虚构。这是一个教学应用，而不是生产代码。
