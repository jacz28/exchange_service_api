import pytest
from app.services.exchange_service import get_best_exchange_offer
from unittest.mock import patch

class DummyRequest:
    def __init__(self, source_currency, target_currency, amount):
        self.source_currency = source_currency
        self.target_currency = target_currency
        self.amount = amount

@patch("app.api_clients.api1.fetch_api1")
@patch("app.api_clients.api2.fetch_api2")
@patch("app.api_clients.api3.fetch_api3")
def test_get_best_exchange_offer(mock_api3, mock_api2, mock_api1):
    mock_api1.return_value = {"provider": "API1", "converted_amount": 100.0}
    mock_api2.return_value = {"provider": "API2", "converted_amount": 150.0}
    mock_api3.return_value = {"provider": "API3", "converted_amount": 120.0}

    req = DummyRequest("USD", "EUR", 100)
    best = get_best_exchange_offer(req)
    assert best["provider"] == "API2"
    assert best["converted_amount"] == 150.0

@patch("app.api_clients.api1.fetch_api1", return_value=None)
@patch("app.api_clients.api2.fetch_api2", return_value=None)
@patch("app.api_clients.api3.fetch_api3", return_value=None)
def test_no_valid_offers(mock_api3, mock_api2, mock_api1):
    req = DummyRequest("USD", "EUR", 100)
    with pytest.raises(Exception, match="No valid exchange rate offers received."):
        get_best_exchange_offer(req)
