# FinOpsFlow – Cloud Cost Intelligence & Unit Economics Engine

A beginner-friendly Data Analysis internship project scaffold for Weeks 3–4.

## Scope
- Week 3: DAU, daily cloud cost, cost per active user, unit-economics KPIs, Streamlit dashboard.
- Week 4: Isolation Forest anomaly detection and a Plotly Sankey cost-allocation diagram.
- Stack: Python, Pandas, DuckDB, Streamlit, Plotly, scikit-learn.

## Important data note
`data/cloud_usage.csv` is **synthetic sample data** created for development and testing. It is not real cloud billing or customer telemetry. Replace it with approved internship data if provided, and document the source.


## Windows setup

Open this folder in VS Code, then run these commands in the terminal one by one:

```powershell
py -m venv .venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python -m streamlit run app.py
If `py` is unavailable but `python` works, use `python` instead.

## Project files
- `app.py` – Streamlit dashboard entry point.
- `src/analysis.py` – Pandas/DuckDB metrics and anomaly detection.
- `src/sankey.py` – Sankey chart.
- `data/cloud_usage.csv` – synthetic daily service usage and costs.
- `docs/PROJECT_PLAN.md` – implementation and validation checklist.
- `docs/FINAL_PRESENTATION_OUTLINE.md` – suggested final presentation structure.

## Metric definitions
- DAU: distinct active users on a calendar date.
- Daily cloud cost: sum of service cost for that date.
- Cost per active user: daily cloud cost / DAU. If DAU is zero, return null rather than divide by zero.
- Anomaly: Isolation Forest flag; `-1` means flagged, `1` means not flagged. It is a statistical signal, not proof of a billing error.

## Git
Initialize Git and commit only real work you have completed. Do not backdate commits or claim work that was not done.
