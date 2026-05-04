# app/graph/graph_builder.py

from langgraph.graph import StateGraph, END

from app.graph.state import AgentState
from app.graph.nodes import (
    intent_node,
    erp_node,
    summarize_node,
    llm_node
)


def build_graph():

    graph = StateGraph(AgentState)

    # -------------------
    # NODES
    # -------------------
    graph.add_node("intent", intent_node)
    graph.add_node("erp", erp_node)
    graph.add_node("summarize", summarize_node)
    graph.add_node("llm", llm_node)

    # -------------------
    # ENTRY POINT
    # -------------------
    graph.set_entry_point("intent")

    # -------------------
    # ROUTING LOGIC
    # -------------------
    def router(state: AgentState):
        if state.get("tool") == "get_sales_summary":
            return "erp"
        return "llm"

    graph.add_conditional_edges(
        "intent",
        router,
        {
            "erp": "erp",
            "llm": "llm"
        }
    )

    # -------------------
    # FLOW
    # -------------------
    graph.add_edge("erp", "summarize")
    graph.add_edge("summarize", END)
    graph.add_edge("llm", END)

    return graph.compile()