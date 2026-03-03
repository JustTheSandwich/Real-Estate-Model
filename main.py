from database.queries import get_modeling_dataset
from modeling.dataset_builder import build_features
from modeling.econometric_model import (run_price_regression, run_out_of_sample_forecast, simulate_rate_shock,)
from modeling.risk_model import run_risk_analysis
from modeling.diagnostics import (regression_diagnostics, logistic_diagnostics, granger_test, feature_importance,)
import statsmodels.api as sm


def main():
    df = get_modeling_dataset()
    df = build_features(df)

    price_model = run_price_regression(df)
    forecast_model, rmse = run_out_of_sample_forecast(df)
    risk_model = run_risk_analysis(df)
    granger_test(df)
    feature_importance(price_model)

    shock_preds = simulate_rate_shock(forecast_model, df, shock=1.0)
    print(f"Average Predicted Growth (After Shock): {shock_preds.mean():.3f} \n")


if __name__ == "__main__":
    main()
