from typing import TypedDict, Optional

class AgentState(TypedDict):
    session_id: str
    last_message: str
    response: Optional[str]