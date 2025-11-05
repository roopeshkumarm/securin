from fastapi import APIRouter, HTTPException
from app.db import get_connection
from sqlalchemy import text

router = APIRouter()

@router.get("/weather")
def get_weather_by_date(date: str):
    """Fetch weather details for a specific date"""
    query = text("SELECT date, _tempm AS temperature, _hum AS humidity, _pressurem AS pressure FROM weather WHERE date = :date")
    with get_connection() as conn:
        result = conn.execute(query, {"date": date}).fetchone()

    if result is None:
        raise HTTPException(status_code=404, detail="No data found for that date")

    return dict(result._mapping)

@router.get("/stats/temps")
def get_temp_stats(year: int):
    """Fetch min, median, and max temperature for each month in a given year"""
    query = text("""
        SELECT month,
               MIN(_tempm) AS min_temp,
               AVG(_tempm) AS median_temp,
               MAX(_tempm) AS max_temp
        FROM weather
        WHERE year = :year
        GROUP BY month
        ORDER BY month
    """)
    with get_connection() as conn:
        rows = conn.execute(query, {"year": year}).fetchall()

    if not rows:
        raise HTTPException(status_code=404, detail="No data found for that year")

    return {r.month: {"min": r.min_temp, "median": r.median_temp, "max": r.max_temp} for r in rows}


@router.get("/dates")
def get_all_dates():
    """Fetch all available dates in the weather dataset"""
    query = text("SELECT DISTINCT date FROM weather ORDER BY date")
    with get_connection() as conn:
        rows = conn.execute(query).fetchall()

    if not rows:
        raise HTTPException(status_code=404, detail="No dates found")

    return [r.date for r in rows]
