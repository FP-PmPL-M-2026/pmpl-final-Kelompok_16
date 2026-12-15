import requests
GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"
AIR_QUALITY_URL = "https://air-quality-api.open-meteo.com/v1/air-quality"

# Prevent the CLI from hanging indefinitely on slow or dropped networks.
REQUEST_TIMEOUT = 5

def fetch_json(url, params):
    """Send a GET request to an Open-Meteo endpoint and decode the JSON body.

    Args:
        url (str): Target API endpoint URL.
        params (dict): Query parameters for the request.

    Returns:
        dict: Parsed JSON payload from the API.
    """
    response = requests.get(url, params=params, timeout=REQUEST_TIMEOUT)
    response.raise_for_status()
    return response.json()

def get_coordinates(city_name):
    """Resolve a city name to its display name and geographic coordinates.

    Args:
        city_name (str): Location name entered by the user.

    Returns:
        tuple[str, float, float] | None: (name, latitude, longitude) of the top match,
        or None if no matching location is found.
    """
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
    """Fetch current temperature, humidity, and wind speed for a coordinate pair.

    Args:
        latitude (float): Location latitude.
        longitude (float): Location longitude.

    Returns:
        dict: Current weather metrics keyed by Open-Meteo field names.
    """
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m,relative_humidity_2m,wind_speed_10m",
    }

    data_weather = fetch_json(WEATHER_URL, params)
    return data_weather["current"]

def get_weekly_forecast(latitude, longitude):
    """Fetch a 7-day daily forecast for a coordinate pair.

    Args:
        latitude (float): Location latitude.
        longitude (float): Location longitude.

    Returns:
        dict: Parallel lists of dates, min/max temperatures, and max rain probabilities.
    """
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
    """Fetch current air quality metrics (US AQI, PM2.5, PM10) for a coordinate pair.

    Args:
        latitude (float): Location latitude.
        longitude (float): Location longitude.

    Returns:
        dict: Current air quality metrics keyed by Open-Meteo field names.
    """
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": "us_aqi,pm2_5,pm10",
    }
    return fetch_json(AIR_QUALITY_URL, params)["current"]