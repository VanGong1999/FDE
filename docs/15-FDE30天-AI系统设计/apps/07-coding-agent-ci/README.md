# 应用 07 · 自动修复 CI 失败的编程智能体

测试变红，智能体在没有秘密的沙箱中工作，只有在单独验证器中幸存下来的补丁才会成为拉取请求。

[阅读案例](../../02-engineering/recipes/2-agents/07-coding-agent-ci/README.md)

## 运行与测试

在本章根目录下进入 `apps/07-coding-agent-ci`，再执行以下命令。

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
| 1. 需求澄清 | [step1_clarify.py](step1_clarify.py) | “固定”是什么意思，以及智能体从不做什么 |
| 2. 量级估算 | [step2_numbers.py](step2_numbers.py) | CI 运行合并修复，根据审核时间进行计算 |
| 3. 数据与权限 | [step3_data.py](step3_data.py) | 沙盒边界、补丁策略、推送智能体 |
| 4. 请求路径 | [step4_request_path.py](step4_request_path.py) | 分类、带预算的智能体循环、干净结帐验证程序 |
| 5. 效果评测 | [step5_evals.py](step5_evals.py) | 提示词注入套件和作弊套件，都必须为零分 |
| 6. 故障模式 | [step6_failures.py](step6_failures.py) | 已经修复，审查上限，秘密清理，代码所有者 |
| 7. 上线计划 | [step7_rollout.py](step7_rollout.py) | 影子模式、门、开关 |

沙箱是在内存中模拟的：模型写入的任何内容都不会被执行。真正的每次尝试都需要一个 microVM。

示例数据均为虚构，代码仅供教学使用。
