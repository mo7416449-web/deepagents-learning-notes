import asyncio
import json
from pathlib import Path

from langgraph_sdk import get_client


async def main():
    client = get_client(url="http://127.0.0.1:2426")
    thread = await client.threads.create()
    thread_id = thread["thread_id"]
    responses = []
    for prompt in [
        "请启动 researcher 后台分析：仓库拣货效率受到哪些因素影响？给出三条简短建议。启动后返回完整任务 ID。",
        "请调用 check_async_task 查询刚才的后台任务状态。",
    ]:
        response = await client.runs.wait(thread_id, "supervisor", input={"messages": [{"role": "user", "content": prompt}]})
        responses.append(response)
        print(json.dumps(response, ensure_ascii=False, default=str), flush=True)
    await asyncio.sleep(45)
    response = await client.runs.wait(thread_id, "supervisor", input={"messages": [{"role": "user", "content": "请调用 check_async_task 查询刚才的后台任务，返回实际结果。"}]})
    responses.append(response)
    print(json.dumps(response, ensure_ascii=False, default=str), flush=True)
    Path("result.json").write_text(json.dumps(responses, ensure_ascii=False, indent=2, default=str), encoding="utf-8")


asyncio.run(main())
