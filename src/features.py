"""
Feature engineering for NIDS socioeconomic analysis.
Adds derived columns, wellbeing tiers, and summary statistics
to prepared household DataFrames.
"""

import pandas as pd
import numpy as np


def add_wellbeing_tier(df: pd.DataFrame) -> pd.DataFrame:
    """
    Classify households into wellbeing tiers based on
    per-capita expenditure quartiles within each wave.

    Adds a 'wellbeing_tier' column: Bottom 25%, Middle 50%, Top 25%.
    """
    df = df.copy()
    tiers = []

    for wave_num in df["wave"].unique():
        wave_mask = df["wave"] == wave_num
        wave_data = df.loc[wave_mask, "exp_per_capita"]

        q25 = wave_data.quantile(0.25)
        q75 = wave_data.quantile(0.75)

        tier = pd.cut(
            wave_data,
            bins=[-np.inf, q25, q75, np.inf],
            labels=["Bottom 25%", "Middle 50%", "Top 25%"]
        )
        tiers.append(tier)

    df["wellbeing_tier"] = pd.concat(tiers).reindex(df.index)
    return df


def add_urban_rural_label(df: pd.DataFrame) -> pd.DataFrame:
    """
    Add a simplified 'urban_rural' label column based on is_urban.
    """
    if "is_urban" not in df.columns:
        return df
    df = df.copy()
    df["urban_rural"] = df["is_urban"].map({True: "Urban", False: "Rural"})
    return df


def compute_wave_summary(df: pd.DataFrame) -> pd.DataFrame:
    """
    Compute descriptive statistics per wave.

    Returns a summary DataFrame with mean, median, std,
    Gini coefficient proxy (ratio of mean to median),
    and household count per wave.
    """
    records = []

    for wave_num in sorted(df["wave"].unique()):
        wave_data = df.loc[df["wave"] == wave_num, "exp_per_capita"]

        records.append({
            "wave":           wave_num,
            "mean":           round(wave_data.mean(), 2),
            "median":         round(wave_data.median(), 2),
            "std":            round(wave_data.std(), 2),
            "p25":            round(wave_data.quantile(0.25), 2),
            "p75":            round(wave_data.quantile(0.75), 2),
            # Mean/median ratio > 1 indicates right skew (inequality proxy)
            "mean_median_ratio": round(wave_data.mean() / wave_data.median(), 3),
            "n_households":   len(wave_data),
        })

    return pd.DataFrame(records)