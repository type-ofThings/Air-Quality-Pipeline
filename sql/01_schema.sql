CREATE SCHEMA IF NOT EXISTS clean;
CREATE SCHEMA IF NOT EXISTS mart;
CREATE TABLE IF NOT EXISTS clean.air_quality_weather (
    city TEXT NOT NULL,
    observed_at TIMESTAMP NOT NULL,
    pm2_5 DOUBLE PRECISION,
    pm10 DOUBLE PRECISION,
    nitrogen_dioxide DOUBLE PRECISION,
    ozone DOUBLE PRECISION,
    us_aqi INTEGER,
    temperature_2m DOUBLE PRECISION,
    relative_humidity_2m INTEGER,
    wind_speed_10m DOUBLE PRECISION,
    precipitation DOUBLE PRECISION,
    loaded_at TIMESTAMP DEFAULT now(),
    PRIMARY KEY (city, observed_at)
);