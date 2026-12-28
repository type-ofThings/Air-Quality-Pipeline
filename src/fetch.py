import requests
import json
from config import CITIES
from pathlib import Path
from datetime import date

AQ_URL = "https://air-quality-api.open-meteo.com/v1/air-quality"
def fetch_air_quality(lat, lon):
    params = {
        "latitude": lat,
        "longitude": lon,
        "hourly": "pm2_5,pm10,nitrogen_dioxide,ozone,us_aqi",
        "timezone": "Asia/Kolkata",
        "past_days": 2,
        "forecast_days": 1,
    }
    r = requests.get(AQ_URL, params=params, timeout=30)
    r.raise_for_status()
    return r.json()

WX_URL = "https://api.open-meteo.com/v1/forecast"
def fetch_weather(lat, lon):
    params = {
        "latitude": lat,
        "longitude": lon,
        "hourly": "temperature_2m,relative_humidity_2m,wind_speed_10m,precipitation",
        "timezone": "Asia/Kolkata",
        "past_days": 2,
        "forecast_days": 1,
    }
    r = requests.get(WX_URL, params=params, timeout=30)
    r.raise_for_status()
    return r.json() 


def save_raw(source, city, data):
    run_date = date.today().isoformat()
    folder = Path("data/raw") / source / f"date={run_date}"
    folder.mkdir(parents=True, exist_ok=True)
    with open(folder / f"{city}.json", "w") as f:
        json.dump(data, f)

def main():
    for city, (lat, lon) in CITIES.items():
        save_raw("air_quality", city, fetch_air_quality(lat, lon))
        save_raw("weather", city, fetch_weather(lat, lon))
        print("done", city)


if __name__ == "__main__":
    main()
