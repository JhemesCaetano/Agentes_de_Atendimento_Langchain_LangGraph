import requests
from langchain.tools import tool
from app.config import OFFERS_API_URL
from app.common import get_session_data

@tool
def get_retention_offers_tool() -> dict:
    """
    Busca as ofertas de retenção disponíveis para o cliente.
    O session_id é gerido internamente.
    """
    pass

def _get_retention_offers_logic(session_id: str) -> dict:
    """Lógica real para buscar ofertas, que precisa do session_id."""
    print(f"--- FERRAMENTA: Buscando ofertas para a sessão '{session_id}' ---")
    session_data = get_session_data(session_id)
    customer_details = session_data.get("customer_details")

    if not customer_details or not customer_details.get("lstUserPlan"):
        return {"error": "Dados do cliente ou plano não encontrados."}

    api_url = f"{OFFERS_API_URL}/offers/{session_id}"
    try:
        payload = {
            "name": customer_details.get("userName"),
            "plan": customer_details["lstUserPlan"][0].get("planDescription"),
            "plan_value": float(customer_details.get("plan_value", 0))
        }
        response = requests.post(api_url, json=payload)
        response.raise_for_status()
        return response.json()
    except (requests.exceptions.RequestException, KeyError, IndexError, TypeError, ValueError) as e:
        return {"error": f"Erro ao buscar ofertas: {e}"}