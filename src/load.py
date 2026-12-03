import json
import psycopg2

DB_CONFIG = {
    "host": "localhost",
    "port": 5432,
    "dbname": "weather",
    "user": "de_user",
    "password": "de_pass",
}

UPSERT_SQL = """
INSERT INTO weather_daily (city, obs_date, max_temp, min_temp, precip_mm)
VALUES (%(city)s, %(obs_date)s, %(max_temp)s, %(min_temp)s, %(precip_mm)s)
ON CONFLICT (city, obs_date) DO UPDATE SET
    max_temp  = EXCLUDED.max_temp,
    min_temp  = EXCLUDED.min_temp,
    precip_mm = EXCLUDED.precip_mm,
    loaded_at = now();
"""
RAW_SQL = """
INSERT INTO raw_weather (city, start_date, end_date, payload)
VALUES (%s, %s, %s, %s);
"""


def load_raw(city, start_date, end_date, raw):
    conn = psycopg2.connect(**DB_CONFIG)
    try:
        with conn:
            with conn.cursor() as cur:
                cur.execute(RAW_SQL, (city, start_date, end_date, json.dumps(raw)))
    finally:
        conn.close()

def load_rows(rows):
    conn = psycopg2.connect(**DB_CONFIG)
    try:
        with conn:
            with conn.cursor() as cur:
                cur.executemany(UPSERT_SQL, rows)
    finally:
        conn.close()
    return len(rows)


if __name__ == "__main__":
    from extract import fetch_weather
    from transform import transform_weather

    raw = fetch_weather(19.076, 72.8777, "2026-11-01", "2026-11-07")
    rows = transform_weather("Mumbai", raw)
    print(f"Loaded {load_rows(rows)} rows")