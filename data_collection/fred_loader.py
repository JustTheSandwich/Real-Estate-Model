from fredapi import Fred
import pandas as pd
from database.db_connection import get_engine

def load_fred_to_sql(api_key):
    fred = Fred(api_key=api_key)

    mortgage = fred.get_series("MORTGAGE30US")
    fedfunds = fred.get_series("FEDFUNDS")
    unemployment = fred.get_series("TXUR")
    cpi = fred.get_series("CPIAUCSL")

    df = pd.DataFrame({
        "mortgage_rate": mortgage,
        "fed_funds_rate": fedfunds,
        "unemployment_rate": unemployment,
        "inflation": cpi.pct_change(12)

    }).dropna()

    df.index.name = "date"
    df.reset_index(inplace=True)

    engine = get_engine()
    df.to_sql("macro_indicators", engine, if_exists="replace", index=False)
