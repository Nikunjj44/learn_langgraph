from typing import Annotated
from typing_extensions import TypedDict
from langgraph.graph import START, END
from langgraph.graph.state import StateGraph
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode, tools_condition
from langchain_core.tools import tool
from langchain_core.messages import BaseMessage
from langchain_groq import ChatGroq

import os
from dotenv import load_dotenv

load_dotenv()

os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")
os.environ["LANGSMITH_API_KEY"] = os.getenv("LANGSMITH_API_KEY")
os.environ["LANGSMITH_TRACING"] = "true"
os.environ["LANGSMITH_PROJECT"] = "Test Monitoring Project"

llm = ChatGroq(model = "qwen/qwen3.8-27b")

class State(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]

## Replicating the same code from debug
def make_tool_graph():

    @tool
    def add(a:float, b:float):
        """Add two numbers
        
        Args:
            a: First float number
            b: Second float number

        Returns:
            Sum of the two float numbers a+b
        """

        return a + b

    tool_node = ToolNode([add])

    llm_w_tool = llm.bind_tools([add])

    def call_llm_model(state: State):
        return {"messages" :                                ## this dict should return the exact stuff that the state graph is returning
            [llm_w_tool.invoke(state["messages"])]}

    ## creating our graph

    builder = StateGraph(State)
    builder.add_node("tool_calling_llm", call_llm_model)
    builder.add_node("tools", tool_node)

    ## instead of tool_node -- we can use ToolNode([<list of tools>]) here only

    builder.add_edge(START, "tool_calling_llm")
    builder.add_conditional_edges(
        "tool_calling_llm",
        tools_condition
    )
    builder.add_edge("tools", "tool_calling_llm")

    graph = builder.compile()

    return graph

agent = make_tool_graph()