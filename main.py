from fastapi import FastAPI, Query
from services.weather_service import fetch_weather

app = FastAPI()


@app.get("/")
async def root():
    return {"status": "ok"}

@app.get("/weather")
async def get_weather(city: str = Query(..., min_length=1, max_length=50)):
    weather_data = await fetch_weather(city)
    return weather_data
