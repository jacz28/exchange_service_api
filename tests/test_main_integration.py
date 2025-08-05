from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_exchange_endpoint(monkeypatch):
    def mock_api1(_, __, ___): return {"provider": "API1", "converted_amount": 100.0}
    def mock_api2(_, __, ___): return {"provider": "API2", "converted_amount": 140.0}
    def mock_api3(_, __, ___): return {"provider": "API3", "converted_amount": 130.0}

    monkeypatch.setattr("app.api_clients.api1.fetch_api1", mock_api1)
    monkeypatch.setattr("app.api_clients.api2.fetch_api2", mock_api2)
    monkeypatch.setattr("app.api_clients.api3.fetch_api3", mock_api3)

    response = client.post("/exchange", json={
        "source_currency": "USD",
        "target_currency": "EUR",
        "amount": 100
    })

    assert response.status_code == 200
    assert response.json()["provider"] == "API2"
    assert response.json()["converted_amount"] == 140.0
