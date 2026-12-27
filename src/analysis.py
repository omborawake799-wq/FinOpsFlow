from pathlib import Path
import duckdb
import pandas as pd
from sklearn.ensemble import IsolationForest

REQUIRED_COLUMNS = {"date", "user_id", "service", "cost_usd", "usage_units"}

def load_data(path: str | Path) -> pd.DataFrame:
    df = pd.read_csv(path, parse_dates=["date"])
    missing = REQUIRED_COLUMNS - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")
    df["cost_usd"] = pd.to_numeric(df["cost_usd"], errors="raise")
    df["usage_units"] = pd.to_numeric(df["usage_units"], errors="raise")
    return df

def daily_metrics(df: pd.DataFrame) -> pd.DataFrame:
    # DuckDB performs the aggregation; Pandas handles the returned result.
    con = duckdb.connect(database=":memory:")
    con.register("usage", df)
    result = con.execute("""
        SELECT CAST(date AS DATE) AS date,
               COUNT(DISTINCT user_id) AS dau,
               SUM(cost_usd) AS daily_cost_usd,
               SUM(usage_units) AS usage_units
        FROM usage
        GROUP BY CAST(date AS DATE)
        ORDER BY date
    """).df()
    con.close()
    result["date"] = pd.to_datetime(result["date"])
    result["cost_per_active_user"] = result["daily_cost_usd"].div(
        result["dau"].where(result["dau"] != 0)
    )
    return result

def detect_anomalies(metrics: pd.DataFrame, contamination: float = 0.05) -> pd.DataFrame:
    if len(metrics) < 10:
        out = metrics.copy()
        out["anomaly"] = 1
        out["anomaly_score"] = 0.0
        return out
    features = metrics[["daily_cost_usd", "dau", "usage_units", "cost_per_active_user"]].copy()
    features = features.fillna(features.median(numeric_only=True)).fillna(0)
    model = IsolationForest(
        n_estimators=200, contamination=contamination, random_state=42
    )
    out = metrics.copy()
    out["anomaly"] = model.fit_predict(features)
    out["anomaly_score"] = model.decision_function(features)
    return out
