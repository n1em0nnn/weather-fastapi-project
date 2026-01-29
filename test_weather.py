import pytest
from httpx import AsyncClient, ASGITransport
from unittest.mock import AsyncMock, patch
from fastapi import HTTPException, status
from .main import app

@pytest.mark.asyncio
async def test_get_weather_success():
    mock_response = {
        "city": "Moscow",
        "temperature": 5,
        "feels_like": 3,
        "description": "clear sky",
        "humidity": 80,
        "wind_speed": 2
    }

    async_mock = AsyncMock(return_value=mock_response)
    with patch("main.fetch_weather", new=async_mock):
        async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
            response = await client.get("/weather?city=Moscow")

    assert response.status_code == status.HTTP_200_OK
    assert response.json() == mock_response

@pytest.mark.asyncio
async def test_get_weather_city_not_found():
    async_mock = AsyncMock(side_effect=HTTPException(status_code=404, detail="City not found"))
    with patch("main.fetch_weather", new=async_mock):
        async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
            response = await client.get("/weather?city=UnknownCity")

    assert response.status_code == 404
    assert response.json() == {"detail": "City not found"}
