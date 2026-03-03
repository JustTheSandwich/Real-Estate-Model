import requests
import pandas as pd
from database.db_connection import get_engine

def load_census_to_sql(api_key):
    url = f"https://api.census.gov/data/2024/acs/acs5?get=B01003_001E,B19013_001E&for=zip%20code%20tabulation%20area:*&key={api_key}"

    response = requests.get(url)
    data = response.json()

    df = pd.DataFrame(data[1:], columns=data[0])

    df.rename(columns={
        "zip code tabulation area": "zip_code",
        "B01003_001E": "population",
        "B19013_001E": "median_income"
    }, inplace=True)

    df["year"] = 2024

    engine = get_engine()
    df.to_sql("demographics", engine, if_exists="replace", index=False)
