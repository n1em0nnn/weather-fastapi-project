import pytest
import respx
from httpx import Response
from main import fetch_weather
from fastapi import HTTPException



@pytest.mark.asyncio
async def test_fetch_weather_success(respx_mock):
    mock_data = {
        "name": "Moscow",
        "main": {"temp": 10, "feels_like": 8, "humidity": 70},
        "weather": [{"description": "clear sky"}],
        "wind": {"speed": 5}
    }

    respx_mock.get("https://api.openweathermap.org/data/2.5/weather").mock(
        return_value=Response(200, json=mock_data)
    )

    result = await fetch_weather("Moscow")

    assert result["city"] == "Moscow"
    assert result["temperature"] == 10
    assert result["description"] == "clear sky"


@pytest.mark.asyncio
async def test_fetch_weather_city_not_found(respx_mock):
    respx_mock.get("https://api.openweathermap.org/data/2.5/weather").mock(
        return_value=Response(404)
    )

    with pytest.raises(HTTPException) as exc:
        await fetch_weather("UnknownCity")

    assert exc.value.status_code == 404
    assert exc.value.detail == "City not found"
