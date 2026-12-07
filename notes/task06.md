# Task 6：异步子 Agent

依据课程第 6 章，由 AI 助手在 WSL 中运行异步子 Agent 实验。主 Agent 把仓库拣货效率分析交给后台的 `researcher`，并通过任务编号查询结果。模型使用硅基流动提供的 `deepseek-ai/DeepSeek-V3.2`。

## 实验过程与结果

1. 在本地 LangGraph Agent Server 注册 `supervisor` 和 `researcher`，设置 4 个并发工作槽位。
2. 主 Agent 调用 `start_async_task`，返回完整任务编号 `01a25155-5da6-71d0-a475-b36f2df045a1`；后台研究任务开始运行。
3. 主 Agent 调用 `check_async_task`，返回 `running`。子 Agent 在后台执行任务，调用模型分析仓库拣货问题。
4. 后续再次调用 `check_async_task` 获取完成状态和结果。完整的模型消息与工具调用见 [result.json](../examples/task06/result.json)。

为了便于观察后台状态，子 Agent 在调用模型前等待 30 秒。结果是模型生成的物流建议，实验没有检索或核验外部资料。此次验证了启动和查询；没有验证更新或取消任务。

## 学习心得

通过异步子 Agent 的实验，我了解到主 Agent 可以把任务交给后台的子 Agent，获得任务编号后继续处理其他事情。后续可以通过任务编号查询运行状态和结果。本地实验需要启动 Agent Server，并注册主 Agent 和子 Agent，服务负责管理后台运行；模型生成的建议还需要结合资料与具体情况核验。

## 复现

代码位于 [examples/task06](../examples/task06)。准备一个包含 `AGENTSEEK_MODEL`、`OPENAI_API_KEY`、`OPENAI_API_BASE` 的本地 `.env` 文件，设置 `TASK6_ENV_FILE` 指向该文件，安装 `requirements.txt` 中的依赖。在代码目录启动 `langgraph dev --port 2426 --no-browser --n-jobs-per-worker 4`，再运行 `python run_demo.py`。服务和客户端都在 WSL 环境中执行，并确保 `NO_PROXY=localhost,127.0.0.1`。运行可能产生模型 API 费用。实验使用本地开发用内存服务，服务退出后运行状态不会保留。

课程：[第 6 章：异步子 Agent](https://raw.githubusercontent.com/datawhalechina/deepagents-in-action/main/content/ch06-async-subagents.md)。
