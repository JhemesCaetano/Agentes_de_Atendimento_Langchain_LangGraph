from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Mock Offers API")

class CustomerDetails(BaseModel):
    name: str
    plan: str
    plan_value: float

MOCK_OFFERS_DB = {
    "Fibra Home 1G": [{"id": "Oferta1", "descricao": "15% de desconto", "valor": 118.99}],
    "Fibra Gamer 500M": [{"id": "Oferta2", "descricao": "Upgrade de velocidade", "valor": 119.99}],
}

@app.post("/offers/{session_id}")
def get_mock_offers(session_id: str, customer: CustomerDetails):
    offers = MOCK_OFFERS_DB.get(customer.plan, [])
    return {"session_id": session_id, "ofertas": offers}