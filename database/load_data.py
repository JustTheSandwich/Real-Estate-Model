import pandas as pd
import numpy as np
from sqlalchemy import text
from database.db_connection import get_engine

from data_collection.zillow_loader import load_zillow_to_sql
from data_collection.fred_loader import load_fred_to_sql
from data_collection.census_loader import load_census_to_sql


# Create Tables If They Don't Exist

def create_tables():
    engine = get_engine()

    schema_sql = """
    CREATE TABLE IF NOT EXISTS zip_prices (
        zip_code VARCHAR(10),
        date DATE,
        zhvi NUMERIC,
        PRIMARY KEY (zip_code, date)
    );

    CREATE TABLE IF NOT EXISTS macro_indicators (
        date DATE PRIMARY KEY,
        mortgage_rate NUMERIC,
        fed_funds_rate NUMERIC,
        inflation_rate NUMERIC,
        unemployment_rate NUMERIC
    );

    CREATE TABLE IF NOT EXISTS demographics (
        zip_code VARCHAR(10),
        year INT,
        population INT,
        median_income NUMERIC,
        PRIMARY KEY (zip_code, year)
    );
    """

    with engine.connect() as conn:
        conn.execute(text(schema_sql))
        conn.commit()

# Load Zillow Data (DFW ZIP-Level)
def load_zillow():
    load_zillow_to_sql()

# Load FRED Macro Data
def load_macro(api_key):
    load_fred_to_sql(api_key)

# Load Census Demographic Data
def load_demographics(api_key):
    load_census_to_sql(api_key)

# Clean Duplicate Records (Safety Layer)
def remove_duplicates():
    engine = get_engine()

    duplicate_cleanup_sql = """
    DELETE FROM zip_prices a
    USING zip_prices b
    WHERE a.ctid < b.ctid
    AND a.zip_code = b.zip_code
    AND a.date = b.date;
    """

    with engine.connect() as conn:
        conn.execute(text(duplicate_cleanup_sql))
        conn.commit()

# Validate Row Counts
def validate_data():
    engine = get_engine()
    tables = ["zip_prices", "macro_indicators", "demographics"]

    for table in tables:
        query = f"SELECT COUNT(*) FROM {table};"
        count = pd.read_sql(query, engine).iloc[0, 0]
        print(f"{table}: {count} rows")


# Master Load Function
def run_full_load(fred_api_key, census_api_key):
    create_tables()

    load_zillow()
    load_macro(fred_api_key)
    load_demographics(census_api_key)

    remove_duplicates()
    validate_data()