# Langit Kita CLI
![Langit kita logo](langit_kita_logo.png)

![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Requests](https://img.shields.io/badge/Library-Requests-2CA5E0?style=for-the-badge&logo=python&logoColor=white)
![Open-Meteo](https://img.shields.io/badge/API-Open--Meteo-F39C12?style=for-the-badge)
![SDLC](https://img.shields.io/badge/SDLC-Waterfall-6C5CE7?style=for-the-badge)
![Tests](https://img.shields.io/badge/Tests-11%2F11%20Passing-2ECC71?style=for-the-badge)

**Develop By:**\
[![GitHub](https://img.shields.io/badge/GitHub-Frz013-0284C7?style=for-the-badge&logo=github&logoColor=white)](https://github.com/Frz013)
&nbsp;
[![GitHub](https://img.shields.io/badge/GitHub-rianjomeil13-0284C7?style=for-the-badge&logo=github&logoColor=white)](https://github.com/rianjomeil13-sublim)
&nbsp;

**Langit Kita CLI** is a lightweight Python command-line application designed to help students check uncertain weather conditions, whether sunny, cloudy, short convective rain, or prolonged rain, directly from the terminal using live data from Open-Meteo APIs.

---

## Table of Contents
- [Features](#features)
- [Project Structure](#project-structure)
- [Requirements](#requirements)
- [Installation](#installation)
- [Usage](#usage)
- [Documentation & Testing](#documentation--testing)
- [Team Members](#team-members)
- [References](#references)

---

## Features
- **Current Weather Conditions (`R1`):** View real-time temperature, relative humidity, and wind speed for any inputted city.
- **7-Day Weather Forecast (`R2`):** Check daily minimum/maximum temperatures and maximum precipitation probability for the next 7 days.
- **Atmospheric Temperature (`R3`):** View the current atmospheric temperature in the active location.
- **Temperature Unit Conversion (`R4`):** Switch temperature display between **Celsius (`C`)**, **Reamur (`R`)**, **Fahrenheit (`F`)**, and **Kelvin (`K`)** (defaults to `C` if omitted).
- **Air Quality Check (`R5`):** Inspect current **US AQI**, **PM2.5**, and **PM10** levels.
- **Interactive CLI Experience:** Supports switching locations on the fly, screen clearing with banner redraw, input validation, and network error handling (5-second API timeout).

---

## Project Structure
```text
pmpl-final-Kelompok_16/
├── docs/
│   ├── 01_plan.md
│   ├── 02_requirements.md
│   ├── 03_use_case/
|   |   ├── use_case.md
│   |   └── use_case_diagram.png
│   ├── 04_design.md
│   └── 05_testing.md
├── src/
│   ├── main.py          # Interactive CLI menu loop and formatted terminal output
│   ├── weather.py       # Open-Meteo API client (geocoding, weather, forecast, air quality)
│   └── convert.py       # Temperature unit normalization and conversion helpers
└── README.md
```

---

## Requirements
- **Python 3.8+**
- **Internet connection** (data is fetched live from Open-Meteo; no API key required)
- **`requests`** Python library

---

## Installation
1. Clone this repository:
   ```bash
   git clone https://github.com/FP-PmPL-M-2026/pmpl-final-Kelompok_16.git
   ```

2. Install the required dependency:
   ```bash
   pip install requests
   ```

---

## Usage
Run the application from the root directory:
```bash
python src/main.py
```

### Interactive Commands
After starting the app, enter a city name (e.g., `Surabaya`), then select an option from the menu:

| Command | Action |
|---------|--------|
| `<location name>` | Resolve city coordinates and set the active location |
| `1` | Show current weather (temperature, humidity, wind speed) |
| `2` | Show 7-day weather forecast (min/max temp, rain probability) |
| `3` | Show current atmospheric temperature |
| `4` | Set temperature unit (`C`, `R`, `F`, or `K`; defaults to `C`) |
| `5` | Show current air quality (`US AQI`, `PM2.5`, `PM10`) |
| `6` | Enter another location |
| `0` | Quit the program |

### Example Output
```text
Lokasi aktif : Surabaya
Satuan suhu  : C

Menu:
1.) Check the current weather
2.) Check 7-Day weather forecast
3.) Check temperature
4.) Set temperature unit
5.) Check air quality
6.) Enter another location
0.) Quit program

Pilih menu berdasarkan angka: 1

Cuaca saat ini di Surabaya:
- Suhu            : 30.5°C
- Kelembapan      : 72%
- Kecepatan angin : 11.2 km/h
```

---

## Documentation & Testing
This project was developed using the **Waterfall** SDLC method over an 11-day schedule:
- **Planning & Requirements:** [`docs/01_plan.md`](docs/01_plan.md), [`docs/02_requirements.md`](docs/02_requirements.md), [`docs/use_cases.md`](docs/use_cases.md)
- **System Design:** [`docs/04_design.md`](docs/04_design.md)
- **Testing:** [`docs/05_testing.md`](docs/05_testing.md) . **11/11 test cases passed** (Run 1: 10 Pass, 1 Fail on invalid temperature unit input `T7`; Run 2: 11 Pass after validation fix)

---

## Team Members
| Member | Responsibilities |
|--------|------------------|
| **Rian** | Project plan, requirements, use cases, system design, testing |
| **Feroz** | Project plan, requirements, implementation (coding), testing |

---

## References
- [How to Build a Command-Line Weather App with Python — freeCodeCamp](https://www.freecodecamp.org/news/how-to-build-a-command-line-weather-app-with-python/)
- [Open-Meteo Weather API Documentation](https://open-meteo.com/en/docs)
- [Requests: HTTP for Humans (GitHub)](https://github.com/psf/requests)