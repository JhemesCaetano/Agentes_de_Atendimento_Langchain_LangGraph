from langgraph.graph import StateGraph, END
from app.state import AgentState
from app.agents.service_agent import build_service_agent
from app.agents.churn_agent import build_churn_agent
from app.agents.financial_churn_agent import build_financial_churn_agent
from app.common import get_session_data
import json
import re

# --- Funções dos Nós (Execução) ---
def execute_agent(state: AgentState, agent_builder):
    
    """Função genérica para executar um agente e atualizar o estado."""
    
    agent = agent_builder(state["session_id"])
    session_data = get_session_data(state["session_id"])
    full_input = f"Dados da sessão atual: {session_data}\n\nMensagem do usuário: {state['last_message']}"
    
    if state.get("response"):
        full_input += f"\nÚltima ação do sistema: {state.get('response')}"

    result = agent.invoke({"input": full_input})
    state["response"] = result.get("output", "{}")
    return state

def execute_service_agent(state: AgentState):
    print("--- NÓ MESTRE: Executando ServiceAgent ---")
    return execute_agent(state, build_service_agent)

def execute_churn_agent(state: AgentState):
    print("--- NÓ MESTRE: Executando ChurnAgent ---")
    return execute_agent(state, build_churn_agent)

def execute_financial_churn_agent(state: AgentState):
    print("--- NÓ MESTRE: Executando FinancialChurnAgent ---")
    return execute_agent(state, build_financial_churn_agent)

def router_node(state: AgentState):
    """Este nó não faz nada, apenas atua como um ponto de entrada e de loop."""
    print("--- NÓ ROTEADOR: Reavaliando o estado... ---")
    return state

# --- Funções de Roteamento (Decisão) ---

def route_main_workflow(state: AgentState):
    """Decide qual agente executar com base no contexto da sessão."""
    print("--- ROTEADOR MESTRE: Decidindo rota...")
    session_data = get_session_data(state["session_id"])
    reason = session_data.get("reason")
    context = session_data.get("context")

    if context == "cancelamento":
        if reason == "financeiro":
            print("--- ROTEADOR MESTRE: Rota -> financial_churn_agent ---")
            return "financial_churn_agent"
        else:
            print("--- ROTEADOR MESTRE: Rota -> churn_agent ---")
            return "churn_agent"
    else:
        print("--- ROTEADOR MESTRE: Rota -> service_agent ---")
        return "service_agent"

def should_continue(state: AgentState):
    """Decide se o fluxo deve continuar (transição silenciosa) ou terminar."""
    print("--- ROTEADOR MESTRE: Verificando se deve continuar...")
    response_str = state.get("response", "{}")

    # Regex robusto para extrair o conteúdo de um bloco de código JSON
    json_match = re.search(r'```(?:json)?\s*(\{.*\}|\[.*\])\s*```', response_str, re.DOTALL)
    if json_match:
        response_str = json_match.group(1) # Extrai apenas o JSON de dentro do bloco

    try:
        # Tenta analisar o JSON extraído
        response_json = json.loads(response_str)

        # Se a resposta for uma lista, pega o primeiro objeto
        if isinstance(response_json, list) and response_json:
            response_json = response_json[0]

        if response_json and response_json.get("output"):
            print("--- ROTEADOR MESTRE: Resposta final obtida. Finalizando.")
            return END
        else:
            print("--- ROTEADOR MESTRE: Transição silenciosa. Voltando ao roteador.")
            return "continue"
    except (json.JSONDecodeError, AttributeError):
        print(f"--- ROTEADOR MESTRE: Resposta não é JSON válido ou não tem 'output' ('{response_str}'). Finalizando.")
        return END

# --- Construção do Grafo ---
workflow = StateGraph(AgentState)

# Adiciona todos os nós, incluindo o novo nó roteador
workflow.add_node("router", router_node)
workflow.add_node("service_agent", execute_service_agent)
workflow.add_node("churn_agent", execute_churn_agent)
workflow.add_node("financial_churn_agent", execute_financial_churn_agent)

# O ponto de entrada é o nó roteador
workflow.set_entry_point("router")

# A partir do nó roteador, usamos a função de roteamento para decidir para qual agente ir
workflow.add_conditional_edges(
    "router",
    route_main_workflow,
    {
        "service_agent": "service_agent",
        "churn_agent": "churn_agent",
        "financial_churn_agent": "financial_churn_agent",
    }
)

# Após cada nó de agente, verificamos se devemos continuar
workflow.add_conditional_edges(
    "service_agent",
    should_continue,
    {"continue": "router", END: END} # Se continuar, VOLTA PARA O NÓ ROTEADOR
)
workflow.add_conditional_edges(
    "churn_agent",
    should_continue,
    {"continue": "router", END: END} # Se continuar, VOLTA PARA O NÓ ROTEADOR
)
workflow.add_conditional_edges(
    "financial_churn_agent",
    should_continue,
    {"continue": "router", END: END} # Se continuar, VOLTA PARA O NÓ ROTEADOR
)

master_app = workflow.compile()