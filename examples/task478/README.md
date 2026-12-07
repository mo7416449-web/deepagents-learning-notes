# Task 4、7、8 实验

实验在已有 WSL 项目的 Python 环境运行，使用 `deepagents==0.7.8`。脚本读取 `/home/olan/projects/research_deepagent/.env` 中的 `AGENTSEEK_MODEL`、`OPENAI_API_BASE` 和 `OPENAI_API_KEY`，不会将密钥写入代码。

本次实验文件位于 `/mnt/e/datewhale/task478`，在 WSL 中进入研究项目目录后运行：

```bash
cd ~/projects/research_deepagent
uv run python /mnt/e/datewhale/task478/experiment.py task4
uv run python /mnt/e/datewhale/task478/experiment.py task7
uv run python /mnt/e/datewhale/task478/experiment.py task8
```

在其他机器运行时，需要调整代码中的 `.env` 路径和技能根目录，并准备对应依赖。模型调用可能产生费用。Task 8 的 `InMemoryStore` 仅在当前进程有效。
