import json
import pandas as pd
from pathlib import Path

# df = pd.read_json() because this will work if file have table shaped 

with open("data/raw/air_quality/date=2026-12-21/Delhi.json")as f:
    data = json.load(f)

df = pd.DataFrame(data["hourly"])
# print(df.shape , end = " ")
# print(df.dtypes , end = " ")

def load_source(source):
    frames = []
    for path in Path("data/raw", source).glob("date=*/*.json"):
        with open(path) as f:
            data = json.load(f)
        df = pd.DataFrame(data["hourly"])
        df["city"] = path.stem
        df["fetched_on"] = path.parent.name.replace("date=", "")
        frames.append(df)
    return pd.concat(frames, ignore_index=True)


aq = load_source("air_quality")
print(aq.shape)
print(aq["city"].nunique())
print(aq.head())

wx = load_source("weather")
print(wx.shape)
print(wx.head())

# now we clean these two tables then we merge and get one clean table

def clean(df):
    df = df.copy()
    df["time"] = pd.to_datetime(df["time"])
    df = df.sort_values("fetched_on")
    df = df.drop_duplicates(subset=["city", "time"], keep="last")
    df = df[df["time"] <= pd.Timestamp.now()]
    df = df.sort_values(["city", "time"]).reset_index(drop=True)
    return df.drop(columns="fetched_on")

def main():
    aq = clean(load_source("air_quality"))
    wx = clean(load_source("weather"))
    merged = aq.merge(wx, on=["city", "time"], how="left")
    merged = merged.rename(columns={"time": "observed_at"})
    Path("data/cleaned").mkdir(parents=True, exist_ok=True)
    merged.to_csv("data/cleaned/air_quality_weather.csv", index=False)
    return merged


if __name__ == "__main__":
    df = main()
    print(df.shape)
