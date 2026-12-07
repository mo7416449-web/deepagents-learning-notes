# Task 7：Skills 与渐进加载

依据课程第 7 章设计实验，由 AI 助手运行。为物流学习卡片编写了包含 `name`、`description` 和格式说明的 [SKILL.md](../examples/task478/skills/logistics-note/SKILL.md)，通过 `FilesystemBackend` 向 Agent 提供技能目录。

## 实验结果

收到仓储管理资料后，Agent 调用 `read_file` 读取 `/skills/logistics-note/SKILL.md`，并按“关键概念、物流场景、核验问题”三个标题输出卡片。

需要核验：模型在结果中补充了收货、上架等用户材料未给出的细节，说明技能指令并不保证模型完全遵守事实边界。此实验验证了正文读取与格式应用；没有单独捕获模型请求来验证每一级加载时机。

## 学习要点

Skill 将可复用的任务说明保存在文件中；名称和描述帮助发现技能，正文可按任务读取。输出内容仍需检查来源和准确性。

代码：[experiment.py](../examples/task478/experiment.py)（模式 `task7`）。来源：[第 7 章：Skills](https://datawhalechina.github.io/deepagents-in-action/chapters/ch07-skills/)。
