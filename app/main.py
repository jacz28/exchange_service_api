from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from app.services.exchange_service import get_best_exchange_offer
import uvicorn

app = FastAPI()

class ExchangeRequest(BaseModel):
    source_currency: str
    target_currency: str
    amount: float

@app.post("/exchange")
def exchange_rate(request: ExchangeRequest):
    try:
        return get_best_exchange_offer(request)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
