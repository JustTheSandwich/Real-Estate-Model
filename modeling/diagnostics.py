import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

import statsmodels.api as sm
from statsmodels.stats.outliers_influence import variance_inflation_factor
from statsmodels.stats.diagnostic import het_breuschpagan
from statsmodels.stats.stattools import durbin_watson
from scipy import stats
from sklearn.metrics import (
    confusion_matrix,
    classification_report,
    roc_auc_score,
    roc_curve
)


# Regression Diagnostics (OLS Model)
def regression_diagnostics(model, df, feature_columns, target_column):
    # 1. R-squared
    print(f"\nR-squared: {model.rsquared:.4f}")
    print(f"Adj. R-squared: {model.rsquared_adj:.4f}")

    # 2. Durbin-Watson (Autocorrelation)
    dw = durbin_watson(model.resid)
    print(f"\nDurbin-Watson: {dw:.4f}")

    # 3. Breusch-Pagan (Heteroskedasticity)
    bp_test = het_breuschpagan(model.resid, model.model.exog)
    print("\nBreusch-Pagan Test:")
    print(f"Lagrange Multiplier p-value: {bp_test[1]:.6f}")

    # 4. Normality of residuals (Jarque-Bera)
    jb_test = stats.jarque_bera(model.resid)
    print("\nJarque-Bera Test:")
    print(f"JB p-value: {jb_test.pvalue:.6f}")

    # 5. Multicollinearity (VIF)
    print("\nVariance Inflation Factors (VIF):")
    X = df[feature_columns]
    X = sm.add_constant(X)

    vif_data = pd.DataFrame()
    vif_data["Feature"] = X.columns
    vif_data["VIF"] = [
        variance_inflation_factor(X.values, i)
        for i in range(X.shape[1])
    ]

    print(vif_data)

    # 6. Residual Plots
    plt.figure(figsize=(10, 5))
    sns.histplot(model.resid, kde=True)
    plt.title("Residual Distribution")
    plt.show()

    plt.figure(figsize=(10, 5))
    plt.scatter(model.fittedvalues, model.resid)
    plt.axhline(0, color="red", linestyle="--")
    plt.title("Residuals vs Fitted Values")
    plt.xlabel("Fitted")
    plt.ylabel("Residuals")
    plt.show()


# Logistic Risk Model Diagnostics
def logistic_diagnostics(model, X, y):
    # Predictions
    pred_probs = model.predict(X)
    preds = (pred_probs > 0.5).astype(int)

    # Confusion Matrix
    cm = confusion_matrix(y, preds)
    print("\nConfusion Matrix:")
    print(cm)

    # Classification Report
    print("\nClassification Report:")
    print(classification_report(y, preds))

    # ROC-AUC
    auc = roc_auc_score(y, pred_probs)
    print(f"\nROC-AUC Score: {auc:.4f}")

    # ROC Curve
    fpr, tpr, _ = roc_curve(y, pred_probs)

    plt.figure(figsize=(8, 6))
    plt.plot(fpr, tpr)
    plt.plot([0, 1], [0, 1], linestyle="--")
    plt.title("ROC Curve")
    plt.xlabel("False Positive Rate")
    plt.ylabel("True Positive Rate")
    plt.show()


# Time-Series Stationarity Check
def adf_stationarity_test(series, name="Series"):
    result = sm.tsa.stattools.adfuller(series.dropna())

    print(f"ADF Statistic: {result[0]:.6f}")
    print(f"p-value: {result[1]:.6f}")

    if result[1] < 0.05:
        print("Series is stationary.")
    else:
        print("Series is NOT stationary.")


# Correlation Matrix
def correlation_analysis(df, columns):
    corr = df[columns].corr()
    print(corr)

    plt.figure(figsize=(10, 8))
    sns.heatmap(corr, annot=True, cmap="coolwarm")
    plt.title("Correlation Matrix")
    plt.show()


# Macro Sensitivity (Elasticity)
def calculate_elasticity(model, feature_name):
    coef = model.params[feature_name]
    print(f"Elasticity of price growth w.r.t {feature_name}: {coef:.4f}")

    return coef



from statsmodels.tsa.stattools import grangercausalitytests


def granger_test(df, max_lag=4):
    print("\nGranger Causality Test (Mortgage → Price Growth)")
    grangercausalitytests(
        df[["price_growth", "real_mortgage_rate"]].dropna(),
        max_lag,
        verbose=True,
    )


def feature_importance(model):
    print("\nFeature Importance (Sorted Coefficients)")
    print(model.params.sort_values(ascending=False))
