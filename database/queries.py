import pandas as pd
from sqlalchemy import text
from database.db_connection import get_engine


# Full Modeling Dataset (Primary Query)
def get_modeling_dataset(start_date=None, end_date=None):
    engine = get_engine()

    base_query = """
    SELECT 
        p.zip_code,
        p.date,
        p.zhvi,
        m.mortgage_rate,
        m.fed_funds_rate,
        m.inflation_rate,
        m.unemployment_rate,
        d.population,
        d.median_income
    FROM zip_prices p
    JOIN macro_indicators m
        ON p.date = m.date
    LEFT JOIN demographics d
        ON p.zip_code = d.zip_code
    """

    conditions = []
    params = {}

    if start_date:
        conditions.append("p.date >= :start_date")
        params["start_date"] = start_date

    if end_date:
        conditions.append("p.date <= :end_date")
        params["end_date"] = end_date

    if conditions:
        base_query += " WHERE " + " AND ".join(conditions)

    base_query += " ORDER BY p.zip_code, p.date"

    df = pd.read_sql(text(base_query), engine, params=params)
    return df


# Get ZIP Price History
def get_zip_price_history(zip_code):
    engine = get_engine()

    query = """
    SELECT date, zhvi
    FROM zip_prices
    WHERE zip_code = :zip_code
    ORDER BY date
    """

    df = pd.read_sql(text(query), engine, params={"zip_code": zip_code})
    return df


# Get Macro Time Series
def get_macro_trends():
    engine = get_engine()

    query = """
    SELECT *
    FROM macro_indicators
    ORDER BY date
    """

    df = pd.read_sql(query, engine)
    return df


# Get Demographic Snapshot
def get_demographics_snapshot(year=None):
    engine = get_engine()

    query = "SELECT * FROM demographics"

    params = {}

    if year:
        query += " WHERE year = :year"
        params["year"] = year

    df = pd.read_sql(text(query), engine, params=params)
    return df


# Compute Average ZIP Growth Rates (SQL-Level)
def get_average_zip_growth():
    engine = get_engine()

    query = """
    WITH growth_calc AS (
        SELECT
            zip_code,
            date,
            zhvi,
            LAG(zhvi) OVER (PARTITION BY zip_code ORDER BY date) AS prev_price
        FROM zip_prices
    )
    SELECT
        zip_code,
        AVG((zhvi - prev_price) / prev_price) AS avg_growth
    FROM growth_calc
    WHERE prev_price IS NOT NULL
    GROUP BY zip_code
    ORDER BY avg_growth DESC
    """

    df = pd.read_sql(query, engine)
    return df


# Identify High-Risk Periods (Macro Conditions)
def get_high_risk_periods():
    engine = get_engine()

    query = """
    SELECT
        date,
        mortgage_rate,
        unemployment_rate,
        inflation_rate
    FROM macro_indicators
    WHERE mortgage_rate > (
        SELECT AVG(mortgage_rate) FROM macro_indicators
    )
    AND unemployment_rate > (
        SELECT AVG(unemployment_rate) FROM macro_indicators
    )
    ORDER BY date
    """

    df = pd.read_sql(query, engine)
    return df


# Summary Statistics for Report
def get_summary_statistics():
    engine = get_engine()

    query = """
    SELECT
        COUNT(DISTINCT zip_code) AS total_zips,
        MIN(date) AS earliest_date,
        MAX(date) AS latest_date,
        AVG(zhvi) AS avg_price
    FROM zip_prices
    """

    df = pd.read_sql(query, engine)
    return df


# Correlation Data Pull (SQL-Optimized)
def get_macro_price_joined():
    engine = get_engine()

    query = """
    SELECT
        p.date,
        AVG(p.zhvi) AS avg_price,
        m.mortgage_rate,
        m.unemployment_rate,
        m.inflation_rate
    FROM zip_prices p
    JOIN macro_indicators m
        ON p.date = m.date
    GROUP BY p.date, m.mortgage_rate, m.unemployment_rate, m.inflation_rate
    ORDER BY p.date
    """

    df = pd.read_sql(query, engine)
    return df
