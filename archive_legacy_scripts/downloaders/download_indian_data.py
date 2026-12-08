import yfinance as yf
import pandas as pd
from pathlib import Path

# Indian stocks and the NIFTY 50 index
symbols = [
    "RELIANCE.NS",
    "TCS.NS",
    "INFY.NS",
    "HDFCBANK.NS",
    "^NSEI"
]

# Retrieve historical daily data
data = yf.download(
    symbols,
    start="2020-01-01",
    end="2026-01-01",
    interval="1d",
    auto_adjust=False,
    group_by="ticker",
    progress=False
)

# Save the complete dataset
output_dir = Path("market_prices")
output_dir.mkdir(exist_ok=True)

data.to_csv(output_dir / "indian_market_history.csv")

# Also save each symbol separately
for symbol in symbols:
    if symbol in data.columns.get_level_values(0):
        stock = data[symbol].dropna(how="all")
        filename = symbol.replace("^", "").replace(".", "_")
        stock.to_csv(output_dir / f"{filename}.csv")
        print(f"{symbol}: {len(stock)} rows downloaded")

print("Files saved in:", output_dir.resolve())
