import httpx
from fastapi import HTTPException

API_KEY = "686698ded777654a4561095b8521e452"
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

async def fetch_weather(city: str) -> dict:
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric",
        "lang": "en"
    }

    async with httpx.AsyncClient() as client:
        response = await client.get(BASE_URL, params=params)
    if response.status_code == 200:
        data = response.json()
        # Нормализуем ответ
        return {
            "city": data["name"],
            "temperature": data["main"]["temp"],
            "feels_like": data["main"]["feels_like"],
            "description": data["weather"][0]["description"],
            "humidity": data["main"]["humidity"],
            "wind_speed": data["wind"]["speed"]
        }
    elif response.status_code == 404:
        raise HTTPException(status_code=404, detail="City not found")
    else:
        raise HTTPException(status_code=503, detail="Weather API unavailable")
