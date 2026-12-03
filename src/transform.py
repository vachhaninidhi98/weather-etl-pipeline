from datetime import date


def to_float(value):
    """Return the value as a number, or None if it is missing."""
    if value is None:
        return None
    return float(value)


def transform_weather(city, raw):
    daily = raw["daily"]
    rows = []
    for day, tmax, tmin, rain in zip(
        daily["time"],
        daily["temperature_2m_max"],
        daily["temperature_2m_min"],
        daily["precipitation_sum"],
    ):
        if day is None:
            continue
        rows.append({
            "city": city.strip(),
            "obs_date": date.fromisoformat(day),
            "max_temp": to_float(tmax),
            "min_temp": to_float(tmin),
            "precip_mm": to_float(rain),
        })
    return rows


if __name__ == "__main__":
    from extract import fetch_weather

    raw = fetch_weather(19.076, 72.8777, "2026-11-01", "2026-11-07")
    for row in transform_weather("Mumbai", raw):
        print(row)