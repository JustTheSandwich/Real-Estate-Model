import pandas as pd
import numpy as np


def build_features(df: pd.DataFrame) -> pd.DataFrame:
    df = df.sort_values(["zip_code", "date"])

    # Core Growth Metric
    df["price_growth"] = df.groupby("zip_code")["zhvi"].pct_change()

    # Lagged Features (Time-Series Structure)
    df["lag_price_growth"] = df.groupby("zip_code")["price_growth"].shift(1)
    df["lag_unemployment"] = df["unemployment_rate"].shift(1)
    df["lag_mortgage"] = df["mortgage_rate"].shift(1)

    # Real Mortgage Rate (Inflation Adjusted)
    df["real_mortgage_rate"] = df["mortgage_rate"] - df["inflation_rate"]

    # Income Affordability
    df["income_price_ratio"] = df["median_income"] / df["zhvi"]

    # Rolling 12-Month Volatility (Investment Risk)
    df["rolling_volatility"] = (
        df.groupby("zip_code")["price_growth"]
        .rolling(12)
        .std()
        .reset_index(level=0, drop=True)
    )

    # Downside Risk Definition (REAL risk metric)
    df["downside_risk"] = (df["price_growth"] < 0).astype(int)

    # Macro Risk Index (Continuous Risk Factor)
    df["macro_risk_index"] = (
        df["real_mortgage_rate"] * 0.4
        + df["unemployment_rate"] * 0.3
        - df["income_price_ratio"] * 0.3
    )

    df = df.dropna()
    return df
