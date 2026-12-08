"""
Script to download historical daily data for Indian Mid-Cap and Small-Cap companies (2020–2026)
to support Multi-Cap portfolio analysis (Large-Cap, Mid-Cap, Small-Cap).
"""

import yfinance as yf
import pandas as pd
from pathlib import Path

MIDCAP_SYMBOLS = {
    "POLYCAB.NS": "POLYCAB_NS",
    "PERSISTENT.NS": "PERSISTENT_NS",
    "TATACOMM.NS": "TATACOMM_NS",
    "FEDERALBNK.NS": "FEDERALBNK_NS",
    "ASTRAL.NS": "ASTRAL_NS",
    "CUMMINSIND.NS": "CUMMINSIND_NS",
    "MAXHEALTH.NS": "MAXHEALTH_NS",
    "IDFCFIRSTB.NS": "IDFCFIRSTB_NS",
    "BHARATFORG.NS": "BHARATFORG_NS"
}

SMALLCAP_SYMBOLS = {
    "CDSL.NS": "CDSL_NS",
    "CAMS.NS": "CAMS_NS",
    "KPITTECH.NS": "KPITTECH_NS",
    "BSE.NS": "BSE_NS",
    "KAYNES.NS": "KAYNES_NS",
    "HAPPIESTMND.NS": "HAPPIESTMND_NS",
    "SUZLON.NS": "SUZLON_NS",
    "TANLA.NS": "TANLA_NS"
}

ALL_SYMBOLS = {**MIDCAP_SYMBOLS, **SMALLCAP_SYMBOLS}
output_dir = Path("data/market_prices")
output_dir.mkdir(parents=True, exist_ok=True)

print(f"Downloading historical daily data for {len(ALL_SYMBOLS)} Mid & Small-Cap companies...")

for yf_sym, clean_name in ALL_SYMBOLS.items():
    csv_path = output_dir / f"{clean_name}.csv"
    try:
        df = yf.download(yf_sym, start="2020-01-01", end="2026-01-01", interval="1d", progress=False)
        if df is not None and not df.empty:
            if isinstance(df.columns, pd.MultiIndex):
                df.columns = [col[0] for col in df.columns]
            df.reset_index(inplace=True)
            df.to_csv(csv_path, index=False)
            print(f"  [OK] {yf_sym} -> {clean_name}.csv ({len(df)} rows)")
        else:
            print(f"  [WARN] No data for {yf_sym}")
    except Exception as e:
        print(f"  [ERROR] {yf_sym}: {e}")

print("\nDownload completed!")
