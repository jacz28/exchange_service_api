from app.api_clients.api1 import fetch_api1
from app.api_clients.api2 import fetch_api2
from app.api_clients.api3 import fetch_api3

def get_best_exchange_offer(request):
    results = filter(None, [
        fetch_api1(request.source_currency, request.target_currency, request.amount),
        fetch_api2(request.source_currency, request.target_currency, request.amount),
        fetch_api3(request.source_currency, request.target_currency, request.amount)
    ])

    best = max(results, key=lambda x: x["converted_amount"], default=None)
    if not best:
        raise Exception("No valid exchange rate offers received.")
    return best