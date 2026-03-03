import statsmodels.api as sm
import numpy as np
from sklearn.metrics import roc_auc_score


def run_risk_analysis(df):
    y = df["downside_risk"]
    X = df[
        [
            "real_mortgage_rate",
            "lag_unemployment",
            "lag_mortgage",
            "rolling_volatility",
        ]
    ]

    X = sm.add_constant(X)
    model = sm.Logit(y, X).fit()
    print(model.summary())

    probs = model.predict(X)
    auc = roc_auc_score(y, probs)

    print(f"ROC-AUC Score: {auc:.3f} \n")
    return model
