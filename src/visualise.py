"""
Visualisation functions for NIDS socioeconomic analysis.
All functions accept a DataFrame and an output path,
produce a chart, save it, and display it.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
import os

# Consistent style across all charts
sns.set_theme(style="whitegrid", palette="muted")
FIGURE_DPI = 150

WAVE_LABELS = {
    1: "Wave 1\n(2008)",
    2: "Wave 2\n(2010–11)",
    3: "Wave 3\n(2012)",
    4: "Wave 4\n(2014–15)",
    5: "Wave 5\n(2017)",
}


def _save(fig, output_path: str):
    """Save figure and close it."""
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    fig.savefig(output_path, dpi=FIGURE_DPI, bbox_inches="tight")
    plt.close(fig)
    print(f"  Saved: {output_path}")


# ── Wave 1 Charts ──────────────────────────────────────────────────────────


def plot_wave1_distribution(df_w1: pd.DataFrame, output_path: str):
    """
    Histogram of per-capita expenditure distribution for Wave 1.
    Mirrors your original notebook chart with improvements.
    """
    fig, ax = plt.subplots(figsize=(10, 5))

    # Cap at 99th percentile to remove extreme outliers from display
    cap = df_w1["exp_per_capita"].quantile(0.99)
    data = df_w1.loc[df_w1["exp_per_capita"] <= cap, "exp_per_capita"]

    sns.histplot(data, bins=60, ax=ax, color="#4C72B0", edgecolor="white", linewidth=0.3)

    median_val = df_w1["exp_per_capita"].median()
    ax.axvline(median_val, color="#DD4444", linestyle="--", linewidth=1.5,
               label=f"Median: R{median_val:,.0f}")

    ax.set_xlabel("Per-Capita Household Expenditure (R/month)", fontsize=12)
    ax.set_ylabel("Number of Households", fontsize=12)
    ax.set_title("Distribution of Household Wellbeing — Wave 1 (2008)", fontsize=14, fontweight="bold")
    ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"R{x:,.0f}"))
    ax.legend()

    _save(fig, output_path)


def plot_urban_rural_gap(df_w1: pd.DataFrame, output_path: str):
    """
    Boxplot comparing urban vs rural per-capita expenditure — Wave 1.
    """
    if "urban_rural" not in df_w1.columns:
        print("  Skipping urban/rural plot — column not available.")
        return

    fig, ax = plt.subplots(figsize=(8, 5))

    cap = df_w1["exp_per_capita"].quantile(0.95)
    data = df_w1[df_w1["exp_per_capita"] <= cap]

    sns.boxplot(data=data, x="urban_rural", y="exp_per_capita",
                palette={"Urban": "#4C72B0", "Rural": "#DD8452"}, ax=ax)

    ax.set_xlabel("Geographic Type", fontsize=12)
    ax.set_ylabel("Per-Capita Expenditure (R/month)", fontsize=12)
    ax.set_title("Urban–Rural Wellbeing Gap — Wave 1 (2008)", fontsize=14, fontweight="bold")
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"R{x:,.0f}"))

    _save(fig, output_path)


def plot_provincial_comparison(df_w1: pd.DataFrame, output_path: str):
    """
    Boxplot of per-capita expenditure by province — Wave 1.
    """
    if "province" not in df_w1.columns:
        print("  Skipping provincial plot — column not available.")
        return

    fig, ax = plt.subplots(figsize=(13, 6))

    cap = df_w1["exp_per_capita"].quantile(0.95)
    data = df_w1[df_w1["exp_per_capita"] <= cap]

    # Order provinces by median expenditure (most informative ordering)
    order = (
        data.groupby("province")["exp_per_capita"]
        .median()
        .sort_values()
        .index.tolist()
    )

    sns.boxplot(data=data, x="province", y="exp_per_capita",
                order=order, palette="Blues_d", ax=ax)

    ax.set_xlabel("Province", fontsize=12)
    ax.set_ylabel("Per-Capita Expenditure (R/month)", fontsize=12)
    ax.set_title("Household Wellbeing by Province — Wave 1 (2008)", fontsize=14, fontweight="bold")
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"R{x:,.0f}"))
    plt.xticks(rotation=30, ha="right")

    _save(fig, output_path)


# ── Multi-Wave Charts ──────────────────────────────────────────────────────


def plot_multiwave_trend(df_all: pd.DataFrame, output_path: str):
    """
    Line chart of mean and median per-capita expenditure across waves.
    Shows divergence between mean and median (inequality indicator).
    """
    summary = (
        df_all.groupby("wave")["exp_per_capita"]
        .agg(mean="mean", median="median")
        .reset_index()
    )

    fig, ax = plt.subplots(figsize=(10, 5))

    ax.plot(summary["wave"], summary["mean"],
            marker="o", linewidth=2.5, label="Mean", color="#4C72B0")
    ax.plot(summary["wave"], summary["median"],
            marker="s", linewidth=2.5, linestyle="--", label="Median", color="#DD8452")

    wave_year_labels = ["Wave 1\n(2008)", "Wave 2\n(2010)", "Wave 3\n(2012)",
                        "Wave 4\n(2014)", "Wave 5\n(2017)"]
    ax.set_xticks(range(1, 6))
    ax.set_xticklabels(wave_year_labels)

    ax.set_xlabel("Survey Wave", fontsize=12)
    ax.set_ylabel("Per-Capita Expenditure (R/month)", fontsize=12)
    ax.set_title("Average Household Wellbeing Over Time — NIDS Waves 1–5",
                 fontsize=14, fontweight="bold")
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"R{x:,.0f}"))
    ax.legend(fontsize=11)

    # Annotate the mean-median gap on the last wave
    last = summary.iloc[-1]
    ax.annotate(
        f"Gap: R{last['mean'] - last['median']:,.0f}",
        xy=(last["wave"], (last["mean"] + last["median"]) / 2),
        xytext=(last["wave"] - 0.4, (last["mean"] + last["median"]) / 2),
        fontsize=9, color="#555555"
    )

    _save(fig, output_path)


def plot_multiwave_distribution(df_all: pd.DataFrame, output_path: str):
    """
    Boxplot showing expenditure distribution across all waves.
    """
    fig, ax = plt.subplots(figsize=(12, 6))

    cap = df_all["exp_per_capita"].quantile(0.95)
    data = df_all[df_all["exp_per_capita"] <= cap].copy()
    data["wave_label"] = data["wave"].map({
        1: "Wave 1\n(2008)", 2: "Wave 2\n(2010)",
        3: "Wave 3\n(2012)", 4: "Wave 4\n(2014)", 5: "Wave 5\n(2017)"
    })

    sns.boxplot(data=data, x="wave_label", y="exp_per_capita",
                palette="Blues", ax=ax)

    ax.set_xlabel("Survey Wave", fontsize=12)
    ax.set_ylabel("Per-Capita Expenditure (R/month)", fontsize=12)
    ax.set_title("Distribution of Household Wellbeing Across Waves — NIDS",
                 fontsize=14, fontweight="bold")
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"R{x:,.0f}"))

    _save(fig, output_path)


def plot_urban_rural_trend(df_all: pd.DataFrame, output_path: str):
    """
    Line chart showing urban vs rural median expenditure across waves.
    This chart is not in the original notebook — added value for portfolio.
    """
    if "urban_rural" not in df_all.columns:
        print("  Skipping urban/rural trend — column not available.")
        return

    summary = (
        df_all.groupby(["wave", "urban_rural"])["exp_per_capita"]
        .median()
        .reset_index()
        .rename(columns={"exp_per_capita": "median_exp"})
    )

    fig, ax = plt.subplots(figsize=(10, 5))

    for label, color in [("Urban", "#4C72B0"), ("Rural", "#DD8452")]:
        subset = summary[summary["urban_rural"] == label]
        ax.plot(subset["wave"], subset["median_exp"],
                marker="o", linewidth=2.5, label=label, color=color)

    wave_year_labels = ["Wave 1\n(2008)", "Wave 2\n(2010)", "Wave 3\n(2012)",
                        "Wave 4\n(2014)", "Wave 5\n(2017)"]
    ax.set_xticks(range(1, 6))
    ax.set_xticklabels(wave_year_labels)

    ax.set_xlabel("Survey Wave", fontsize=12)
    ax.set_ylabel("Median Per-Capita Expenditure (R/month)", fontsize=12)
    ax.set_title("Urban–Rural Wellbeing Gap Over Time — NIDS Waves 1–5",
                 fontsize=14, fontweight="bold")
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"R{x:,.0f}"))
    ax.legend(fontsize=11)

    _save(fig, output_path)