import pytest

from quality import check_rows, DataQualityError


def good_row(**changes):
    row = {
        "city": "Mumbai",
        "obs_date": "2026-11-01",
        "max_temp": 33.0,
        "min_temp": 26.0,
        "precip_mm": 0.0,
    }
    row.update(changes)
    return row


def test_good_data_passes():
    check_rows("Mumbai", [good_row()])


def test_empty_rows_rejected():
    with pytest.raises(DataQualityError):
        check_rows("Mumbai", [])


def test_missing_date_rejected():
    with pytest.raises(DataQualityError):
        check_rows("Mumbai", [good_row(obs_date=None)])


def test_impossible_temperature_rejected():
    with pytest.raises(DataQualityError):
        check_rows("Mumbai", [good_row(max_temp=500)])


def test_min_above_max_rejected():
    with pytest.raises(DataQualityError):
        check_rows("Mumbai", [good_row(min_temp=40, max_temp=30)])


def test_negative_rain_rejected():
    with pytest.raises(DataQualityError):
        check_rows("Mumbai", [good_row(precip_mm=-1)])