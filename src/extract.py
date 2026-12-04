import logging
import time
import requests

logger = logging.getLogger(__name__)

URL = "https://archive-api.open-meteo.com/v1/archive"


def fetch_weather(lat, lon, start_date, end_date, retries=3):
    params = {
        "latitude": lat,
        "longitude": lon,
        "start_date": start_date,
        "end_date": end_date,
        "daily": "temperature_2m_max,temperature_2m_min,precipitation_sum",
        "timezone": "Asia/Kolkata",
    }
    for attempt in range(1, retries + 1):
        try:
            response = requests.get(URL, params=params, timeout=30)
            response.raise_for_status()
            return response.json()
        except requests.RequestException as error:
            logger.warning("Attempt %d/%d failed: %s", attempt, retries, error)
            if attempt == retries:
                raise
            time.sleep(2 ** attempt)


if __name__ == "__main__":
    data = fetch_weather(19.076, 72.8777, "2026-11-01", "2026-11-07")
    print(data["daily"])