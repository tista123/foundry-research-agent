from langgraph.graph import StateGraph, START, END
from langgraph.prebuilt import ToolNode, tools_condition

from agent.state import ResearchState

from agent.nodes import (
    plan,
    search,
    collect_sources,
    write_summary,
    read_sources,
    research_tools
)


builder = StateGraph(ResearchState)

# Register nodes
builder.add_node("plan", plan)

builder.add_node("search", search)
builder.add_node("read", read_sources)

builder.add_node(
    "tools",
    ToolNode(research_tools)
)

builder.add_node(
    "collect_sources",
    collect_sources
)

builder.add_node(
    "write",
    write_summary
)

# Define workflow edges
builder.add_edge(START, "plan")

builder.add_edge("plan", "search")

builder.add_conditional_edges(
    "search",
    tools_condition,
    {
        "tools": "tools",
        END: "write"
    }
)

builder.add_edge(
    "tools",
    "collect_sources"
)

builder.add_edge(
    "collect_sources",
    "read"
)

builder.add_edge(
    "read",
    "write"
)

builder.add_edge("write", END)

graph = builder.compile()