# 应用 08 · 连接智能体与 5,000 个内部服务的工具网关

代理搜索工具，网关以用户身份调用它：检查、确认是否写入、修剪和记录。

[阅读案例](../../02-engineering/recipes/2-agents/08-tool-gateway/README.md)

## 运行与测试

在本章根目录下进入 `apps/08-tool-gateway`，再执行以下命令。

Python 3.9 或更高版本。无需安装任何内容，也无需 API 密钥。

```bash
python3 app.py
```

```bash
python3 -m unittest -v
```

要让 Claude 选择工具而不是离线替身，请参阅 [接入真实模型](../README.md)。

## 七个步骤对应的代码

| 步骤 | 文件 | 它的作用 |
|---|---|---|
| 1. 需求澄清 | [step1_clarify.py](step1_clarify.py) | 当允许通话时，不会发生什么 |
| 2. 量级估算 | [step2_numbers.py](step2_numbers.py) | 目录大小（以Token为单位）、调用负载、修剪节省的费用 |
| 3. 数据与权限 | [step3_data.py](step3_data.py) | 工具注册表、字段标签、用户和代理 |
| 4. 请求路径 | [step4_request_path.py](step4_request_path.py) | 过滤搜索、策略检查、确认、短期Token、修剪回复、审核 |
| 5. 效果评测 | [step5_evals.py](step5_evals.py) | 零未授权调用、零泄露金丝雀、搜索命中率 |
| 6. 故障模式 | [step6_failures.py](step6_failures.py) | 身份提供商宕机、失控循环、工具损坏 |
| 7. 上线计划 | [step7_rollout.py](step7_rollout.py) | 环、释放门、关闭开关 |

示例数据均为虚构，代码仅供教学使用。
