import redis
import json
from app.config import REDIS_URL


# --- Lógica de session_data_tool.py ---

# Conecta-se ao Redis uma vez para ser reutilizado
r = redis.from_url(REDIS_URL, decode_responses=True)

def set_session_data(session_id: str, data: dict):
    """
    Salva ou atualiza (faz merge) de dados em uma chave de sessão no Redis.
    """
    key = f"{session_id}:session_data"
    try:
        existing_data_str = r.get(key)
        if existing_data_str:
            existing_data = json.loads(existing_data_str)
            existing_data.update(data)
            r.set(key, json.dumps(existing_data))
        else:
            r.set(key, json.dumps(data))
    except (redis.exceptions.RedisError, TypeError) as e:
        print(f"Erro ao interagir com o Redis: {e}")


def get_session_data(session_id: str) -> dict:
    """
    Recupera todos os dados de uma chave de sessão do Redis.
    """
    key = f"{session_id}:session_data"
    try:
        data_str = r.get(key)
        if data_str:
            return json.loads(data_str)
    except (redis.exceptions.RedisError, TypeError) as e:
        print(f"Erro ao ler do Redis: {e}")
    return {}


def load_prompt(file_path: str) -> str:
    """
    Carrega o conteúdo de um arquivo de texto usado como prompt.
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        print(f"AVISO: Arquivo de prompt não encontrado em '{file_path}'.")
        return ""