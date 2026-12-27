# 应用 23 · 哪些 AI 安全补丁需要人工审查

每个补丁都必须证明自己：留在标记的函数内，修复之前测试失败，之后通过，然后扫描干净。用代码编写的规则然后将其发送给自动合并或发送给某人。

[阅读案例](../../02-engineering/recipes/4-evals-and-safety/23-agent-patch-checks/README.md)

## 运行与测试

在本章根目录下进入 `apps/23-agent-patch-checks`，再执行以下命令。

Python 3.9 或更高版本。无需安装任何内容，也无需 API 密钥。

```bash
python3 app.py
```

```bash
python3 -m unittest -v
```

如需改用 Claude，请参阅 [接入真实模型](../README.md)。该模型只写审核人员的摘要。

## 七个步骤对应的代码

| 步骤 | 文件 | 它的作用 |
|---|---|---|
| 1. 需求澄清 | [step1_clarify.py](step1_clarify.py) | 这三种主张以及永远不会单独融合的东西 |
| 2. 量级估算 | [step2_numbers.py](step2_numbers.py) | 根据可用时间审查所需时间 |
| 3. 数据与权限 | [step3_data.py](step3_data.py) | 发现、修补和证据记录 |
| 4. 请求路径 | [step4_request_path.py](step4_request_path.py) | 区分范围、重现、验证、风险规则、合并服务 |
| 5. 效果评测 | [step5_evals.py](step5_evals.py) | 八个植入的坏补丁，没有一个可以自动合并 |
| 6. 故障模式 | [step6_failures.py](step6_failures.py) | 陈旧的基础，沙箱关闭，恢复 |
| 7. 上线计划 | [step7_rollout.py](step7_rollout.py) | 阴影、依赖冲突、单一功能修复 |

[sandbox.py](sandbox.py) 是一个假装的沙箱。不会执行任何补丁代码：每个补丁都会选择写入应用的几个代码版本之一，然后针对该版本进行检查。真正的系统需要一个隔离的容器。所有数据都是编造的。这是一个教学应用，而不是生产代码。
