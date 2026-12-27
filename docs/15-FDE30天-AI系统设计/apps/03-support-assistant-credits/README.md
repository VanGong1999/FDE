# 应用 03 · 能发放账单抵扣额的电信客服助手

订户对收费提出异议。该模型选择帐单行和原因，然后代码决定资金是否移动。

[阅读案例](../../02-engineering/recipes/1-knowledge-systems/03-support-assistant-credits/README.md)

## 运行与测试

在本章根目录下进入 `apps/03-support-assistant-credits`，再执行以下命令。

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
| 1. 需求澄清 | [step1_clarify.py](step1_clarify.py) | 一写动作，总归一个人 |
| 2. 量级估算 | [step2_numbers.py](step2_numbers.py) | 按账单抵扣额规模对账单抵扣额支出建模成本 |
| 3. 数据与权限 | [step3_data.py](step3_data.py) | 计费记录、证据规则、一写API |
| 4. 请求路径 | [step4_request_path.py](step4_request_path.py) | 路由器、策略引擎、限制、幂等写入、切换 |
| 5. 效果评测 | [step5_evals.py](step5_evals.py) | 通过读取账本对攻击脚本进行评分 |
| 6. 故障模式 | [step6_failures.py](step6_failures.py) | 虚假索赔、计费中断、恶意套取抵扣额 |
| 7. 上线计划 | [step7_rollout.py](step7_rollout.py) | 签核、上升限制、单独的写入开关 |

示例数据均为虚构，代码仅供教学使用。
