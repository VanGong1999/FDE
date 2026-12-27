# 应用 13 · 为 40 个团队和 3 家模型供应商设计统一 LLM 网关

团队使用自己的密钥调用一个端点；网关保存提供者密钥，限制每个团队，当提供者失败时回退并记录每个团队的支出。

[阅读案例](../../02-engineering/recipes/3-serving-and-cost/13-llm-gateway/README.md)

## 运行与测试

在本章根目录下进入 `apps/13-llm-gateway`，再执行以下命令。

Python 3.9 或更高版本。无需安装任何内容，也无需 API 密钥。

```bash
python3 app.py
```

```bash
python3 -m unittest -v
```

要让假提供商与Claude而不是离线替身应答，请参阅 [接入真实模型](../README.md)。

## 七个步骤对应的代码

| 步骤 | 文件 | 它的作用 |
|---|---|---|
| 1. 需求澄清 | [step1_clarify.py](step1_clarify.py) | 用户和网关绝不能执行的操作 |
| 2. 量级估算 | [step2_numbers.py](step2_numbers.py) | 每分钟Token数、成本、停机时间预算 |
| 3. 数据与权限 | [step3_data.py](step3_data.py) | 虚拟钥匙、提供商钥匙、路线、价格 |
| 4. 请求路径 | [step4_request_path.py](step4_request_path.py) | 密钥检查、Token桶、断路器回退、计量 |
| 5. 效果评测 | [step5_evals.py](step5_evals.py) | 植入秘密、团队隔离、提供商中断演习 |
| 6. 故障模式 | [step6_failures.py](step6_failures.py) | 编辑注销请求路径，错误配置被拒绝 |
| 7. 上线计划 | [step7_rollout.py](step7_rollout.py) | 迁移波、仅观察限制、释放门 |

示例数据均为虚构，代码仅供教学使用。
