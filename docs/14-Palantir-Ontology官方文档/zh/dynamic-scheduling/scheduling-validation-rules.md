<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/dynamic-scheduling/scheduling-validation-rules/
  原文标题: Documentation | Dynamic Scheduling > Validation rules
  所属栏目: dynamic-scheduling
  抓取时间: 2026-12-02
-->
# 验证规则

约束是任何调度工作流不可或缺的一部分。从简单的时间限制到频繁变化的规则矩阵，规则的复杂度可能各不相同。验证规则可用于对这些约束进行编码，使用户能够在了解定义组织运营的限制与约束的情况下构建和修改调度。

每条验证规则都由一个 TypeScript 函数提供支持，该函数用于评估调度对象的当前状态是否符合函数逻辑中定义的特定条件。

用户可以在 Workshop（低代码应用构建器）的 Scheduling Gantt Chart 小组件前端查看验证规则的执行结果。首次加载时，将根据 Palantir 本体（Ontology）的当前状态评估所有规则。每次修改调度后，都会重新评估这些规则。这一过程让用户能够了解其决策如何符合特定的约束和限制。

以下是 Scheduling Gantt Chart 小组件中调度约束的示例。第一张图应用了 **No Operator Overlaps** 规则，如开关所示。该选项确保仅呈现符合此规则的结果。下一张图展示了相应输出。在本例中，两行之间存在冲突，操作员 Brad Evans 和 Ashley Brown 的调度时间重叠。



## 编排

在 Workshop 的 Scheduling Gantt Chart 小组件中，每次进行更改时都会调用验证规则，以验证调度。

```
1. Action "saveHandler" called on scenario
2. Validation rules called on updated scenario
3. Action "saveHandler" called on scenario
4. Validation rules called on updated scenario
etc ...
n. The user selects "Submit changes", and all Actions that have been applied to the scenario are applied to the Ontology
```


## 实现验证规则

规则可直接在 Scheduling Gantt Chart 小组件中配置，从而针对各具体用例应用规则。要向 Scheduling Gantt Chart 小组件添加规则：

1. 导航至相应对象类型的调度数据层。
2. 向下滚动至 **规则** 部分，然后选择 **添加新项**。
3. 在 **规则名称** 文本框中提供规则说明，该说明将向 Scheduling Gantt Chart 中的最终用户显示。
4. 从下拉菜单中选择 **约束类型**。“HARD”显示为带感叹号的红色圆圈，“SOFT”显示为带感叹号的橙色三角形。
5. 从下拉菜单中选择 **规则函数**。
6. 您的函数应包含一个 `scheduleObjectPrimaryKeys` 输入参数。该参数可以留空，因为小组件将在运行时自动填充。


### 函数接口

以下类型表示编写验证规则所需的信息，其中包括每个对象的规则状态。

```typescript
type IFoORule = (scheduleObjectPrimaryKeys: string[]) => Array<IRuleResult>

/*
   Rule result is interpreted as follows:
   true - Rule validated as passing
   false - Rule validated as not passing
   undefined - Rule is not relevant to the given schedule object
*/

interface IRuleResult {
    result: boolean | undefined;
    scheduleObjectPrimaryKey: string;
    details?: Array<IRuleResultDetails>;
}

/*
   By default the text on the pop-over card will display the rule name
   as configured in the rule object

   Optionally, you can explicitly define custom text based on the results
   of rule evaluation

   Additionally, you can provide a set of related puckIds to point users
   towards why a rule is passing or failing
*/

interface IRuleResultDetails {
    description: string;
    relatedPuckIds: string[];
}
```

### 示例函数

以下是一个不含验证核心逻辑的基本函数示例：

```typescript
import { Function, Integer } from "@foundry/functions-api";
import { Objects, TaskOrSchedule, ObjectSet} from "@foundry/ontology-api";

// For type definitions, review our public documentation

interface IRuleResultDetails {
    description: string;
    relatedPuckIds: string[];
}
interface IRuleResult {
    result: boolean | undefined;
    scheduleObjectPrimaryKey: string;
    details?: Array<IRuleResultDetails>;
}
type IFoORule = (scheduleObjectPrimaryKeys: string[]) => Array<IRuleResult>


export class MyFunctions {

    // NOTE: it is important that the input argument to a constraint function is named EXACTLY `scheduleObjectPrimaryKeys`.
    // This is how the widget knows to send over the correct set of keys to this Function.
    @Function()
    public async evaluateIfTaskOrScheduleIsValid(scheduleObjectPrimaryKeys: string[]): Promise<Array<IRuleResult>> {
        // Fetch all schedule Ontology Objects
        const taskOrSchedules = await Objects.search().taskOrSchedule()
            .filter(taskOrSchedule => taskOrSchedule.primaryKey.exactMatch(...scheduleObjectPrimaryKeys))
            .allAsync();

        // Iterate through every input key and generate a result entry for it
        const ruleResults: Array<IRuleResult> = scheduleObjectPrimaryKeys.map(pk => {
            const currentTaskOrSchedule = taskOrSchedules.find(taskOrSchedule => taskOrSchedule.primaryKey === pk);
            // Do something with the object and validate something, ...

            // Build the validation result
            const currentValidationDetails: Array<IRuleResultDetails> = [];
            currentValidationDetails.push(
                {
                    description: "This is the description of the validation that passes or not",
                    relatedPuckIds: []
                });

            const currentResult: IRuleResult= {
                result: true,
                scheduleObjectPrimaryKey: pk,
                details: currentValidationDetails,
            };
            return currentResult;
        });

        return ruleResults;
    }
}

```

可以创建更复杂的验证规则。例如，规则可以检查以下事项：

* 日程是否按顺序排列（没有间隔）
* 日程是否重叠
* 归属于某个日程的人员是否具备匹配的技能或认证
