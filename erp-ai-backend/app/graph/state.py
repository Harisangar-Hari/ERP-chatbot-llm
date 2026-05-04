# app/graph/state.py

from typing import TypedDict, Optional, Dict, Any


class AgentState(TypedDict):
    user_input: str
    tool: Optional[str]
    arguments: Dict[str, Any]
    erp_data: Any
    final_response: str