CREATE TABLE IF NOT EXISTS weather_daily (
    city        TEXT NOT NULL,
    obs_date    DATE NOT NULL,
    max_temp    NUMERIC(5,2),
    min_temp    NUMERIC(5,2),
    precip_mm   NUMERIC(7,2),
    loaded_at   TIMESTAMPTZ NOT NULL DEFAULT now(),
    PRIMARY KEY (city, obs_date)
);