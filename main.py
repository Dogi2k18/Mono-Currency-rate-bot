from aiogram import Bot, Dispatcher
from heandlers import user
from service import update_rates
import os
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("BOT_TOKEN")

async def main():
    bot = Bot(token=TOKEN)
    dp = Dispatcher()
    dp.include_router(user)

    asyncio.create_task(update_rates.update_rates())
    await dp.start_polling(bot)

if __name__ == '__main__': 
    try:
        import asyncio
        asyncio.run(main())
    except KeyboardInterrupt:
        pass