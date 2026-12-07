from parsers.nbp import get_nbp_rates
from parsers.monobank import get_monobank_rates
from parsers.ecb import get_ecb_rates
from storage import save_rates_to_csv


def main() -> None:
    print("Собираем курсы валют из NBP, Monobank и ЕЦБ...\n")

    all_rates = []

    # 1. NBP (курсы к польскому злотому PLN)
    all_rates.extend(get_nbp_rates(["USD", "EUR", "UAH", "GBP"]))

    # 2. Monobank (курсы к украинской гривне UAH)
    all_rates.extend(get_monobank_rates(["USD", "EUR", "PLN", "GBP"]))

    # 3. ЕЦБ (сколько стоит 1 EUR в других валютах)
    all_rates.extend(get_ecb_rates(["USD", "PLN", "GBP"]))

    # Красиво выводим всё в консоль
    for item in all_rates:
        if item["buy"] and item["sell"]:
            rate_text = f"Покупка: {item['buy']} | Продажа: {item['sell']}"
        else:
            rate_text = f"Курс: {item['mid']}"

        print(f"[{item['source']}] {item['currency']} -> {rate_text} (Дата: {item['date']})")

    # Сохраняем в общую таблицу
    saved_count = save_rates_to_csv(all_rates)
    if saved_count:
        print(f"\nУспешно сохранено записей в rates_history.csv: {saved_count}")


if __name__ == "__main__":
    main()