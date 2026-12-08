"""
Smart Wealth Management — Longitudinal Wealth Projection Engine (2018–2026)
Bridges Historical Baseline Cash Flow (Jan 2018 – Sep 2019) with 
Forward-Looking Multi-Asset Compounding (Oct 2019 – Oct 2026).
"""

from typing import Dict, Any, Tuple
import pandas as pd
import numpy as np
from pathlib import Path

DATA_DIR = Path("data") / "processed" / "expenses"
CASHFLOW_FILE = DATA_DIR / "monthly_cashflow.csv"

def generate_longitudinal_projection() -> Tuple[pd.DataFrame, Dict[str, Any]]:
    """
    Constructs a continuous 106-month longitudinal dataset (Jan 2018 to Oct 2026):
    - Months 1–21 (Jan 2018 – Sep 2019): Verified historical ledger (Mike's Construction CapEx separated).
    - Months 22–106 (Oct 2019 – Oct 2026): Econometric forward projection with 5.5% YoY career salary growth,
      4.2% YoY CPI inflation on OpEx, and monthly systematic deployment into 3 wealth strategies:
      1. Strategy A: Cash / Bank FD (6.0% CAGR)
      2. Strategy B: Pure Domestic NIFTY 50 Benchmark (14.61% CAGR)
      3. Strategy C: Ultimate All-in-One Global Wealth Portfolio (22.70% CAGR)
    """
    records = []
    
    # 1. Historical Ground Truth (Jan 2018 - Sep 2019)
    if CASHFLOW_FILE.exists():
        cf_df = pd.read_csv(CASHFLOW_FILE)
    else:
        # Fallback if file not found
        cf_df = pd.DataFrame()
        
    cum_cash = 0.0
    cum_nifty = 0.0
    cum_all_in_one = 0.0
    
    # Monthly growth factors derived from annual CAGRs
    monthly_rate_cash = (1.0 + 0.0600) ** (1/12) - 1.0
    monthly_rate_nifty = (1.0 + 0.1461) ** (1/12) - 1.0
    monthly_rate_all_in_one = (1.0 + 0.2270) ** (1/12) - 1.0
    
    # Historical processing
    for _, row in cf_df.iterrows():
        ym = str(row["YearMonth"])
        inc = float(row["Total_Income"])
        raw_exp = float(row["Total_Expenses"])
        
        # Isolate CapEx: May 2018 ($8,000) and June 2019 ($9,200)
        capex = 0.0
        if ym == "2018-05":
            capex = 8000.0
        elif ym == "2019-06":
            capex = 9200.0
            
        opex = raw_exp - capex
        surplus = inc - opex  # Operational savings surplus
        
        # Compound previous balance and add surplus
        cum_cash = cum_cash * (1.0 + monthly_rate_cash) + surplus - capex
        cum_nifty = cum_nifty * (1.0 + monthly_rate_nifty) + surplus - capex
        cum_all_in_one = cum_all_in_one * (1.0 + monthly_rate_all_in_one) + surplus - capex
        
        records.append({
            "YearMonth": ym,
            "Date": pd.to_datetime(f"{ym}-01"),
            "Income": inc,
            "Expenses": opex,
            "CapEx": capex,
            "Operational_Surplus": surplus,
            "Net_Worth_Cash": round(cum_cash, 2),
            "Net_Worth_Nifty": round(cum_nifty, 2),
            "Net_Worth_AllInOne": round(cum_all_in_one, 2),
            "Is_Projected": False
        })
        
    # 2. Forward Projection (Oct 2019 to Oct 2026, 85 months)
    # Projecting base salary ($4,500 in Oct 2019) with 5.5% annual growth
    # Projecting base OpEx ($2,044 in Oct 2019) with 4.2% annual CPI inflation
    dates_proj = pd.date_range(start="2019-10-01", end="2026-10-01", freq="MS")
    base_salary = 4500.0
    base_opex = 2044.0
    
    annual_salary_growth = 0.055
    annual_cpi_inflation = 0.042
    
    for i, dt in enumerate(dates_proj):
        months_from_start = i + 1
        years_from_start = months_from_start / 12.0
        
        # Yearly escalated salary and opex
        cur_salary = base_salary * ((1.0 + annual_salary_growth) ** years_from_start)
        cur_opex = base_opex * ((1.0 + annual_cpi_inflation) ** years_from_start)
        
        # Add quarterly/annual bonus in March and August (1.35x multiplier matching historical pattern)
        month_num = dt.month
        bonus = 0.0
        if month_num in (3, 8):
            bonus = cur_salary * 0.40
            
        cur_income = cur_salary + bonus
        cur_surplus = cur_income - cur_opex
        
        # Compound wealth across the 3 strategies
        cum_cash = cum_cash * (1.0 + monthly_rate_cash) + cur_surplus
        cum_nifty = cum_nifty * (1.0 + monthly_rate_nifty) + cur_surplus
        cum_all_in_one = cum_all_in_one * (1.0 + monthly_rate_all_in_one) + cur_surplus
        
        ym = dt.strftime("%Y-%m")
        records.append({
            "YearMonth": ym,
            "Date": dt,
            "Income": round(cur_income, 2),
            "Expenses": round(cur_opex, 2),
            "CapEx": 0.0,
            "Operational_Surplus": round(cur_surplus, 2),
            "Net_Worth_Cash": round(cum_cash, 2),
            "Net_Worth_Nifty": round(cum_nifty, 2),
            "Net_Worth_AllInOne": round(cum_all_in_one, 2),
            "Is_Projected": True
        })
        
    df = pd.DataFrame(records)
    
    # Compute high-level summary KPIs
    terminal_cash = df.iloc[-1]["Net_Worth_Cash"]
    terminal_nifty = df.iloc[-1]["Net_Worth_Nifty"]
    terminal_all_in_one = df.iloc[-1]["Net_Worth_AllInOne"]
    
    total_earned = df["Income"].sum()
    total_spent = df["Expenses"].sum() + df["CapEx"].sum()
    total_saved = df["Operational_Surplus"].sum() - df["CapEx"].sum()
    
    alpha_amount = terminal_all_in_one - terminal_cash
    alpha_pct = (alpha_amount / terminal_cash) * 100.0 if terminal_cash > 0 else 0.0
    
    kpis = {
        "total_months": len(df),
        "historical_months": len(df[~df["Is_Projected"]]),
        "projected_months": len(df[df["Is_Projected"]]),
        "total_earned": round(total_earned, 2),
        "total_spent": round(total_spent, 2),
        "total_saved": round(total_saved, 2),
        "terminal_cash": round(terminal_cash, 2),
        "terminal_nifty": round(terminal_nifty, 2),
        "terminal_all_in_one": round(terminal_all_in_one, 2),
        "alpha_amount": round(alpha_amount, 2),
        "alpha_pct": round(alpha_pct, 1),
        "current_monthly_income_2026": round(df.iloc[-1]["Income"], 2),
        "current_monthly_opex_2026": round(df.iloc[-1]["Expenses"], 2),
        "current_monthly_surplus_2026": round(df.iloc[-1]["Operational_Surplus"], 2)
    }
    
    return df, kpis
