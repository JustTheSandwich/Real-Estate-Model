import numpy as np
import statsmodels.api as sm
import statsmodels.formula.api as smf
from sklearn.metrics import mean_squared_error


FEATURES = [
    "lag_price_growth",
    "real_mortgage_rate",
    "lag_unemployment",
    "lag_mortgage",
    "median_income"
]


def run_price_regression(df):
    model = smf.ols(
        formula="""
        price_growth ~ 
        lag_price_growth +
        real_mortgage_rate +
        lag_unemployment +
        lag_mortgage +
        median_income +
        C(zip_code)
        """,
        data=df
    ).fit(cov_type="HAC", cov_kwds={"maxlags": 12})

    print(model.summary())
    return model


def run_out_of_sample_forecast(df):
    df = df.sort_values("date")

    split = int(len(df) * 0.8)
    train = df.iloc[:split]
    test = df.iloc[split:]

    X_train = sm.add_constant(train[FEATURES])
    y_train = train["price_growth"]
    X_test = sm.add_constant(test[FEATURES])
    y_test = test["price_growth"]

    model = sm.OLS(y_train, X_train).fit()
    preds = model.predict(X_test)

    rmse = np.sqrt(mean_squared_error(y_test, preds))
    print(f"Out-of-Sample RMSE: {rmse:.3f} \n")
    return model, rmse


def simulate_rate_shock(model, df, shock=1.0):
    df_copy = df.copy()
    df_copy["real_mortgage_rate"] += shock

    X = sm.add_constant(df_copy[FEATURES])
    predictions = model.predict(X)
    return predictions
