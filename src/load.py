import os

from sqlalchemy import create_engine, text

from transform import main as run_transform

PASSWORD = os.environ["AQI_DB_PASSWORD"]
ENGINE = create_engine(
    f"postgresql+psycopg2://postgres:{PASSWORD}@localhost:5433/airquality"
)

UPSERT = text("""
    INSERT INTO clean.air_quality_weather
        (city, observed_at, pm2_5, pm10, nitrogen_dioxide, ozone, us_aqi,
         temperature_2m, relative_humidity_2m, wind_speed_10m, precipitation)
    VALUES
        (:city, :observed_at, :pm2_5, :pm10, :nitrogen_dioxide, :ozone, :us_aqi,
         :temperature_2m, :relative_humidity_2m, :wind_speed_10m, :precipitation)
    ON CONFLICT (city, observed_at) DO UPDATE SET
        pm2_5 = EXCLUDED.pm2_5,
        pm10 = EXCLUDED.pm10,
        nitrogen_dioxide = EXCLUDED.nitrogen_dioxide,
        ozone = EXCLUDED.ozone,
        us_aqi = EXCLUDED.us_aqi,
        temperature_2m = EXCLUDED.temperature_2m,
        relative_humidity_2m = EXCLUDED.relative_humidity_2m,
        wind_speed_10m = EXCLUDED.wind_speed_10m,
        precipitation = EXCLUDED.precipitation,
        loaded_at = now()
""")


def load(df):
    rows = df.astype(object).where(df.notna(), None).to_dict("records")
    with ENGINE.begin() as conn:
        conn.execute(UPSERT, rows)
    return len(rows)


if __name__ == "__main__":
    df = run_transform()
    n = load(df)
    print("rows sent:", n)
