import pandas as pd
from database.db_connection import get_engine

ZILLOW_URL = "https://files.zillowstatic.com/research/public_csvs/zhvi/Zip_zhvi_uc_sfr_tier_0.33_0.67_sm_sa_month.csv"

def load_zillow_to_sql():
    df = pd.read_csv(ZILLOW_URL)

    df = df[(df["State"] == "TX") & 
            (df["Metro"].str.contains("Dallas-Fort Worth", na=False))]

    df = df.melt(
        id_vars=["RegionName"],
        var_name="date",
        value_name="zhvi"
    )

    df.rename(columns={"RegionName": "zip_code"}, inplace=True)
    df["date"] = pd.to_datetime(df["date"])

    engine = get_engine()
    df.to_sql("zip_prices", engine, if_exists="append", index=False)
