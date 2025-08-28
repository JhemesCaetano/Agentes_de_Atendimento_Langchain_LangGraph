from langgraph.graph import StateGraph, END
from app.state import AgentState
from app.agents.service_agent import build_service_agent
from app.common import get_session_data  # Importar a função
import re

def clean_json_string(s: str) -> str:
    """Remove a formatação de markdown de uma string JSON."""
    match = re.search(r'```(json)?\s*([\s\S]*?)\s*```', s)
    if match:
        return match.group(2).strip()
    json_match = re.search(r'\{.*\}', s, re.DOTALL)
    if json_match:
        return json_match.group(0)
    return s.strip()

def service_agent_node(state: AgentState):
    """
    Executa o ServiceAgent.
    """
    print("--- WORKFLOW: Nó do ServiceAgent ---")
    session_data = get_session_data(state["session_id"]) # Busca os dados da sessão
    agent = build_service_agent(state["session_id"])
    
    # Constrói um input completo com o estado atual
    full_input = f"Dados da sessão atual: {session_data}\n\nMensagem do usuário: {state['last_message']}"
    
    result = agent.invoke({"input": full_input})
    state["response"] = clean_json_string(result.get("output", "{}"))
    return state

workflow = StateGraph(AgentState)
workflow.add_node("service_agent", service_agent_node)
workflow.set_entry_point("service_agent")
workflow.add_edge("service_agent", END)

service_workflow = workflow.compile()