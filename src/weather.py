import requests
GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"
AIR_QUALITY_URL = "https://air-quality-api.open-meteo.com/v1/air-quality"
REQUEST_TIMEOUT = 5

def fetch_json(url, params):
    response = requests.get(url, params=params, timeout=REQUEST_TIMEOUT)
    response.raise_for_status()
    return response.json()

def get_coordinates(city_name):
    params = {
        "name": city_name,
        "count": 1,
    }

    data_coordinates = fetch_json(GEOCODING_URL, params)
    results = data_coordinates.get("results")

    if not results:
        print("koordinat lokasi tidak ditemukan")
        return None

    location = results[0]
    return location["name"], location["latitude"], location["longitude"]

def get_current_weather(latitude, longitude):
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m,relative_humidity_2m,wind_speed_10m",
    }

    data_weather = fetch_json(WEATHER_URL, params)
    return data_weather["current"]

def get_weekly_forecast(latitude, longitude):
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "daily": "temperature_2m_min,temperature_2m_max,precipitation_probability_max",
        "forecast_days": 7,
        "timezone": "auto",
    }

    data_weekly_forecast = fetch_json(WEATHER_URL, params)
    return data_weekly_forecast["daily"]

def get_air_quality(latitude, longitude):
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": "us_aqi,pm2_5,pm10",
    }
    return fetch_json(AIR_QUALITY_URL, params)["current"]

def main(city_name_input):
    coordinates = get_coordinates(city_name_input)
    latitude, longtitude = coordinates

    weather = get_current_weather(latitude, longtitude)

    return city_name_input.title(), weather['temperature_2m'], weather['wind_speed_10m']