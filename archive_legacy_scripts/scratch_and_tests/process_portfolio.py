from pathlib import Path
import pandas as pd
import numpy as np

market_dir = Path("market_prices")
output_dir = Path("data/portfolio")
output_dir.mkdir(parents=True, exist_ok=True)

# Five assets available in your historical dataset
symbols = {
    "HDFCBANK_NS": "HDFCBANK_NS.csv",
    "INFY_NS": "INFY_NS.csv",
    "RELIANCE_NS": "RELIANCE_NS.csv",
    "TCS_NS": "TCS_NS.csv",
    "NSEI": "NSEI.csv"
}

# Hypothetical allocation; NIFTY 50 is included as a benchmark
# rather than a holding to avoid double-counting the same market exposure.
weights = {
    "HDFCBANK_NS": 0.25,
    "INFY_NS": 0.20,
    "RELIANCE_NS": 0.25,
    "TCS_NS": 0.30
}

initial_capital = 100000  # hypothetical INR

holdings = pd.DataFrame([
    {
        "Symbol": symbol,
        "Target_Weight": weight,
        "Initial_Investment_INR": initial_capital * weight
    }
    for symbol, weight in weights.items()
])

holdings.to_csv(output_dir / "portfolio_holdings.csv", index=False)

# Load closing prices for portfolio holdings
price_series = {}

for symbol in weights:
    file_path = market_dir / symbols[symbol]
    df = pd.read_csv(file_path, parse_dates=["Date"])
    df = df[["Date", "Close"]].rename(columns={"Close": symbol})
    price_series[symbol] = df.set_index("Date")[symbol]

prices = pd.concat(price_series.values(), axis=1, join="inner").dropna()
prices = prices.sort_index()

# Buy-and-hold simulation: allocate initial capital at the first date
first_prices = prices.iloc[0]
shares = {
    symbol: initial_capital * weight / first_prices[symbol]
    for symbol, weight in weights.items()
}

portfolio_values = pd.DataFrame(index=prices.index)

for symbol in weights:
    portfolio_values[symbol] = prices[symbol] * shares[symbol]

portfolio_values["Portfolio_Value_INR"] = portfolio_values.sum(axis=1)
portfolio_values["Portfolio_Return"] = (
    portfolio_values["Portfolio_Value_INR"].pct_change()
)

portfolio_values["Running_Peak"] = (
    portfolio_values["Portfolio_Value_INR"].cummax()
)

portfolio_values["Drawdown"] = (
    portfolio_values["Portfolio_Value_INR"]
    / portfolio_values["Running_Peak"] - 1
)

portfolio_values = portfolio_values.reset_index(names="Date")
portfolio_values.to_csv(output_dir / "portfolio_history.csv", index=False)

# Example synthetic transactions for demonstration only
transactions = pd.DataFrame([
    {
        "Date": prices.index[0],
        "Symbol": symbol,
        "Transaction_Type": "BUY",
        "Amount_INR": initial_capital * weight,
        "Is_Simulated": True
    }
    for symbol, weight in weights.items()
])

transactions.to_csv(output_dir / "simulated_transactions.csv", index=False)

print("Portfolio datasets created successfully.")
print("Holdings:", len(holdings))
print("Historical portfolio rows:", len(portfolio_values))
print("Transactions:", len(transactions))
print("\nHoldings:")
print(holdings)
print("\nPortfolio history preview:")
print(portfolio_values.head())
print("\nFiles saved:")
for f in output_dir.glob("*.csv"):
    print(f)
