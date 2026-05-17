from typing import List

class WeatherInfo:
    def __init__(self, data: dict):
        self.city = data["address"]
        self.alerts = data["alerts"][0]["description"] if len(data["alerts"]) > 0 else ""
        self.temp = data["currentConditions"]["temp"]
        self.feels_like = data["currentConditions"]["feelslike"]
        self.cloudcover = data["currentConditions"]["cloudcover"]
        self.conditions = data["currentConditions"]["conditions"]
        self.humidity = data["currentConditions"]["humidity"]
        self.pressure = data["currentConditions"]["pressure"]
        self.windspeed = data["currentConditions"]["windspeed"]
        self.windgust = data["currentConditions"]["windgust"]
        self.precip = data["currentConditions"]["precip"]
        self.precipprob = data["currentConditions"]["precipprob"]
        self.visibility = data["currentConditions"]["visibility"]

    def __str__(self):
        return (f"{self.city}. Погода сегодня\n"
                f"Предупреждения: {self.alerts}\n"
                f"Температура: {self.temp}°C ощущается как {self.feels_like}°C\n"
                f"Облачность: {self.cloudcover}% {self.conditions}\n"
                f"Влажность: {self.humidity}%\n"
                f"Давление: {self.pressure} мм рт.ст.\n"
                f"Ветер: {self.windspeed} м/с, порывы до {self.windgust} м/с\n"
                f"Дождь/Снег: {self.precip} мм, вероятность {self.precipprob}%\n"
                f"Видимость: {self.visibility} км")

class WeatherOnDay:
    def __init__(self, data: List[dict]):
        self.temp_morning = data[0]["currentConditions"]["temp"]
        self.temp_day = data[1]["currentConditions"]["temp"]
        self.temp_evening = data[2]["currentConditions"]["temp"]
        self.feelslike_morning = data[0]["currentConditions"]["feelslike"]
        self.feelslike_day = data[1]["currentConditions"]["feelslike"]
        self.feelslike_evening = data[2]["currentConditions"]["feelslike"]
        self.conditions_morning = data[0]["currentConditions"]["conditions"]
        self.conditions_day = data[1]["currentConditions"]["conditions"]
        self.conditions_evening = data[2]["currentConditions"]["conditions"]

    def __str__(self):
        return (f"Утро: {self.temp_morning}°C ощущается как {self.feelslike_morning}°C. {self.conditions_morning}\n\n"
                f"День: {self.temp_day}°C ощущается как {self.feelslike_day}°C. {self.conditions_day}\n\n"
                f"Вечер: {self.temp_evening}°C ощущается как {self.feelslike_evening}°C. {self.conditions_evening}")


def parse_weather_json(weather):
    return WeatherInfo(weather)
