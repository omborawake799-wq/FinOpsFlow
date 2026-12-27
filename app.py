from pathlib import Path
import streamlit as st
import pandas as pd
from src.analysis import load_data, daily_metrics, detect_anomalies
from src.sankey import make_sankey

st.set_page_config(page_title="FinOpsFlow", page_icon="☁️", layout="wide")
st.title("FinOpsFlow")
st.caption("Cloud Cost Intelligence & Unit Economics Engine")

DATA_PATH = Path(__file__).parent / "data" / "cloud_usage.csv"
df = load_data(DATA_PATH)
metrics = daily_metrics(df)
scored = detect_anomalies(metrics)

c1, c2, c3 = st.columns(3)
c1.metric("Total cloud cost", f"${df['cost_usd'].sum():,.2f}")
c2.metric("Total active user-days", f"{metrics['dau'].sum():,}")
latest = metrics.dropna(subset=["cost_per_active_user"]).tail(1)
c3.metric("Latest cost / active user",
          f"${latest['cost_per_active_user'].iloc[0]:,.4f}" if not latest.empty else "N/A")

st.subheader("Week 3 – Unit economics")
st.line_chart(metrics.set_index("date")[["dau"]])
st.line_chart(metrics.set_index("date")[["daily_cost_usd", "cost_per_active_user"]])
st.dataframe(metrics, use_container_width=True)

st.subheader("Week 4 – Anomaly detection")
st.caption("Isolation Forest flags unusual daily cost/usage patterns for investigation.")
st.dataframe(scored[scored["anomaly"] == -1], use_container_width=True)
st.plotly_chart(make_sankey(df), use_container_width=True)

with st.expander("Data preview"):
    st.dataframe(df.head(30), use_container_width=True)
