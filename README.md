# Socio-Economic Wellbeing Analysis Using NIDS (South Africa)

## Project Overview

This project presents a high-quality, portfolio-ready data visualisation and analysis of **household socio-economic wellbeing in South Africa** using the **National Income Dynamics Study (NIDS)**. The analysis focuses on **household expenditure per capita** as a proxy for material wellbeing and examines how this indicator evolves **across multiple survey waves**.

Rather than analysing each wave in isolation, the project demonstrates a **scalable multi-wave analytical pipeline**, enabling longitudinal insights into inequality, distributional dynamics, and economic trends.

This project is designed to showcase strong skills in **data wrangling, exploratory data analysis, and statistical visualisation**, using real-world, nationally representative survey data.

---

## Dataset

* **Source:** National Income Dynamics Study (NIDS), South Africa
* **Unit of analysis:** Household
* **Waves used:** Wave 1–Wave 5
* **Key variables:**

  * Total household expenditure
  * Household size

Household expenditure per capita is computed to allow meaningful comparison across households and over time.

---

## Methodology

1. **Wave 1 Deep-Dive**

   * Detailed cleaning and exploration to validate assumptions and understand variable structure
   * Conversion of categorical survey fields to numeric measures

2. **Multi-Wave Pipeline**

   * Generalised loader function to process multiple survey waves consistently
   * Dynamic feature engineering based on wave-specific schemas
   * Memory-efficient construction of analytical datasets

3. **Analysis & Visualisation**

   * Descriptive statistics by wave
   * Distributional analysis of expenditure per capita
   * Longitudinal trend visualisation

---

## Key Findings

* Median household expenditure per capita declines between early survey waves before stabilising in later periods.
* Expenditure distributions remain highly right-skewed across all waves, indicating persistent inequality.
* Increases in mean expenditure in later waves are not matched by similar gains in median values, suggesting uneven economic recovery.

These results highlight enduring structural inequality and slow improvements in material wellbeing for the majority of households.

---

## Tech Stack

* **Programming Language:** Python
* **Data Processing:** Pandas, NumPy
* **Visualisation:** Matplotlib, Seaborn
* **Environment:** Jupyter Notebook / VS Code

---

## Project Structure

```text
nids-socioeconomic-wellbeing/
│
├── data/
│   ├── wave1/
│   ├── wave2/
│   ├── wave3/
│   ├── wave4/
│   └── wave5/
│
├── notebooks/
│   └── nids_socioeconomic_analysis.ipynb
│
├── README.md
└── requirements.txt
```

---

## How to Run

1. Clone this repository
2. Place NIDS `.dta` files into the appropriate `data/waveX/` directories
3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```
4. Open and run the notebook:

   ```bash
   jupyter notebook notebooks/nids_socioeconomic_analysis.ipynb
   ```

---

## Why This Project Matters

This project demonstrates the ability to:

* Work with complex, real-world survey data
* Build reusable and scalable analytical pipelines
* Communicate socio-economic insights through clear, effective visualisations

