from extract import fetch_weather
from transform import transform_weather
from load import load_rows, load_raw

CITIES = {
    "Mumbai": (19.076, 72.8777),
    "Delhi": (28.6139, 77.2090),
    "Bengaluru": (12.9716, 77.5946),
    "Chennai": (13.0827, 80.2707),
    "Ahmedabad": (23.0225, 72.5714),
}


def run_pipeline(start_date, end_date):
    total = 0
    for city, (lat, lon) in CITIES.items():
        raw = fetch_weather(lat, lon, start_date, end_date)
        load_raw(city, start_date, end_date, raw)
        rows = transform_weather(city, raw)
        total += load_rows(rows)
        print(f"{city}: {len(rows)} rows")
    return total


if __name__ == "__main__":
    total = run_pipeline("2026-11-01", "2026-11-30")
    print(f"Done. {total} rows loaded.")