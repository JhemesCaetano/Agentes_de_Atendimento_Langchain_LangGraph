from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Mock Customer API")

class CustomerIdentification(BaseModel):
    cpf: str

MOCK_CUSTOMER_DB = {
    "11122233344": {
        "userID": "user-001", "userName": "João Silva",
        "plan_value": 139.99, "lstUserPlan": [{"planDescription": "Fibra Home 1G"}]
    },
    "55566677788": {
        "userID": "user-002", "userName": "Maria Oliveira",
        "plan_value": 119.99, "lstUserPlan": [{"planDescription": "Fibra Gamer 500M"}]
    },
}

@app.post("/customer/identify")
def identify_customer(payload: CustomerIdentification):
    customer_data = MOCK_CUSTOMER_DB.get(payload.cpf)
    if customer_data:
        return customer_data
    return {"userID": None}