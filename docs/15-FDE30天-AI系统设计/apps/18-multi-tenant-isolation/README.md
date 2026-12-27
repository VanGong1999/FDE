# 应用 18 · 为 1 万家客户提供数据隔离的 SaaS AI 功能

一种助手，其中租户仅来自签名Token，搜索句柄可以看到一个分区，并且在提示之前再次检查每个检索到的块。

[阅读案例](../../02-engineering/recipes/3-serving-and-cost/18-multi-tenant-isolation/README.md)

## 运行与测试

在本章根目录下进入 `apps/18-multi-tenant-isolation`，再执行以下命令。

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
| 1. 需求澄清 | [step1_clarify.py](step1_clarify.py) | 什么算作租户数据，从未列出 |
| 2. 量级估算 | [step2_numbers.py](step2_numbers.py) | 一次检查和两次检查的预期泄漏 |
| 3. 数据与权限 | [step3_data.py](step3_data.py) | 签名Token、冻结租户上下文、范围搜索 |
| 4. 请求路径 | [step4_request_path.py](step4_request_path.py) | 速率限制、租户密钥缓存、租户检查、寻呼和关闭 |
| 5. 效果评测 | [step5_evals.py](step5_evals.py) | 金丝雀租户互相探测，门为零 |
| 6. 故障模式 | [step6_failures.py](step6_failures.py) | 签名作业、公平摄取、通过删除密钥下线 |
| 7. 上线计划 | [step7_rollout.py](step7_rollout.py) | 按租户、每租户和全局交换机划分的阶段 |

步骤6中的加密是一个展示想法的玩具，而不是复制的东西。所有数据都是编造的。这是一个教学应用，而不是生产代码。
