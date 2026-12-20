import requests
from config import CITIES
import json
from pathlib import Path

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


def save_raw(city, data):
    folder = Path("data/raw/air_quality")
    folder.mkdir(parents=True, exist_ok=True)
    with open(folder / f"{city}.json", "w") as f:
        json.dump(data, f)

for city, (lat, lon) in CITIES.items():
    data = fetch_air_quality(lat, lon)
    save_raw(city , data)
    print("done" , city)
    