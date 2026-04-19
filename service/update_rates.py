import json
import asyncio
from service.get_rates import get_all_rates

async def update_rates():
    while True:
        try:
            rates = get_all_rates()

            with open("rates.json", "w", encoding="utf-8") as f:
                json.dump(rates, f, ensure_ascii=False, indent=4)

            print("Курсы обновлены:", rates)

        except Exception as e:
            print("Ошибка:", e)

        await asyncio.sleep(300)