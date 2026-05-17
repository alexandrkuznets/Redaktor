import asyncio
import logging
from loader import dp, bot
from middleware.middleware import DatabaseMiddleware
from scheduler import on_startup
import handlers

logging.basicConfig(level=logging.INFO)


async def main():
    dp.message.middleware(DatabaseMiddleware())
    dp.callback_query.middleware(DatabaseMiddleware())
    await on_startup()
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
