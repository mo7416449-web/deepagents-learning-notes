# Task 7：Skills 与渐进加载

依据课程第 7 章设计实验，由 AI 助手运行。为物流学习卡片编写了包含 `name`、`description` 和格式说明的 [SKILL.md](../examples/task478/skills/logistics-note/SKILL.md)，通过 `FilesystemBackend` 向 Agent 提供技能目录。

## 实验结果

收到仓储管理资料后，Agent 调用 `read_file` 读取 `/skills/logistics-note/SKILL.md`，并按“关键概念、物流场景、核验问题”三个标题输出卡片。

需要核验：模型在结果中补充了收货、上架等用户材料未给出的细节，说明技能指令并不保证模型完全遵守事实边界。此实验验证了正文读取与格式应用；没有单独捕获模型请求来验证每一级加载时机。

## 学习心得

通过物流学习卡片实验，我了解到 Skill 可以把任务要求和输出格式保存下来，供 Agent 在需要时读取和使用。实验中 Agent 读取技能文件后按照指定标题整理内容；模型也补充了原材料没有提供的细节，所以生成内容仍需要核对。

代码：[experiment.py](../examples/task478/experiment.py)（模式 `task7`）。来源：[第 7 章：Skills](https://datawhalechina.github.io/deepagents-in-action/chapters/ch07-skills/)。
