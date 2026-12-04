from datetime import date

from transform import transform_weather, to_float


def make_raw():
    return {
        "daily": {
            "time": ["2026-11-01", "2026-11-02"],
            "temperature_2m_max": [33.2, None],
            "temperature_2m_min": [26.9, 26.7],
            "precipitation_sum": [0.0, 0.3],
        }
    }


def test_one_row_per_day():
    rows = transform_weather("Mumbai", make_raw())
    assert len(rows) == 2


def test_row_values_and_types():
    row = transform_weather("Mumbai", make_raw())[0]
    assert row["city"] == "Mumbai"
    assert row["obs_date"] == date(2026, 11, 1)
    assert row["max_temp"] == 33.2


def test_missing_value_becomes_none():
    rows = transform_weather("Mumbai", make_raw())
    assert rows[1]["max_temp"] is None


def test_city_name_is_trimmed():
    rows = transform_weather("  Mumbai ", make_raw())
    assert rows[0]["city"] == "Mumbai"


def test_to_float_handles_none():
    assert to_float(None) is None
    assert to_float("3.5") == 3.5