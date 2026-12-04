# Weather ETL Pipeline

A batch ETL pipeline that pulls daily weather data for 5 Indian cities from the
free Open-Meteo API, cleans it, checks its quality, and loads it into PostgreSQL.

## Architecture

```
Open-Meteo API -> extract.py -> raw_weather (untouched JSON)
                      |
                 transform.py -> quality.py -> load.py -> weather_daily (clean table)
```

## Tech stack

Python, PostgreSQL 16, Docker, pytest, Git

## Project structure

```
src/        extract.py, transform.py, quality.py, load.py, main.py
sql/        create_tables.sql
tests/      test_transform.py, test_quality.py
```

## How to run

1. Start PostgreSQL:
   ```
   docker compose up -d
   ```
2. Create the tables:
   ```
   Get-Content sql/create_tables.sql | docker exec -i de_postgres psql -U de_user -d weather
   ```
3. Install dependencies:
   ```
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   python -m pip install -r requirements.txt
   ```
4. Run the pipeline:
   ```
   python src/main.py
   ```
5. Run the tests:
   ```
   python -m pytest
   ```

## Design decisions

- **Retries with exponential backoff** when the API call fails.
- **Raw layer:** the untouched API response is saved, so data can be reprocessed without calling the API again.
- **Idempotent loads:** a primary key on `(city, obs_date)` and `INSERT ... ON CONFLICT DO UPDATE` mean re-running the pipeline never creates duplicates.
- **Data quality checks** stop bad data (missing dates, impossible temperatures, negative rainfall) before it reaches the clean table.
- **Logging** instead of print statements, with timestamps and levels.
- **Unit tests** cover the transform and quality logic using fake data.

## What I would improve

- Move database credentials into environment variables.
- Schedule the pipeline to run daily (for example with Airflow).
- Load only new dates instead of a fixed date range.
- Add a dashboard on top of the clean table.