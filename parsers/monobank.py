import requests
from datetime import datetime, timezone
from typing import Any

MONO_URL = "https://api.monobank.ua/bank/currency"

# Словарь цифровых кодов ISO 4217 -> привычные тикеры
ISO_TO_CODE = {
    840: "USD",
    978: "EUR",
    985: "PLN",
    826: "GBP",
}
UAH_CODE = 980


def get_monobank_rates(currencies: list[str]) -> list[dict[str, Any]]:
    """Получает курсы покупки/продажи к UAH из публичного API Monobank."""
    results = []
    target_set = {c.upper() for c in currencies}

    try:
        response = requests.get(MONO_URL, timeout=10)
        if response.status_code == 429:
            print("[Monobank] Слишком много запросов (лимит 1 раз в минуту). Подожди 60 сек.")
            return []
        response.raise_for_status()

        data = response.json()
        if not isinstance(data, list):
            print("[Monobank Ошибка] Ожидался список курсов.")
            return []

        for item in data:
            code_a = item.get("currencyCodeA")
            code_b = item.get("currencyCodeB")

            # Нас интересуют только пары "Иностранная валюта -> Гривна (980)"
            if code_b == UAH_CODE and code_a in ISO_TO_CODE:
                ticker = ISO_TO_CODE[code_a]
                if ticker not in target_set:
                    continue

                # Переводим Unix-время (секунды) в дату YYYY-MM-DD
                timestamp = item.get("date", 0)
                date_str = datetime.fromtimestamp(timestamp, tz=timezone.utc).strftime("%Y-%m-%d")

                results.append({
                    "source": "Monobank (к UAH)",
                    "date": date_str,
                    "currency": ticker,
                    "buy": item.get("rateBuy"),
                    "sell": item.get("rateSell"),
                    "mid": item.get("rateCross"),  # Для PLN и GBP Монобанк даёт кросс-курс
                })

    except (requests.RequestException, ValueError) as error:
        print(f"[Monobank Ошибка] {error}")

    return results