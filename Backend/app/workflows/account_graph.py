# Backend\app\workflows\account_graph.py

from langgraph.graph import StateGraph, START, END
from langgraph.prebuilt import ToolNode, tools_condition
from langgraph.checkpoint.memory import MemorySaver
from app.workflows.account_state import AccountState
from app.agents.account_agent import account_assistant, route_from_assistant, validation_guard
from app.tools import ACCOUNT_TOOLS

builder = StateGraph(AccountState)
builder.add_node("assistant", account_assistant)
builder.add_node("tools", ToolNode(ACCOUNT_TOOLS))

builder.add_edge(START, "assistant")
builder.add_node("validation_guard", validation_guard)

builder.add_conditional_edges(
    "assistant",
    route_from_assistant,
    {
        "tools": "tools",
        "validation": "validation_guard",
        END: END,
    }
)

builder.add_conditional_edges(
    "validation_guard",
    lambda s: s["next_step"],
    {
        "submit": "tools",
        "offer_status": "assistant",
        "continue": "assistant", # Ensure the assistant node handles the next response
        END: END,
    }
)

# After tools run, go back to assistant to let it process the tool result
builder.add_edge("tools", "assistant")

account_graph = builder.compile(checkpointer=MemorySaver())
