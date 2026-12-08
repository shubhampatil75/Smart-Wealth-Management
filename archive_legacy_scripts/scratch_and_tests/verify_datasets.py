from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent
DATA_DIR = PROJECT_ROOT / "data"

expected_files = {
    "Personal transactions": DATA_DIR / "transactions" / "personal_transactions.csv",
    "Budget": DATA_DIR / "transactions" / "budget.csv",
    "Financial PhraseBank": DATA_DIR / "financial_news" / "financial_phrasebank.csv",
    "HDFC Bank": DATA_DIR / "market_prices" / "HDFCBANK_NS.csv",
    "Infosys": DATA_DIR / "market_prices" / "INFY_NS.csv",
    "Reliance": DATA_DIR / "market_prices" / "RELIANCE_NS.csv",
    "TCS": DATA_DIR / "market_prices" / "TCS_NS.csv",
    "NIFTY 50": DATA_DIR / "market_prices" / "NSEI.csv",
    "Portfolio holdings": DATA_DIR / "portfolio" / "portfolio_holdings.csv",
    "Portfolio history": DATA_DIR / "portfolio" / "portfolio_history.csv",
    "Simulated transactions": DATA_DIR / "portfolio" / "simulated_transactions.csv",
}

print("=" * 65)
print("SMART WEALTH MANAGER — DATASET VERIFICATION")
print("=" * 65)

for name, path in expected_files.items():
    if not path.exists():
        print(f"\n[MISSING] {name}")
        print(f"          Expected at: {path.relative_to(PROJECT_ROOT)}")
        continue

    try:
        df = pd.read_csv(path)
        print(f"\n[FOUND] {name}")
        print(f"        File size: {path.stat().st_size / 1024:.2f} KB")
        print(f"        Rows: {len(df):,} | Columns: {len(df.columns)}")
        print(f"        Column names: {df.columns.tolist()}")
    except Exception as exc:
        print(f"\n[ERROR] {name}: {exc}")

print("\nVerification complete.")
