from aiogram import F
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from datetime import datetime
from loader import dp
from models import User, Profile
from state.state import CheckWeather, Wishes

from api.weather_api import get_weather
from utils.parse_json import parse_weather_json
from keyboards.inline_keyboards import keyboard_city, yes_or_no, time_keyboard


@dp.callback_query(F.data == "check_weather")
async def input_city(callback: CallbackQuery, state: FSMContext):
    await callback.message.edit_text("Какой город вас интересует?")
    await state.set_state(CheckWeather.input_city)


@dp.message(CheckWeather.input_city)
async def output_weather(message: Message, state: FSMContext):
    city = message.text
    try:
        weather_in_city = await get_weather(city)
        weather = parse_weather_json(weather_in_city)
        await message.answer(str(weather), reply_markup=keyboard_city())
        await state.clear()
    except:
        await message.answer("Попробуй другой город")


@dp.callback_query(F.data == "wishes")
async def input_wishes(callback: CallbackQuery, state: FSMContext):
    await callback.message.edit_text("Какой еще функционал хотите? Напишите ваши пожелания, "
                                     "я их обязательно передам разработчикам☺️")
    await state.set_state(Wishes.input_wishes)


@dp.message(Wishes.input_wishes)
async def send_wishes(message: Message, state: FSMContext, db: AsyncSession):
    wishes = message.text
    result = await db.execute(select(User).where(User.nickname == "redaktorKos"))
    user_id = result.scalar_one_or_none().id
    await message.send_copy(chat_id=user_id)
    await message.answer("Спасибо за обращение!", reply_markup=keyboard_city())
    await state.clear()


@dp.callback_query(F.data == "notification")
async def choice_city(callback: CallbackQuery, state: FSMContext, db: AsyncSession):
    user_id = callback.from_user.id
    result = await db.execute(
        select(Profile).where(Profile.user_id == user_id)
    )
    profile = result.scalar_one_or_none()
    if profile:
        await callback.message.edit_text(
            f"У вас уже настроено уведомление!\n"
            f"Город: {profile.city}\n Время: {profile.time}\n "
            f"Хотите отредактировать?",
            reply_markup=yes_or_no()
        )
    else:
        await callback.message.edit_text("Введи город проживания")
        await state.set_state(CheckWeather.choice_city)

@dp.callback_query(F.data == "no")
async def return_to_start(callback: CallbackQuery):
    await callback.message.edit_text(f"Что делаем?", reply_markup=keyboard_city())

@dp.callback_query(F.data == "yes")
async def change_profile(callback: CallbackQuery, state: FSMContext, db: AsyncSession):
    result = await db.execute(
        select(Profile).where(Profile.user_id == callback.from_user.id)
    )
    profile = result.scalar_one()
    await db.delete(profile)
    await db.commit()
    await callback.message.edit_text("Введи город проживания")
    await state.set_state(CheckWeather.choice_city)


@dp.message(CheckWeather.choice_city)
async def notification(message: Message, state: FSMContext):
    await state.update_data(choice_city=message.text)
    await message.answer("Выбери время", reply_markup=time_keyboard())
    await state.set_state(CheckWeather.choice_time)


@dp.callback_query(CheckWeather.choice_time)
async def create_profile(callback: CallbackQuery, state: FSMContext, db: AsyncSession):
    if callback.data != "other_time":
        user_id = callback.from_user.id
        time = datetime.strptime(callback.data, "%H:%M").time()
        data = await state.get_data()
        profile = Profile(
                user_id=user_id,
                city=data["choice_city"],
                time=time,
                          )
        db.add(profile)
        await db.commit()
        await callback.answer(f"Сообщения о погоде будут приходить в {time}")
        await callback.message.edit_text("Спасибо, что воспользовались сервисом!", reply_markup=keyboard_city())
        await state.clear()
    else:
        await callback.message.edit_text("Введи время чч:мм (00:00 - 23:59)")
        await state.set_state(CheckWeather.other_time)


@dp.message(CheckWeather.other_time)
async def create_profile_other_time(message: Message, state: FSMContext, db: AsyncSession):
    time = message.text
    check_time = time.split(":")
    try:
        check_time = time.split(":")
        if 0 <= int(check_time[0]) <= 23 and  0 <= int(check_time[1]) <= 59:
            user_id = message.from_user.id
            data = await state.get_data()
            time = datetime.strptime(time, "%H:%M").time()
            profile = Profile(
                user_id=user_id,
                city=data["choice_city"],
                time=time,
            )
            db.add(profile)
            await db.commit()
            await message.answer(f"Сообщения о погоде будут приходить в {time}\n"
                                 f"Спасибо, что воспользовались сервисом!", reply_markup=keyboard_city())
            await state.clear()
        else:
            await message.answer("Неверный формат.  Попробуй ещё")
    except ValueError:
        await message.answer("Неверный формат.  Попробуй ещё")




