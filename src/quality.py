import logging

logger = logging.getLogger(__name__)

MIN_TEMP_C = -50
MAX_TEMP_C = 60


class DataQualityError(Exception):
    """Raised when data fails a quality check."""


def check_rows(city, rows):
    if len(rows) == 0:
        raise DataQualityError(f"{city}: no rows returned")

    for row in rows:
        day = row["obs_date"]
        tmax = row["max_temp"]
        tmin = row["min_temp"]
        rain = row["precip_mm"]

        if day is None:
            raise DataQualityError(f"{city}: row with missing date")

        for name, value in (("max_temp", tmax), ("min_temp", tmin)):
            if value is not None and not (MIN_TEMP_C <= value <= MAX_TEMP_C):
                raise DataQualityError(f"{city} {day}: {name}={value} is out of range")

        if tmax is not None and tmin is not None and tmin > tmax:
            raise DataQualityError(f"{city} {day}: min_temp {tmin} is above max_temp {tmax}")

        if rain is not None and rain < 0:
            raise DataQualityError(f"{city} {day}: negative rainfall {rain}")

    logger.info("%s: quality checks passed (%d rows)", city, len(rows))