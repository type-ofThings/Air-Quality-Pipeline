import requests


def describe(name, data):
    hourly = data["hourly"]
    print("----", name, "----")
    print("grid cell used:", data["latitude"], data["longitude"])
    print("hourly columns:", list(hourly.keys()))
    print("rows:", len(hourly["time"]))
    print("first time:", hourly["time"][0], "| last time:", hourly["time"][-1])
    for col, values in hourly.items():
        print(col, "-> missing:", values.count(None), "| first 6:", values[:6])


# 1. Air quality
aq_url = "https://air-quality-api.open-meteo.com/v1/air-quality"
aq_params = {
    "latitude": 28.61,
    "longitude": 77.21,
    "hourly": "pm2_5,pm10,nitrogen_dioxide,ozone,us_aqi",
    "timezone": "Asia/Kolkata",
    "past_days": 2,
    "forecast_days": 1,
}
aq = requests.get(aq_url, params=aq_params, timeout=30)
aq.raise_for_status()
describe("air quality", aq.json())

# 2. Weather
wx_url = "https://api.open-meteo.com/v1/forecast"
wx_params = {
    "latitude": 28.61,
    "longitude": 77.21,
    "hourly": "temperature_2m,relative_humidity_2m,wind_speed_10m,precipitation",
    "timezone": "Asia/Kolkata",
    "past_days": 2,
    "forecast_days": 1,
}
wx = requests.get(wx_url, params=wx_params, timeout=30)
wx.raise_for_status()
describe("weather", wx.json())