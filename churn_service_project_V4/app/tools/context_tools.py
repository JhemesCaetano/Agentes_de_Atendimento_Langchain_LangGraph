from langchain.tools import tool
from app.common import set_session_data

# --- Ferramenta set_context_tool ---
@tool
def set_context_tool(context: str) -> str:
    """Define o contexto da conversa (ex: 'cancelamento'). O session_id é gerido internamente."""
    pass

def _set_context_logic(context: str, session_id: str) -> str:
    """Lógica real da ferramenta."""
    print(f"--- FERRAMENTA: Definindo contexto como '{context}' na sessão '{session_id}' ---")
    set_session_data(session_id, {"context": context})
    return f"Contexto definido como '{context}'."

# --- Ferramenta set_session_data_tool (Genérica) ---
@tool
def set_session_data_tool(data: dict) -> str:
    """Salva ou atualiza um dicionário de dados na sessão. O session_id é gerido internamente."""
    pass

def _set_session_data_logic(data: dict, session_id: str) -> str:
    """Lógica real da ferramenta."""
    print(f"--- FERRAMENTA: Salvando dados {data} na sessão '{session_id}' ---")
    set_session_data(session_id, data)
    return f"Dados da sessão atualizados: {data}"

# --- FERRAMENTA NOVA E ESPECÍFICA PARA O CHURN AGENT ---
@tool
def set_churn_reason_tool(reason: str) -> str:
    """Use esta ferramenta para definir o motivo (reason) do cancelamento. Exemplo de motivo: 'financeiro'."""
    pass

def _set_churn_reason_logic(reason: str, session_id: str) -> str:
    """Lógica real da ferramenta específica de churn."""
    data = {"reason": reason}
    print(f"--- FERRAMENTA: Salvando motivo do churn {data} na sessão '{session_id}' ---")
    set_session_data(session_id, data)
    return f"Motivo do churn definido como '{reason}'."


# --- Ferramentas restantes para o Agente Financeiro ---
@tool
def update_negotiation_state_tool(state: str) -> str:
    """Use para atualizar o estado da negociação (ex: 'initial', 'offer1_presented')."""
    pass

def _update_negotiation_state_logic(state: str, session_id: str) -> str:
    """Lógica real da ferramenta."""
    print(f"--- FERRAMENTA: Atualizando estado da negociação para '{state}' na sessão '{session_id}' ---")
    set_session_data(session_id, {"negotiation_state": state})
    return f"Estado da negociação atualizado para '{state}'."

@tool
def transfer_to_human_tool() -> str:
    """Use quando todas as ofertas forem recusadas para transferir a um especialista."""
    pass

def _transfer_to_human_logic(session_id: str) -> str:
    """Lógica real da ferramenta."""
    print(f"--- FERRAMENTA: Solicitando transferência humana para a sessão '{session_id}' ---")
    return "Transferência para um especialista humano solicitada."

@tool
def reset_context_tool() -> str:
    """Use para resetar a conversa se o cliente fugir do tópico."""
    pass

def _reset_context_logic(session_id: str) -> str:
    """Lógica real da ferramenta."""
    print(f"--- FERRAMENTA: Resetando contexto para a sessão '{session_id}' ---")
    set_session_data(session_id, {"context": None, "reason": None, "negotiation_state": None})
    return "Contexto resetado."