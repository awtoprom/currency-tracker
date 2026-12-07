import requests
from typing import Any

BASE_URL = "https://api.nbp.pl/api/exchangerates/rates/a"


def get_nbp_rates(currencies: list[str]) -> list[dict[str, Any]]:
    """Получает официальные курсы валют к PLN от NBP."""
    results = []

    for code in currencies:
        url = f"{BASE_URL}/{code.lower()}/?format=json"
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            data = response.json()

            rates_list = data.get("rates", [])
            if not rates_list:
                continue

            rate_info = rates_list[0]
            mid_rate = rate_info.get("mid")
            if mid_rate is None:
                continue

            results.append({
                "source": "NBP (к PLN)",
                "date": rate_info.get("effectiveDate", "Нет даты"),
                "currency": data.get("code", code.upper()),
                "buy": None,
                "sell": None,
                "mid": mid_rate,
            })
        except (requests.RequestException, ValueError) as error:
            print(f"[NBP Ошибка] {code}: {error}")

    return results