"""The minimal LangGraph ReAct skeleton - understand this and you can debug
any agent framework, because they all run some variant of this loop."""
from langchain_core.tools import tool
from langchain_openai import ChatOpenAI
from langgraph.graph import END, StateGraph, MessagesState
from langgraph.prebuilt import ToolNode


@tool
def search_movies(query: str) -> str:
    """Search for movies by title, genre, or keyword. Returns title, year, rating."""
    return '[{"title": "Se7en", "year": 1995, "rating": 8.6}]'


tools = [search_movies]
llm = ChatOpenAI(model="gpt-4o-mini").bind_tools(tools)


def call_model(state: MessagesState):
    return {"messages": [llm.invoke(state["messages"])]}


def should_continue(state: MessagesState):
    return "tools" if state["messages"][-1].tool_calls else END


graph = StateGraph(MessagesState)
graph.add_node("agent", call_model)
graph.add_node("tools", ToolNode(tools))
graph.set_entry_point("agent")
graph.add_conditional_edges("agent", should_continue)
graph.add_edge("tools", "agent")
app = graph.compile()

if __name__ == "__main__":
    result = app.invoke({"messages": [("user", "Find me a 90s thriller")]})
    print(result["messages"][-1].content)
