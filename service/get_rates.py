import requests

def get_all_rates():
    url = "https://api.monobank.ua/bank/currency"
    data = requests.get(url).json()

    rates = {
        "USD": None,
        "EUR": None,
        "PLN": None
    }

    for item in data:
        a = item.get("currencyCodeA")
        b = item.get("currencyCodeB")

        # USD → UAH
        if a == 840 and b == 980:
            rates["USD"] = item.get("rateCross") or item.get("rateSell")

        # EUR → UAH
        elif a == 978 and b == 980:
            rates["EUR"] = item.get("rateCross") or item.get("rateSell")

        # PLN → UAH
        elif a == 985 and b == 980:
            rates["PLN"] = item.get("rateCross") or item.get("rateSell")

    return rates