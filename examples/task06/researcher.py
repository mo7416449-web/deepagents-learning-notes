import asyncio

from langgraph.graph import END, START, MessagesState, StateGraph
from model import model


async def research(state: MessagesState):
    # 保留观察窗口，便于检查任务在后台运行的状态。
    await asyncio.sleep(30)
    response = await model.ainvoke(state["messages"])
    return {"messages": [response]}


builder = StateGraph(MessagesState)
builder.add_node("research", research)
builder.add_edge(START, "research")
builder.add_edge("research", END)
graph = builder.compile()
