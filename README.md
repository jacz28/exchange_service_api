A backend service that queries multiple currency exchange rate providers and selects the best offer.

## 🚀 Features
- Accepts input: source currency, target currency, amount
- Supports 3 mock APIs (JSON, XML, nested JSON)
- Picks the best (highest) conversion offer
- Handles failing APIs gracefully
- Fully unit tested and Dockerized

## 🧪 Running Locally
```bash
git clone <repo-url>
docker build -t exchange-service .
docker run -p 8000:8000 exchange-service
```

## 📬 Endpoint
```http
POST /exchange
{
  "source_currency": "USD",
  "target_currency": "EUR",
  "amount": 100
}
```

## 🧪 Run Tests
```bash
pytest
```