# app/graph/nodes.py

import json
from langchain_core.messages import HumanMessage
from app.services.llm_service import get_llm
from app.services.erp_service import ERPService
from app.graph.state import AgentState

llm = get_llm()


# ----------------------------
# INTENT DETECTION NODE
# ----------------------------
def intent_node(state: AgentState):
    print("Intent Node: Determining tool based on user input...")
    prompt = f"""
You are a strict JSON generator for ERP routing.

RULES:
- Return ONLY valid JSON
- NO explanation
- NO markdown

Available tool:
- get_sales_summary(period)

User question:
{state["user_input"]}

If sales-related:
{{
  "tool": "get_sales_summary",
  "arguments": {{"period": "this_month"}}
}}

Else:
{{ "tool": null }}
"""

    response = llm.invoke([HumanMessage(content=prompt)])

    raw = response.content.strip()

    # remove markdown if present
    if raw.startswith("```"):
        raw = raw.replace("```json", "").replace("```", "").strip()

    try:
        start = raw.find("{")
        end = raw.rfind("}") + 1
        data = json.loads(raw[start:end])
    except:
        data = {"tool": None, "arguments": {}}

    return {
        **state,
        "tool": data.get("tool"),
        "arguments": data.get("arguments", {})
    }


# ----------------------------
# ERP EXECUTION NODE
# ----------------------------
def erp_node(state: AgentState):

    print("ERP Node: Executing ERP operation...")
    period = state["arguments"].get("period", "this_month")

    data = ERPService.get_sales_summary(period)

    return {
        **state,
        "erp_data": data
    }


# ----------------------------
# SUMMARIZATION NODE
# ----------------------------
def summarize_node(state: AgentState):

    print("Summarize Node: Generating business summary...")
    prompt = f"""
You are an ERP business assistant.

Use ONLY this ERP data:
{state["erp_data"]}

User question:
{state["user_input"]}

Give a clear business summary.
"""

    response = llm.invoke([HumanMessage(content=prompt)])

    return {
        **state,
        "final_response": response.content
    }


# ----------------------------
# NORMAL CHAT NODE (NO TOOL)
# ----------------------------
def llm_node(state: AgentState):

    print("LLM Node: Generating response...")
    response = llm.invoke([
        HumanMessage(content=state["user_input"])
    ])

    return {
        **state,
        "final_response": response.content
    }