from aiogram.filters import Command
from aiogram.types import Message
from sqlalchemy.ext.asyncio import AsyncSession
from keyboards.inline_keyboards import keyboard_city
from sqlalchemy import select
from models import User


from loader import dp


@dp.message(Command("start"))
async def start(message: Message, db: AsyncSession):
    user_id = message.from_user.id
    result = await db.execute(select(User).where(User.id == user_id))
    user = result.scalar_one_or_none()
    if not user:
        user = User(
            id=message.from_user.id,
            nickname=message.from_user.username or None,
            first_name=message.from_user.first_name or None,
            last_name=message.from_user.last_name or None
        )
        db.add(user)
        await db.commit()

    await message.answer(f"Привет✋ {message.from_user.full_name}\n"
                         f"Пока что могу только предложить узнать погоду🤷\n", reply_markup=keyboard_city())