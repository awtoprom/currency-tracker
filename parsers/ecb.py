import requests
import xml.etree.ElementTree as ET
from typing import Any

ECB_URL = "https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml"


def get_ecb_rates(currencies: list[str]) -> list[dict[str, Any]]:
    """Получает официальные курсы валют к EUR из XML-ленты ЕЦБ."""
    results = []
    target_set = {c.upper() for c in currencies}

    try:
        response = requests.get(ECB_URL, timeout=10)
        response.raise_for_status()

        # Парсим XML-дерево из байтов ответа
        root = ET.fromstring(response.content)

        # В XML ЕЦБ теги <Cube> имеют пространство имён (namespace)
        ns = {"ecb": "http://www.ecb.int/vocabulary/2002-08-01/eurofxref"}

        # Ищем тег Cube, у которого есть атрибут time (дата)
        time_cube = root.find(".//ecb:Cube[@time]", ns)
        if time_cube is None:
            print("[ECB Ошибка] Не найдена дата в XML.")
            return []

        date_str = time_cube.attrib.get("time", "Нет даты")

        # Проходим по всем вложенным тегам Cube с курсами валют
        for rate_cube in time_cube.findall("ecb:Cube", ns):
            currency = rate_cube.attrib.get("currency")
            rate_val = rate_cube.attrib.get("rate")

            if currency in target_set and rate_val is not None:
                results.append({
                    "source": "ECB (от 1 EUR)",
                    "date": date_str,
                    "currency": currency,
                    "buy": None,
                    "sell": None,
                    "mid": float(rate_val),
                })

    except (requests.RequestException, ET.ParseError, ValueError) as error:
        print(f"[ECB Ошибка] {error}")

    return results