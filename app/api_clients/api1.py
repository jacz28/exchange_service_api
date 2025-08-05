import httpx

def fetch_api1(from_currency, to_currency, amount):
    try:
        response = httpx.post("https://api1.com/convert", json={"from": from_currency, "to": to_currency, "value": amount}, timeout=2.0)
        response.raise_for_status()
        rate = response.json()["rate"]
        return {"provider": "API1", "converted_amount": amount * rate}
    except Exception:
        return None