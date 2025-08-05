import httpx

def fetch_api3(from_currency, to_currency, amount):
    try:
        payload = {
            "exchange": {
                "sourceCurrency": from_currency,
                "targetCurrency": to_currency,
                "quantity": amount
            }
        }
        response = httpx.post("https://api3.com/convert", json=payload, timeout=2.0)
        response.raise_for_status()
        total = response.json()["data"]["total"]
        return {"provider": "API3", "converted_amount": total}
    except Exception:
        return None