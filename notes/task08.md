# Task 8：跨线程记忆

依据课程第 8 章设计实验，由 AI 助手使用 `CompositeBackend`、`StateBackend`、`StoreBackend` 和 `InMemoryStore` 运行。这里的物流偏好仅作为本次演示输入。

## 实验结果

第一个线程调用 `write_file`，将“讲解时先给物流管理的例子”写入 `/memories/preferences.md`。程序随后直接检查共享 Store，确认对应条目存在。第二个线程使用同一 Store，通过 `ls` 找到文件并调用 `read_file`，返回了该偏好。

本次验证了同一进程内两个线程共享 Store；`InMemoryStore` 在进程结束后不会持久保存。模型在首次回复中称记忆“永久保存”，这一说法不符合本实验的存储配置。模型还扩写了用户未明确要求的偏好，实际应用中应核对记忆内容。第二线程最初的 `glob` 未找到文件，后续 `ls` 和 `read_file` 成功。

## 学习心得

通过跨线程实验，我了解到 Agent 可以借助共享 Store 保存并读取信息。实验中，一个线程保存物流讲解偏好，另一个线程读取了这条偏好。使用的 InMemoryStore 只在当前进程中保留数据，能否在重启后保存取决于具体的存储方式。实验通过工具主动读取文件，没有验证自动加载。

代码：[experiment.py](../examples/task478/experiment.py)（模式 `task8`）。来源：[第 8 章：长期记忆](https://raw.githubusercontent.com/datawhalechina/deepagents-in-action/main/content/ch08-long-term-memory.md)。
