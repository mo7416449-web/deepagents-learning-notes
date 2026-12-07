# Task 4：任务规划与分解

依据课程第 4 章设计实验，由 AI 助手在 WSL 环境运行。实验使用 `TodoListMiddleware` 显式启用 `write_todos`，让 Agent 制定仓储学习计划。

## 实验结果

Agent 将计划分为仓储基础、仓储流程和仓储系统与技术三项；Trace 显示调用 `write_todos` 四次，状态从 `pending`、`in_progress` 逐步更新，最后三项都被标记为 `completed`。最终回复给出了三个学习步骤。

这些状态是模型对任务的标记；本实验完成的是计划生成与状态更新，不能据此认定已经完成实际仓储学习或现场实践。第一次运行结束时最后一项仍为 `in_progress`，后续调整提示并重新运行后完成了状态更新。

## 学习心得

通过任务规划实验，我了解到 Agent 可以把复杂目标拆成多个步骤，并用任务清单记录每一步的状态。实验围绕仓储学习生成了三个步骤，任务状态逐步更新。任务标记为完成后，还需要检查实际产出，不能只看状态判断任务是否真正完成。v0.7 需要显式配置 `TodoListMiddleware`。

代码：[experiment.py](../examples/task478/experiment.py)（模式 `task4`）。

来源：[第 4 章：任务规划与分解](https://datawhalechina.github.io/deepagents-in-action/chapters/ch04-task-planning/)。
