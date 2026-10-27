# loader.py
"""
Wave loading and cleaning pipeline for NIDS household derived data.
Handles loading, numeric conversion, invalid value filtering,
and per-capita feature engineering for each survey wave.
"""

import pandas as pd
import numpy as np

# Province code to label mapping — consistent across all waves
PROVINCE_MAP = {
    1: "Western Cape",
    2: "Eastern Cape",
    3: "Northern Cape",
    4: "Free State",
    5: "KwaZulu-Natal",
    6: "North West",
    7: "Gauteng",
    8: "Mpumalanga",
    9: "Limpopo"
}

# Geography type code to label
GEO_MAP = {
    1: "Urban Formal",
    2: "Urban Informal",
    3: "Traditional",
    4: "Rural Formal"
}


def load_wave(path: str, wave_number: int) -> pd.DataFrame:
    """
    Load and clean a single NIDS wave household derived file.

    Parameters
    ----------
    path : str
        Full path to the .dta file for this wave.
    wave_number : int
        Wave number (1 through 5).

    Returns
    -------
    pd.DataFrame
        Cleaned DataFrame with standardised column names
        ready for analysis.
    """
    df = pd.read_stata(path)

    prefix = f"w{wave_number}_"
    exp_col    = f"{prefix}expenditure"
    size_col   = f"{prefix}hhsizer"
    geo_col    = f"{prefix}geo2011"
    prov_col   = f"{prefix}prov2011"
    weight_col = f"{prefix}wgt"

    # Convert to numeric — coerce bad values to NaN
    expenditure = pd.to_numeric(df[exp_col], errors="coerce")
    hh_size     = pd.to_numeric(df[size_col], errors="coerce")

    # Only keep rows where both are positive
    valid_mask = (expenditure > 0) & (hh_size > 0)

    out = pd.DataFrame({
        "wave":           wave_number,
        "expenditure":    expenditure[valid_mask].values,
        "hh_size":        hh_size[valid_mask].values,
        "exp_per_capita": (expenditure[valid_mask] / hh_size[valid_mask]).values,
    })

    # Geography
    if geo_col in df.columns:
        geo_raw = pd.to_numeric(df[geo_col], errors="coerce")[valid_mask]
        out["geo_type"] = geo_raw.map(GEO_MAP).fillna("Unknown").values
        out["is_urban"]  = geo_raw.isin([1, 2]).values

    # Province
    if prov_col in df.columns:
        prov_raw = pd.to_numeric(df[prov_col], errors="coerce")[valid_mask]
        out["province"] = prov_raw.map(PROVINCE_MAP).fillna("Unknown").values

    # Survey weight
    if weight_col in df.columns:
        out["weight"] = pd.to_numeric(
            df[weight_col], errors="coerce"
        )[valid_mask].values

    return out.reset_index(drop=True)


def load_all_waves(data_dir: str) -> pd.DataFrame:
    """
    Load all 5 NIDS waves and combine into one longitudinal DataFrame.

    Parameters
    ----------
    data_dir : str
        Path to the root data/ directory containing wave1/ to wave5/.

    Returns
    -------
    pd.DataFrame
        Combined longitudinal dataset across all waves.
    """
    wave_files = {
        1: "wave1/hhderived_W1_Anon_V7.0.0.dta",
        2: "wave2/hhderived_W2_Anon_V4.0.0.dta",
        3: "wave3/hhderived_W3_Anon_V3.0.0.dta",
        4: "wave4/hhderived_W4_Anon_V2.0.0.dta",
        5: "wave5/hhderived_W5_Anon_V1.0.0.dta",
    }

    frames = []
    for wave_num, relative_path in wave_files.items():
        full_path = f"{data_dir}/{relative_path}"
        print(f"  Loading Wave {wave_num} from {full_path}...")
        try:
            df = load_wave(full_path, wave_num)
            print(f"  Wave {wave_num}: {len(df):,} valid households loaded.")
            frames.append(df)
        except FileNotFoundError:
            print(f"  WARNING: Wave {wave_num} file not found — skipping.")

    if not frames:
        raise RuntimeError("No wave files found. Check your data/ directory.")

    combined = pd.concat(frames, ignore_index=True)
    print(f"\n  Total records across all waves: {len(combined):,}")
    return combined