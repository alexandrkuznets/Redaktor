from pprint import pprint

import aiohttp
import asyncio

from pydantic import with_config

from config_data.config import API_KEY
from datetime import datetime
from utils.parse_json import parse_weather_json

BASE_URL = "https://weather.visualcrossing.com/VisualCrossingWebServices/rest/services/timeline/"


# 2020-12-15T13:00:00?key=YOUR_API_KEY
async def get_weather(city):
    async with aiohttp.ClientSession() as session:
        date = datetime.now().date()
        url = f'{BASE_URL}{city}/{date}?unitGroup=metric&key={API_KEY}'
        async with session.get(url) as response:
            return await response.json()


async def get_weather_on_day(city):
    async with (aiohttp.ClientSession() as session):
        date = datetime.now().date()
        url_morning = (f"{BASE_URL}"
                       f"{city}/{date}T07:00:00?unitGroup=metric&key={API_KEY}&include=current"
                       f"&elements=temp,feelslike,conditions")
        url_day = (f"{BASE_URL}"
                   f"{city}/{date}T12:00:00?unitGroup=metric&key={API_KEY}&include=current"
                   f"&elements=temp,feelslike,conditions")
        url_evening = (f"{BASE_URL}"
                       f"{city}/{date}T18:00:00?unitGroup=metric&key={API_KEY}&include=current"
                       f"&elements=temp,feelslike,conditions")
        async with session.get(url_morning) as response_morning, session.get(url_day) as response_day, session.get(
                url_evening) as response_evening:
            result_morning = await response_morning.json()
            result_day = await response_day.json()
            result_evening = await response_evening.json()
            return [result_morning, result_day, result_evening]


# #
# async def main():
#     a = await get_weather("Котельники")
#     # b = parse_weather_json(a)
#     # for i, u in a.items():
#     #     pprint(i, u)
#     pprint(a)
#     return a
#
#
# if __name__ == "__main__":
#     asyncio.run(main())
