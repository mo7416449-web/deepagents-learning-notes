from deepagents import AsyncSubAgent, create_deep_agent
from model import model

graph = create_deep_agent(
    model=model,
    system_prompt=(
        "你是任务协调员。收到研究任务时，使用 start_async_task 委派 researcher，"
        "返回完整任务 ID 后结束本轮，不要主动轮询。用户明确询问任务状态时，"
        "使用 check_async_task 查询，不要猜测状态。"
    ),
    subagents=[AsyncSubAgent(
        name="researcher",
        description="分析物流管理问题并给出简洁建议的后台研究助手",
        graph_id="researcher",
    )],
)
