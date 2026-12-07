import csv
import os
from typing import Any

FILENAME = "rates_history.csv"
FIELDNAMES = ["source", "date", "currency", "buy", "sell", "mid"]


def save_rates_to_csv(rates: list[dict[str, Any]], filename: str = FILENAME) -> int:
    """Сохраняет курсы в CSV и возвращает количество записанных строк."""
    if not rates:
        return 0

    file_exists = os.path.isfile(filename)

    try:
        with open(filename, mode="a", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDNAMES, extrasaction="ignore")

            if not file_exists or os.path.getsize(filename) == 0:
                writer.writeheader()

            writer.writerows(rates)

        return len(rates)

    except OSError as error:
        print(f"[Ошибка файла] {error}")
        return 0