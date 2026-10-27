# NIDS Socioeconomic Wellbeing Analysis

A portfolio-grade data engineering and analysis project examining
**household socioeconomic wellbeing in South Africa** using the
National Income Dynamics Study (NIDS), Waves 1–5 (2008–2017).

Per-capita household expenditure is used as a proxy for material
wellbeing. The project demonstrates a **scalable multi-wave
analytical pipeline** producing longitudinal insights into
inequality, distributional dynamics, and urban-rural gaps.

---

## Key Findings

- Median household expenditure **declines between Wave 1 and
  Wave 3** before stabilising — reflecting real hardship for
  the majority of South African households post-2008.
- The **mean-median gap widens over time**, indicating that
  economic gains in later waves are concentrated at the top.
- The **urban-rural expenditure gap persists** across all five
  waves with no meaningful convergence.
- Expenditure distributions remain **highly right-skewed**
  across all waves — structural inequality is a persistent
  feature, not a temporary condition.

---

## Project Structure
```
nids-socioeconomic-analysis/
│
├── data/                    ← NIDS .dta files (not committed)
│   ├── wave1/
│   ├── wave2/ ... wave5/
│
├── notebooks/
│   └── nids_socioeconomic_analysis.ipynb
│
├── src/                     ← Reusable Python modules
│   ├── loader.py            ← Wave loading and cleaning
│   ├── features.py          ← Feature engineering
│   └── visualise.py         ← Chart generation
│
├── outputs/                 ← Saved charts (committed)
│   ├── wave1_distribution.png
│   ├── wave1_urban_rural_gap.png
│   ├── wave1_provincial.png
│   ├── multiwave_trend.png
│   ├── multiwave_distribution.png
│   ├── multiwave_urban_rural_trend.png
│   └── wave_summary_statistics.csv
│
├── reports/
│   └── findings_summary.md
│
├── run_analysis.py          ← Single script to run everything
├── requirements.txt
└── .gitignore
```

---

## Sample Outputs

### Mean vs Median Expenditure Over Time
![Multiwave Trend](outputs/multiwave_trend.png)

### Urban–Rural Gap Over Time
![Urban Rural Trend](outputs/multiwave_urban_rural_trend.png)

### Provincial Comparison (Wave 1)
![Provincial](outputs/wave1_provincial.png)

---

## How to Run
```bash
# 1. Clone the repo
git clone https://github.com/Sinothando-Mthombeni/nids-socioeconomic-analysis.git
cd nids-socioeconomic-analysis

# 2. Install dependencies
pip install -r requirements.txt

# 3. Place NIDS .dta files into data/waveX/ directories
#    Data available from: https://www.datafirst.uct.ac.za/

# 4. Run the full pipeline
python run_analysis.py

# 5. Or explore interactively
jupyter notebook notebooks/nids_socioeconomic_analysis.ipynb
```

---

## Tech Stack

| Layer | Tools |
|---|---|
| Language | Python 3.9+ |
| Data Processing | Pandas, NumPy |
| Visualisation | Matplotlib, Seaborn |
| Pipeline | Modular src/ package |
| Environment | Jupyter, VS Code |

---

## Data Source

National Income Dynamics Study (NIDS), Southern Africa Labour
and Development Research Unit (SALDRU), University of Cape Town.
Available via DataFirst: https://www.datafirst.uct.ac.za/

*Data files are not committed to this repository due to
data use agreement restrictions.*

---

## About This Project

This analysis builds on work completed during my BSc in
Information Technology at North-West University. The original
single-notebook analysis was refactored into a modular,
production-style pipeline to demonstrate software engineering
discipline alongside data analysis capability.