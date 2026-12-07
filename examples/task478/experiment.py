import json
import os
import sys
from pathlib import Path

from deepagents import create_deep_agent
from deepagents.backends import CompositeBackend, FilesystemBackend, StateBackend, StoreBackend
from dotenv import load_dotenv
from langchain.agents.middleware import TodoListMiddleware
from langchain_openai import ChatOpenAI
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.store.memory import InMemoryStore

load_dotenv('/home/olan/projects/research_deepagent/.env')
model = ChatOpenAI(model=os.environ['AGENTSEEK_MODEL'], api_key=os.environ['OPENAI_API_KEY'], base_url=os.environ['OPENAI_API_BASE'])
mode = sys.argv[1]


def show(label, result):
    print(label, flush=True)
    for msg in result['messages']:
        for call in getattr(msg, 'tool_calls', []):
            print('CALL', call['name'], json.dumps(call['args'], ensure_ascii=False), flush=True)
        if getattr(msg, 'type', '') == 'tool':
            print('TOOL', msg.name, str(msg.content)[:1200], flush=True)
    print('FINAL', result['messages'][-1].content, flush=True)
    print('TODOS', json.dumps(result.get('todos', []), ensure_ascii=False), flush=True)


if mode == 'task4':
    agent = create_deep_agent(model=model, middleware=[TodoListMiddleware()], system_prompt='先用 write_todos 创建计划，再逐项执行并更新状态。')
    result = agent.invoke({'messages': [{'role': 'user', 'content': '为物流课程的仓储学习制定三个学习步骤，依次用 write_todos 更新进度，并用简短文字说明每一步。'}]}, config={'run_name': 'task4_planning', 'recursion_limit': 40})
    show('TASK4', result)
    if any(todo['status'] != 'completed' for todo in result.get('todos', [])):
        followup = {'messages': result['messages'] + [{'role': 'user', 'content': '请根据已完成内容核对任务清单，调用 write_todos 更新实际完成状态。'}], 'todos': result['todos']}
        result = agent.invoke(followup, config={'run_name': 'task4_review', 'recursion_limit': 20})
        show('TASK4_REVIEW', result)
elif mode == 'task7':
    root = Path('/mnt/e/datewhale/task478')
    agent = create_deep_agent(model=model, backend=FilesystemBackend(root_dir=root, virtual_mode=True), skills=['/skills/'], system_prompt='对物流学习卡片请求，请先读取对应技能的 SKILL.md，再依据其中格式完成。')
    result = agent.invoke({'messages': [{'role': 'user', 'content': '请使用 logistics-note 技能整理：仓储管理包括入库、存储和出库。'}]}, config={'run_name': 'task7_skill', 'recursion_limit': 25})
    show('TASK7', result)
elif mode == 'task8':
    store = InMemoryStore()
    backend = CompositeBackend(default=StateBackend(), routes={'/memories/': StoreBackend(namespace=lambda rt: ('task8-user', 'memories'))})
    agent = create_deep_agent(model=model, store=store, checkpointer=InMemorySaver(), backend=backend, system_prompt='用户要求记住信息时写入 /memories/preferences.md；用户询问已保存内容时读取该文件。')
    one = agent.invoke({'messages': [{'role': 'user', 'content': '请将我的学习偏好写入 /memories/preferences.md：讲解时先给物流管理的例子。'}]}, config={'configurable': {'thread_id': 'task8-first'}, 'run_name': 'task8_write', 'recursion_limit': 25})
    show('TASK8_FIRST', one)
    item = store.get(('task8-user', 'memories'), '/preferences.md')
    print('STORE_ITEM', json.dumps(item.value if item else None, ensure_ascii=False), flush=True)
    if item is None:
        raise RuntimeError('共享记忆文件未写入')
    two = agent.invoke({'messages': [{'role': 'user', 'content': '请读取已保存的学习偏好，告诉我是什么。'}]}, config={'configurable': {'thread_id': 'task8-second'}, 'run_name': 'task8_read', 'recursion_limit': 25})
    show('TASK8_SECOND', two)
else:
    raise ValueError('模式必须为 task4、task7 或 task8')
