from aiogram import BaseMiddleware
from sqlalchemy.ext.asyncio import AsyncSession
from models import Async_session

class DatabaseMiddleware(BaseMiddleware):
    async def __call__(self, handler, event, data):
        async with Async_session() as session:
            data['db'] = session
            return await handler(event, data)