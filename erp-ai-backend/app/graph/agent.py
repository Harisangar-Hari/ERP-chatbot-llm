# app/graph/agent.py

from app.graph.graph_builder import build_graph

agent = build_graph()


def run_agent(user_input: str):

    result = agent.invoke({
        "user_input": user_input,
        "tool": None,
        "arguments": {},
        "erp_data": None,
        "final_response": ""
    })

    return result["final_response"]




























# import json
# from langchain_core.messages import HumanMessage
# from app.services.llm_service import get_llm
# from app.services.erp_service import ERPService

# llm = get_llm()


# # ----------------------------
# # TOOL DECISION (FIXED)
# # ----------------------------
# def decide_tool(user_input: str):
#     prompt = f"""
# You are a strict JSON generator for an ERP system.

# RULES:
# - Return ONLY valid JSON
# - NO markdown
# - NO explanations
# - NO text before or after JSON

# Available tools:
# - get_sales_summary(period: str)

# If the question is about sales or revenue:
# Return:
# {{
#   "tool": "get_sales_summary",
#   "arguments": {{"period": "this_month"}}
# }}

# Otherwise:
# {{ "tool": null }}

# User question:
# {user_input}
# """

#     response = llm.invoke([HumanMessage(content=prompt)])

#     raw = response.content.strip()
#     print("RAW TOOL OUTPUT:", raw)

#     # ----------------------------
#     # FIX: remove ```json fences
#     # ----------------------------
#     if raw.startswith("```"):
#         raw = raw.replace("```json", "").replace("```", "").strip()

#     # ----------------------------
#     # FIX: extract JSON safely
#     # ----------------------------
#     try:
#         start = raw.find("{")
#         end = raw.rfind("}") + 1
#         json_str = raw[start:end]

#         decision = json.loads(json_str)
#         return decision

#     except Exception as e:
#         print("JSON PARSE FAILED:", e)
#         return {"tool": None}


# # ----------------------------
# # MAIN AGENT FLOW
# # ----------------------------
# def run_agent(user_input: str):

#     if not user_input:
#         return "Please provide a valid message."

#     decision = decide_tool(user_input)
#     print("TOOL DECISION:", decision)

#     # ----------------------------
#     # TOOL EXECUTION
#     # ----------------------------
#     if decision.get("tool") == "get_sales_summary":

#         period = decision.get("arguments", {}).get("period", "this_month")

#         data = ERPService.get_sales_summary(period)
#         print("ERP DATA:", data)

#         summary_prompt = f"""
# You are an internal ERP AI assistant.

# IMPORTANT RULES:
# - Use ONLY the ERP data provided
# - NEVER say you don't have access
# - NEVER refuse
# - NEVER hallucinate data

# User question:
# {user_input}

# ERP DATA (source of truth):
# {data}

# Return a clear business summary.
# """

#         final_response = llm.invoke(
#             [HumanMessage(content=summary_prompt)]
#         )

#         return final_response.content

#     # ----------------------------
#     # NO TOOL CASE
#     # ----------------------------
#     response = llm.invoke([
#         HumanMessage(content=user_input)
#     ])

#     return response.content