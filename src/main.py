import os
from requests import RequestException

from convert import DEFAULT_UNIT, SUPPORTED_UNITS, format_temperature, normalize_unit
from weather import (
    get_air_quality,
    get_coordinates,
    get_current_weather,
    get_weekly_forecast,
)


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


def show_banner():
    print('''
█      ███  █   █  ███  ███ █████    █   █ ███ █████  ███    
█░    █ ░░█ ██  █░█ ░░░  █░░ ░█░░░   █░ █ ░ █░░ ░█░░░█ ░░█   
█░░   █████░█░█ █░█░ ██░ █░░░ █░░░░  ███ ░ ░█░░░ █░░░█████░  
█░░   █░░░█░█░░██░█░░ █░ █░░  █░░    █░░█ ░ █░░  █░░ █░░░█░░ 
█████ █░░░█░█░░ █░░███ ░███░  █░░    █░░░█ ███░  █░░ █░░░█░░ 
 ░░░░░ ░░  ░░░░  ░░ ░░░ ░░░░   ░░     ░░  ░ ░░░   ░░  ░░  ░░ 
  ░░░░░ ░   ░ ░   ░  ░░░  ░░░   ░      ░   ░ ░░░   ░   ░   ░ 
''')


def get_location():
    while True:
        city_name = input("Masukkan nama lokasi (ketik 0 untuk keluar): ").strip()
        if city_name == "0":
            return None
        if not city_name:
            print("Nama lokasi tidak boleh kosong.")
            continue

        try:
            coordinates = get_coordinates(city_name)
        except RequestException as error:
            print(f"Gagal mengambil data lokasi: {error}")
            continue

        if coordinates:
            return coordinates


def show_menu(city_name, unit):
    print(f'''
Lokasi aktif : {city_name}
Satuan suhu  : {unit}

Menu:
1.) Check the current weather
2.) Check 7-Day weather forecast
3.) Check temperature
4.) Set temperature unit
5.) Check air quality
6.) Enter another location
0.) Quit program
''')


def show_current_weather(city_name, latitude, longitude, unit):
    weather = get_current_weather(latitude, longitude)
    temperature = format_temperature(weather["temperature_2m"], unit)
    print(f"\nCuaca saat ini di {city_name}:")
    print(f"- Suhu            : {temperature}")
    print(f"- Kelembapan      : {weather['relative_humidity_2m']}%")
    print(f"- Kecepatan angin : {weather['wind_speed_10m']} km/h")


def show_weekly_forecast(city_name, latitude, longitude, unit):
    forecast = get_weekly_forecast(latitude, longitude)
    dates = forecast["time"]
    min_temps = forecast["temperature_2m_min"]
    max_temps = forecast["temperature_2m_max"]
    rain_chances = forecast["precipitation_probability_max"]

    print(f"\nPrakiraan cuaca 7 hari di {city_name}:")
    for date, temp_min, temp_max, rain in zip(dates, min_temps, max_temps, rain_chances):
        formatted_min = format_temperature(temp_min, unit)
        formatted_max = format_temperature(temp_max, unit)
        print(f"- {date} | {formatted_min} - {formatted_max} | Peluang hujan: {rain}%")


def show_temperature(city_name, latitude, longitude, unit):
    weather = get_current_weather(latitude, longitude)
    temperature = format_temperature(weather["temperature_2m"], unit)
    print(f"\nSuhu saat ini di {city_name}: {temperature}")


def set_temperature_unit():
    unit_input = input("Pilih satuan suhu (C/R/F/K, default C): ").strip().upper()
    if not unit_input:
        print(f"Satuan suhu diatur ke {DEFAULT_UNIT}.")
        return DEFAULT_UNIT
    if unit_input not in SUPPORTED_UNITS:
        print("Input tidak valid. Pilih C, R, F, atau K.")
        return None

    unit = normalize_unit(unit_input)
    print(f"Satuan suhu diatur ke {unit}.")
    return unit


def show_air_quality(city_name, latitude, longitude):
    air_quality = get_air_quality(latitude, longitude)
    print(f"\nKualitas udara saat ini di {city_name}:")
    print(f"- US AQI : {air_quality['us_aqi']}")
    print(f"- PM2.5  : {air_quality['pm2_5']} µg/m³")
    print(f"- PM10   : {air_quality['pm10']} µg/m³")


def main():
    unit = DEFAULT_UNIT
    clear_screen()
    show_banner()

    location = get_location()
    if not location:
        print("Program dihentikan. Terima kasih.")
        return

    city_name, latitude, longitude = location

    while True:
        clear_screen()
        show_banner()
        show_menu(city_name, unit)
        chosen_menu = input("Pilih menu berdasarkan angka: ").strip()

        if chosen_menu == "0":
            print("Program dihentikan. Terima kasih.")
            break
        elif chosen_menu == "6":
            clear_screen()
            show_banner()
            new_location = get_location()
            if not new_location:
                print("Program dihentikan. Terima kasih.")
                break
            city_name, latitude, longitude = new_location
            continue
        elif chosen_menu == "4":
            new_unit = set_temperature_unit()
            if not new_unit:
                input("\nTekan Enter untuk kembali ke menu...")
                continue
            unit = new_unit

        try:
            if chosen_menu == "1":
                show_current_weather(city_name, latitude, longitude, unit)
            elif chosen_menu == "2":
                show_weekly_forecast(city_name, latitude, longitude, unit)
            elif chosen_menu in {"3", "4"}:
                show_temperature(city_name, latitude, longitude, unit)
            elif chosen_menu == "5":
                show_air_quality(city_name, latitude, longitude)
            else:
                print("Menu tidak valid. Pilih angka 0 sampai 6.")
        except RequestException as error:
            print(f"Gagal mengambil data dari API: {error}")

        input("\nTekan Enter untuk kembali ke menu...")


if __name__ == "__main__":
    main()