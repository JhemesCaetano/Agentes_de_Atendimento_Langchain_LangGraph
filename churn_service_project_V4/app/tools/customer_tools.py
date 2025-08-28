import requests
import re
from langchain.tools import tool
from app.config import CUSTOMER_API_URL
from app.common import set_session_data


@tool
def identify_customer_tool(cpf: str) -> dict:
    """
    Executa uma chamada de API para validar e buscar os dados do cliente usando o CPF.
    O session_id é gerido internamente e não deve ser fornecido.
    """
    # Esta função é um wrapper. A lógica real está abaixo.
    # Precisamos de uma forma de passar o session_id. Vamos fazer isso no executor.
    pass


def _identify_customer_logic(cpf: str, session_id: str) -> dict:
    """Lógica real da ferramenta, que precisa do session_id."""
    cleaned_cpf = re.sub(r'\D', '', cpf)
    print(f"--- FERRAMENTA: Chamando API para identificar cliente com CPF '{cleaned_cpf}' na sessão '{session_id}' ---")
    api_url = f"{CUSTOMER_API_URL}/customer/identify"
    payload = {"cpf": cleaned_cpf}
    try:
        response = requests.post(api_url, json=payload)
        response.raise_for_status()
        customer_data = response.json()
        if customer_data.get("userID"):
            set_session_data(session_id, {"customer_details": customer_data})
        return customer_data
    except requests.exceptions.RequestException as e:
        print(f"ERRO na ferramenta identify_customer: {e}")
        return {"error": "Ocorreu um erro ao comunicar com o sistema de clientes."}