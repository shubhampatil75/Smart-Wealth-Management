import numpy as np
import pandas as pd

# 1. Load historical adjusted close prices
prices_df = pd.read_csv("market_prices.csv", index_col=0, parse_dates=True)

# Drop missing values if any tickers had trading halts/delayed starts
prices_df = prices_df.dropna()

# 2. Compute Daily Log Returns
# r_t = ln(P_t / P_{t-1})
returns_df = np.log(prices_df / prices_df.shift(1)).dropna()

# 3. Compute Core Quantitative Metrics (Annualized)
TRADING_DAYS = 252
annual_return = returns_df.mean() * TRADING_DAYS
annual_volatility = returns_df.std() * np.sqrt(TRADING_DAYS)

# Risk-free rate assumed at 4.0% (0.04)
risk_free_rate = 0.04
sharpe_ratio = (annual_return - risk_free_rate) / annual_volatility

metrics_summary = pd.DataFrame(
    {
        "Annualized Return": annual_return.round(4),
        "Annualized Volatility": annual_volatility.round(4),
        "Sharpe Ratio": sharpe_ratio.round(2),
    }
).sort_values(by="Sharpe Ratio", ascending=False)

print("--- Asset Quantitative Metrics ---")
print(metrics_summary)

# 4. Define Target Allocation Profiles by Risk Tier
# Mapping assets into archetypes:
# Equities: AAPL, MSFT, NVDA, SPY, QQQ | Fixed Income: TLT | Commodities: GLD
allocation_templates = {
    "Conservative": {
        "TLT": 0.40,
        "SPY": 0.25,
        "GLD": 0.15,
        "MSFT": 0.10,
        "AAPL": 0.10,
        "QQQ": 0.00,
        "NVDA": 0.00,
    },
    "Moderate": {
        "SPY": 0.30,
        "QQQ": 0.20,
        "TLT": 0.20,
        "AAPL": 0.10,
        "MSFT": 0.10,
        "GLD": 0.05,
        "NVDA": 0.05,
    },
    "Aggressive": {
        "QQQ": 0.30,
        "SPY": 0.20,
        "NVDA": 0.20,
        "AAPL": 0.15,
        "MSFT": 0.10,
        "GLD": 0.05,
        "TLT": 0.00,
    },
}

allocations_df = pd.DataFrame(allocation_templates)

# 5. Export processed returns and allocations for the Agent
returns_df.to_csv("asset_returns.csv")
metrics_summary.to_csv("asset_metrics.csv")
allocations_df.to_csv("target_allocations.csv")

print("\n--- Target Allocations Matrix Generated ---")
print(allocations_df)
