# 应用 12 · 为最高可退款 5,000 美元的智能体设计审批与撤销机制

智能体提出退款，代码决定谁必须签字，每笔退款都可以取消、收回或发送到恢复中心，具体取决于退款的进展情况。

[阅读案例](../../02-engineering/recipes/2-agents/12-refund-approvals-undo/README.md)

## 运行与测试

在本章根目录下进入 `apps/12-refund-approvals-undo`，再执行以下命令。

Python 3.9 或更高版本。无需安装任何内容，也无需 API 密钥。

```bash
python3 app.py
```

```bash
python3 -m unittest -v
```

要与Claude而不是离线替身一起阅读客户的原因，请参阅 [接入真实模型](../README.md)。

## 七个步骤对应的代码

| 步骤 | 文件 | 它的作用 |
|---|---|---|
| 1. 需求澄清 | [step1_clarify.py](step1_clarify.py) | 谁可以批准什么以及撤销意味着什么 |
| 2. 量级估算 | [step2_numbers.py](step2_numbers.py) | 根据审阅者能力按级别退款 |
| 3. 数据与权限 | [step3_data.py](step3_data.py) | 订单、限制、仅附加分类账 |
| 4. 请求路径 | [step4_request_path.py](step4_request_path.py) | 与哈希、发布和撤销相关的风险等级、保留、批准 |
| 5. 效果评测 | [step5_evals.py](step5_evals.py) | 路由案例、九个撤销路径、植入的坏案例 |
| 6. 故障模式 | [step6_failures.py](step6_failures.py) | 规则错误、逾期队列后批量取消 |
| 7. 上线计划 | [step7_rollout.py](step7_rollout.py) | 具有四次签核的阶段性限制 |

示例数据均为虚构，代码仅供教学使用。
