import yfinance as yf
import pandas as pd
from pathlib import Path

# Expanded market leaders across all major sectors
sector_symbols = [
    "ICICIBANK.NS",
    "SBIN.NS",
    "ITC.NS",
    "HINDUNILVR.NS",
    "LT.NS",
    "TATAMOTORS.NS",
    "M&M.NS",
    "BHARTIARTL.NS",
    "SUNPHARMA.NS",
    "TATASTEEL.NS"
]

output_dir = Path("data/market_prices")
output_dir.mkdir(parents=True, exist_ok=True)

print(f"Downloading historical daily data for {len(sector_symbols)} sectoral leaders...")
data = yf.download(
    sector_symbols,
    start="2020-01-01",
    end="2026-01-01",
    interval="1d",
    auto_adjust=False,
    group_by="ticker",
    progress=False
)

for symbol in sector_symbols:
    if symbol in data.columns.get_level_values(0):
        stock = data[symbol].dropna(how="all")
        # Normalize filename: e.g. M&M.NS -> MM_NS.csv, TATAMOTORS.NS -> TATAMOTORS_NS.csv
        clean_name = symbol.replace("^", "").replace("&", "").replace(".", "_")
        stock.to_csv(output_dir / f"{clean_name}.csv")
        print(f"  [OK] {symbol} -> {clean_name}.csv ({len(stock)} rows)")

print("\nAll sectoral leaders successfully downloaded to:", output_dir.resolve())
