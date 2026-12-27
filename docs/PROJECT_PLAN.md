# FinOpsFlow implementation plan

## Week 3 – Unit economics and dashboard
- [x] Validate data types, missing values, duplicates, and date coverage.
- [x] Define an active user consistently (at least one recorded usage event on a date).
- [x] Calculate DAU as distinct users per day.
- [x] Aggregate daily cloud cost by date.
- [x] Calculate cost per active user = daily cost / DAU.
- [x] Validate calculations manually for at least two dates.
- [x] Build Streamlit KPI and trend views.
- [ ] Record assumptions and limitations.

## Week 4 – Anomaly detection and cost flow
- [x] Explain Isolation Forest and the selected input features.
- [x] Fit model on daily metrics; use a fixed random seed for reproducibility.
- [x] Review flagged dates against raw records; do not label every flag as an error.
- [x] Explain contamination setting and its effect.
- [x] Build Sankey flow from total cloud cost to service categories.
- [x] Validate Sankey link totals against total dataset cost.

## Quality checks
- [x] Clearly label synthetic vs approved real data.
- [] Check zero-DAU division handling.
- [x] Check date parsing, nulls, negative costs, and duplicate records.
- [x] Capture genuine screenshots of the working dashboard.
- [ ] Commit actual completed work with meaningful messages.
- [ ] Update README with environment, run instructions, metric definitions, results, and limitations.
- [ ] Prepare final presentation using measured results, not invented claims.
