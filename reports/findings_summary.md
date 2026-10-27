# Key Findings — NIDS Socioeconomic Wellbeing Analysis

## Overview
This report summarises findings from a longitudinal analysis of
household per-capita expenditure across five waves of the National
Income Dynamics Study (NIDS), covering 2008 to 2017.

---

## Wave 1 (2008) — Baseline Snapshot

- Household per-capita expenditure is **highly right-skewed**,
  with a small number of high-expenditure households pulling
  the mean significantly above the median.
- **Urban households** show consistently higher expenditure
  than rural households, with the gap visible across all
  quartiles — not just at the extremes.
- **Provincial inequality** is significant. Western Cape and
  Gauteng show the highest median expenditure. Limpopo and
  Eastern Cape show the lowest.

---

## Multi-Wave Trends (2008–2017)

- **Median expenditure declines** between Wave 1 and Wave 3
  before stabilising, suggesting real material hardship for
  the majority of households during this period.
- **Mean expenditure** rises in later waves, but this is driven
  by gains at the top of the distribution — the mean-median
  gap widens over time, indicating **uneven recovery**.
- The **urban-rural gap persists** across all waves. Rural
  median expenditure remains consistently below urban levels
  with no meaningful convergence observed.
- Expenditure distributions remain **wide and right-skewed**
  across all waves, confirming that structural inequality
  is a persistent feature of the South African household
  economy — not a transient condition.

---

## Limitations

- Expenditure is a proxy for wellbeing — it does not capture
  debt, asset ownership, or income volatility.
- Inflation is not adjusted across waves — nominal values
  are compared, so trends should be interpreted directionally.
- Survey attrition across waves means the panel is not
  perfectly balanced longitudinally.

---

## Technical Notes

- All cleaning and feature engineering was applied identically
  across waves using modular functions in `src/loader.py`
  and `src/features.py`.
- Outlier capping at the 95th–99th percentile was applied
  for visualisation only — not for summary statistics.