# FinOpsFlow implementation plan

## Week 3 – Unit economics and dashboard
- [ ] Validate data types, missing values, duplicates, and date coverage.
- [ ] Define an active user consistently (at least one recorded usage event on a date).
- [ ] Calculate DAU as distinct users per day.
- [ ] Aggregate daily cloud cost by date.
- [ ] Calculate cost per active user = daily cost / DAU.
- [ ] Validate calculations manually for at least two dates.
- [ ] Build Streamlit KPI and trend views.
- [ ] Record assumptions and limitations.

## Week 4 – Anomaly detection and cost flow
- [ ] Explain Isolation Forest and the selected input features.
- [ ] Fit model on daily metrics; use a fixed random seed for reproducibility.
- [ ] Review flagged dates against raw records; do not label every flag as an error.
- [ ] Explain contamination setting and its effect.
- [ ] Build Sankey flow from total cloud cost to service categories.
- [ ] Validate Sankey link totals against total dataset cost.

## Quality checks
- [ ] Clearly label synthetic vs approved real data.
- [ ] Check zero-DAU division handling.
- [ ] Check date parsing, nulls, negative costs, and duplicate records.
- [ ] Capture genuine screenshots of the working dashboard.
- [ ] Commit actual completed work with meaningful messages.
- [ ] Update README with environment, run instructions, metric definitions, results, and limitations.
- [ ] Prepare final presentation using measured results, not invented claims.
