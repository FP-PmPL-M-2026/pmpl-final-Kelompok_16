# Design: Langit Kita CLI

## Commands
*(Interactive CLI menu to be implemented in `main.py`)*

| Command | What it does | Example |
|---------|--------------|---------|
| `<location name>` | Set the city name to fetch coordinates and weather data | `Surabaya` |
| `1` | Show current weather (temperature, humidity, wind speed) | `1` |
| `2` | Show 7-day weather forecast (min/max temp, precipitation probability) | `2` |
| `3` | Show current atmospheric temperature | `3` |
| `4` | Select temperature unit (`C`, `R`, `F`, or `K`; defaults to `C`) | `4` |
| `5` | Show current air quality (`us_aqi`, `pm2_5`, `pm10`) | `5` |
| `6` | Enter another location | `6` |
| `0` | Quit the program | `0` |

## Data Storage
This app does not use permanent local storage. Data is fetched live as JSON from Open-Meteo APIs (5-second timeout via `requests`).

Geocoding response (`GEOCODING_URL`):
```json
{
  "results": [
    {
      "name": "Surabaya",
      "latitude": -7.2492,
      "longitude": 112.7508
    }
  ]
}
```

Current weather response (`WEATHER_URL`):
```json
{
  "current": {
    "temperature_2m": 30.5,
    "relative_humidity_2m": 72,
    "wind_speed_10m": 11.2
  }
}
```

7-day forecast response (`WEATHER_URL`):
```json
{
  "daily": {
    "time": ["2026-12-12", "2026-12-13", "2026-12-14", "2026-12-15", "2026-12-16", "2026-12-17", "2026-12-18"],
    "temperature_2m_min": [24.5, 25.0, 24.2, 23.8, 24.6, 25.1, 25.3],
    "temperature_2m_max": [32.0, 31.5, 30.2, 29.8, 31.0, 32.4, 32.8],
    "precipitation_probability_max": [20, 45, 70, 85, 40, 15, 10]
  }
}
```

Air quality response (`AIR_QUALITY_URL`):
```json
{
  "current": {
    "us_aqi": 42,
    "pm2_5": 10.4,
    "pm10": 18.7
  }
}
```

## Code Structure
| File | Function | Job | Req |
|------|----------|-----|-----|
| `weather.py` | `fetch_json(url, params)` | Send HTTP GET request and return parsed JSON data | R1, R2, R3, R5 |
| `weather.py` | `get_coordinates(city_name)` | Fetch location `name`, `latitude`, and `longitude` from Geocoding API | R1, R2, R3, R5 |
| `weather.py` | `get_current_weather(latitude, longitude)` | Fetch current temperature, relative humidity, and wind speed | R1, R3 |
| `weather.py` | `get_weekly_forecast(latitude, longitude)` | Fetch 7-day min/max temperature and max precipitation probability | R2 |
| `weather.py` | `get_air_quality(latitude, longitude)` | Fetch current US AQI, PM2.5, and PM10 values | R5 |
| `weather.py` | `main(city_name_input)` | Temporary wrapper returning city name, temperature, and wind speed | R1, R3 |
| `convert.py` | `normalize_unit(unit_input)` | Validate and normalize unit input to `C`, `R`, `F`, or `K` (defaults to `C`) | R4 |
| `convert.py` | `format_temperature(celsius, unit)` | Convert Celsius value and format text for the selected unit | R4 |
| `main.py` *(planned)* | `show_menu()` / `main()` | Read user input, display menu loop, call `weather.py` and `convert.py`, and print formatted results | R1–R5 |