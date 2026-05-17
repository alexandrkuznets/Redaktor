import logging

from apscheduler.schedulers.asyncio import AsyncIOScheduler
from sqlalchemy import select
from models import Profile
from datetime import datetime
from models import Async_session
from loader import bot
from api.weather_api import get_weather_on_day
from utils.parse_json import WeatherOnDay


scheduler = AsyncIOScheduler(timezone="Europe/Moscow")

async def send_weather_on_time(session_maker):
    async with session_maker() as db:
        result = await db.execute(
            select(Profile).where(Profile.time.is_not(None))
        )
        profiles = result.scalars().all()
        now = datetime.now().time()
        for profile in profiles:
            if now.hour == profile.time.hour and now.minute == profile.time.minute:
                result = await get_weather_on_day(profile.city)
                weather = WeatherOnDay(result)
                await bot.send_message(profile.user_id, str(weather))


async def on_startup():
    scheduler.add_job(
        send_weather_on_time,
        trigger="cron",
        hour="*",
        minute="*",
        args=[Async_session],
        id="weather_notification",
        replace_existing=True
    )
    scheduler.start()
    logging.info("Scheduler start")


