#run_analysis.py
"""
Master pipeline script — runs the full NIDS socioeconomic analysis
from raw data to saved charts and summary statistics.

Usage:
    python run_analysis.py
"""

import os
import sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.loader import load_wave, load_all_waves
from src.features import add_wellbeing_tier, add_urban_rural_label, compute_wave_summary
from src.visualise import (
    plot_wave1_distribution,
    plot_urban_rural_gap,
    plot_provincial_comparison,
    plot_multiwave_trend,
    plot_multiwave_distribution,
    plot_urban_rural_trend,
)

DATA_DIR    = "data"
OUTPUT_DIR  = "outputs"
WAVE1_PATH  = f"{DATA_DIR}/wave1/hhderived_W1_Anon_V7.0.0.dta"


def main():
    print("=" * 55)
    print("  NIDS Socioeconomic Wellbeing Analysis Pipeline")
    print("=" * 55)

    # ── Phase 1: Wave 1 Deep-Dive ──────────────────────────
    print("\n[Phase 1] Loading Wave 1 data...")
    df_w1 = load_wave(WAVE1_PATH, wave_number=1)
    df_w1 = add_urban_rural_label(df_w1)
    df_w1 = add_wellbeing_tier(df_w1)

    print(f"  Wave 1 records: {len(df_w1):,}")
    print(f"  Mean per-capita expenditure:   R{df_w1['exp_per_capita'].mean():,.2f}")
    print(f"  Median per-capita expenditure: R{df_w1['exp_per_capita'].median():,.2f}")

    print("\n[Phase 1] Generating Wave 1 charts...")
    plot_wave1_distribution(df_w1,  f"{OUTPUT_DIR}/wave1_distribution.png")
    plot_urban_rural_gap(df_w1,     f"{OUTPUT_DIR}/wave1_urban_rural_gap.png")
    plot_provincial_comparison(df_w1, f"{OUTPUT_DIR}/wave1_provincial.png")

    # ── Phase 2: Multi-Wave Longitudinal Analysis ──────────
    print("\n[Phase 2] Loading all waves...")
    df_all = load_all_waves(DATA_DIR)
    df_all = add_urban_rural_label(df_all)
    df_all = add_wellbeing_tier(df_all)

    print("\n[Phase 2] Wave summary statistics:")
    summary = compute_wave_summary(df_all)
    print(summary.to_string(index=False))

    # Save summary as CSV for reference
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    summary.to_csv(f"{OUTPUT_DIR}/wave_summary_statistics.csv", index=False)
    print(f"\n  Saved: {OUTPUT_DIR}/wave_summary_statistics.csv")

    print("\n[Phase 2] Generating multi-wave charts...")
    plot_multiwave_trend(df_all,        f"{OUTPUT_DIR}/multiwave_trend.png")
    plot_multiwave_distribution(df_all, f"{OUTPUT_DIR}/multiwave_distribution.png")
    plot_urban_rural_trend(df_all,      f"{OUTPUT_DIR}/multiwave_urban_rural_trend.png")

    print("\n" + "=" * 55)
    print("  Pipeline complete. All outputs saved to outputs/")
    print("=" * 55)


if __name__ == "__main__":
    main()