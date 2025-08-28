from fastapi import FastAPI, Request
from pydantic import BaseModel
from app.workflows.master_workflow import master_app
import json
import re

app = FastAPI(
    title="Customer Service AI Orchestrator",
    version="8.0.0" # Nova versão
)

class UserRequest(BaseModel):
    session_id: str
    mensagem: str

@app.post("/chat")
async def chat_with_agent(request: Request):
    """
    Recebe a mensagem do usuário e faz uma única chamada ao orquestrador principal.
    """
    payload = await request.json()
    
    input_data = {
        "session_id": payload.get("session_id"),
        "last_message": payload.get("mensagem"),
        "response": None
    }
    
    final_state = master_app.invoke(input_data)
    response_str = final_state.get("response", "{}")

    # Regex robusto para extrair o conteúdo de um bloco de código JSON
    json_match = re.search(r'```(?:json)?\s*(\{.*\}|\[.*\])\s*```', response_str, re.DOTALL)
    if json_match:
        response_str = json_match.group(1)

    try:
        response_json = json.loads(response_str)
        # Se for uma lista, pega o primeiro elemento
        if isinstance(response_json, list) and response_json:
            return response_json[0]
        return response_json
    except json.JSONDecodeError:
        return {
            "agente": "Sistema", 
            "output": response_str, # Retorna a string original se não for JSON
            "action": "resposta_direta_nao_json"
        }