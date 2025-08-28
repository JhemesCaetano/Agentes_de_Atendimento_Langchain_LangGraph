from langgraph.graph import StateGraph, END
from app.state import AgentState
from app.agents.churn_agent import build_churn_agent
from app.agents.financial_churn_agent import build_financial_churn_agent
from app.common import get_session_data # Importar a função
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

def churn_agent_node(state: AgentState):
    """
    Executa o ChurnAgent.
    """
    print("--- WORKFLOW: Nó do ChurnAgent ---")
    session_data = get_session_data(state["session_id"])
    agent = build_churn_agent(state["session_id"])

    full_input = f"Dados da sessão atual: {session_data}\n\nMensagem do usuário: {state['last_message']}"
    
    result = agent.invoke({"input": full_input})
    state["response"] = clean_json_string(result.get("output", "{}"))
    return state

def financial_churn_agent_node(state: AgentState):
    """
    Executa o FinancialChurnAgent.
    """
    agent = build_financial_churn_agent(state["session_id"])
    result = agent.invoke({"input": state["last_message"]})
    state["response"] = clean_json_string(result.get("output", "{}"))
    return state

def route_churn(state: AgentState):
    """
    Decide qual agente de churn executar.
    """
    session_data = get_session_data(state["session_id"])
    reason = session_data.get("reason") if session_data else None
    if reason == "financeiro":
        return "financial_churn_agent"
    else:
        return "churn_agent"

workflow = StateGraph(AgentState)
workflow.add_node("churn_agent", churn_agent_node)
workflow.add_node("financial_churn_agent", financial_churn_agent_node)

workflow.set_conditional_entry_point(
    route_churn,
    {
        "churn_agent": "churn_agent",
        "financial_churn_agent": "financial_churn_agent",
    }
)

workflow.add_edge("churn_agent", END)
workflow.add_edge("financial_churn_agent", END)

churn_workflow = workflow.compile()