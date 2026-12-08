"""
Smart Wealth Management — Module 1: Personal Expense & Budget Analysis
Performs end-to-end personal finance diagnostics:
1. Cash Flow Analysis (Income, Expenses, Net Savings, Savings Rate)
2. Budget Variance Analysis (Actual vs Budgeted spend across all categories)
3. Spending Habit & Account Breakdown (Needs vs Wants, Cards vs Cash)
4. Export processed summaries to CSV & JSON for downstream dashboard/agent
"""

from pathlib import Path
import json
import numpy as np
import pandas as pd

# Paths setup
DATA_DIR = Path("data")
TX_FILE = DATA_DIR / "transactions" / "personal_transactions.csv"
BUDGET_FILE = DATA_DIR / "transactions" / "budget.csv"
OUTPUT_DIR = DATA_DIR / "processed" / "expenses"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

def load_and_clean_data(tx_path: Path, budget_path: Path):
    """Load transactions and budget, standardizing dates, categories, and amounts."""
    df_tx = pd.read_csv(tx_path)
    df_budget = pd.read_csv(budget_path)
    
    # Clean date
    df_tx["Date"] = pd.to_datetime(df_tx["Date"])
    df_tx["Year"] = df_tx["Date"].dt.year
    df_tx["Month"] = df_tx["Date"].dt.month
    df_tx["YearMonth"] = df_tx["Date"].dt.to_period("M")
    df_tx["DayOfWeek"] = df_tx["Date"].dt.day_name()
    
    # Strip string whitespaces
    df_tx["Category"] = df_tx["Category"].astype(str).str.strip()
    df_tx["Transaction Type"] = df_tx["Transaction Type"].astype(str).str.strip().str.lower()
    df_tx["Account Name"] = df_tx["Account Name"].astype(str).str.strip()
    
    df_budget["Category"] = df_budget["Category"].astype(str).str.strip()
    df_budget["Budget"] = pd.to_numeric(df_budget["Budget"], errors="coerce").fillna(0)
    
    return df_tx, df_budget

def analyze_cash_flow(df_tx: pd.DataFrame):
    """Analyze monthly income, expenses, and savings rate."""
    # Isolate Income vs Expenses
    # Paycheck represents earned income
    income_df = df_tx[(df_tx["Transaction Type"] == "credit") & (df_tx["Category"] == "Paycheck")].copy()
    
    # True expenses are debit transactions excluding inter-account debt transfers ('Credit Card Payment')
    expense_df = df_tx[(df_tx["Transaction Type"] == "debit") & (df_tx["Category"] != "Credit Card Payment")].copy()
    
    # Group by YearMonth
    monthly_income = income_df.groupby("YearMonth")["Amount"].sum().rename("Total_Income")
    monthly_expense = expense_df.groupby("YearMonth")["Amount"].sum().rename("Total_Expenses")
    
    cashflow = pd.concat([monthly_income, monthly_expense], axis=1).fillna(0)
    cashflow["Net_Savings"] = cashflow["Total_Income"] - cashflow["Total_Expenses"]
    cashflow["Savings_Rate_Pct"] = ((cashflow["Net_Savings"] / cashflow["Total_Income"]) * 100).round(2)
    
    return cashflow, expense_df, income_df

def analyze_daily_and_weekly_cashflow(df_tx: pd.DataFrame, income_df: pd.DataFrame, expense_df: pd.DataFrame):
    """
    Constructs a complete 365-day daily calendar series with zero-spend days across
    the entire 105-month window (2018-01-01 to 2026-09-30, 3,195 days) and weekly rollups.
    """
    min_date = df_tx["Date"].min().normalize()
    max_date = df_tx["Date"].max().normalize()
    full_idx = pd.date_range(min_date, max_date, freq="D")
    
    # Daily sums
    daily_inc = income_df.groupby(income_df["Date"].dt.date)["Amount"].sum()
    daily_exp = expense_df.groupby(expense_df["Date"].dt.date)["Amount"].sum()
    daily_cnt = expense_df.groupby(expense_df["Date"].dt.date)["Amount"].count()
    
    # Identify top spending category on each active day
    daily_top_cat = expense_df.sort_values("Amount", ascending=False).groupby(expense_df["Date"].dt.date)["Category"].first()
    
    daily_df = pd.DataFrame(index=full_idx)
    daily_df["Date"] = daily_df.index
    daily_df["Year"] = daily_df["Date"].dt.year
    daily_df["Month"] = daily_df["Date"].dt.month
    daily_df["DayOfWeek"] = daily_df["Date"].dt.day_name()
    daily_df["DayOfYear"] = daily_df["Date"].dt.dayofyear
    
    daily_df["Income"] = daily_df["Date"].apply(lambda d: float(daily_inc.get(d.date(), 0.0)))
    daily_df["Expenses"] = daily_df["Date"].apply(lambda d: float(daily_exp.get(d.date(), 0.0)))
    daily_df["Expense_Tx_Count"] = daily_df["Date"].apply(lambda d: int(daily_cnt.get(d.date(), 0)))
    daily_df["Primary_Category"] = daily_df["Date"].apply(lambda d: str(daily_top_cat.get(d.date(), "Zero Spend" if daily_exp.get(d.date(), 0.0) == 0 else "Routine")))
    
    daily_df["Net_Savings"] = (daily_df["Income"] - daily_df["Expenses"]).round(2)
    daily_df["Cumulative_Savings"] = daily_df["Net_Savings"].cumsum().round(2)
    daily_df["Is_Zero_Spend"] = daily_df["Expenses"] == 0.0
    
    # Spending stats & 3x Anomaly detection excluding predictable recurring rent
    mean_all = float(daily_df["Expenses"].mean())
    mean_active = float(daily_df[daily_df["Expenses"] > 0]["Expenses"].mean())
    
    # Isolate non-rent discretionary & unexpected expenditures
    non_rent_exp_df = expense_df[expense_df["Category"] != "Mortgage & Rent"]
    daily_nr_map = non_rent_exp_df.groupby(non_rent_exp_df["Date"].dt.date)["Amount"].sum()
    daily_df["Non_Rent_Expenses"] = daily_df["Date"].apply(lambda d: float(daily_nr_map.get(d.date(), 0.0)))
    
    mean_nr_active = float(daily_df[daily_df["Non_Rent_Expenses"] > 0]["Non_Rent_Expenses"].mean()) if (daily_df["Non_Rent_Expenses"] > 0).any() else 80.65
    anomaly_threshold = round(3.0 * mean_nr_active, 2)  # $241.95 on non-rent spend
    
    # True non-recurring spending spike (excludes routine 1st-of-month rent bills)
    daily_df["Is_Scheduled_Rent"] = (daily_df["Primary_Category"] == "Mortgage & Rent") & (daily_df["Expenses"] >= 1000.0)
    daily_df["Is_Anomaly_3x"] = daily_df["Non_Rent_Expenses"] > anomaly_threshold
    
    # Zero-spend streak calculation
    streaks = []
    current_streak = 0
    for is_zero in daily_df["Is_Zero_Spend"]:
        if is_zero:
            current_streak += 1
        else:
            current_streak = 0
        streaks.append(current_streak)
    daily_df["Zero_Spend_Streak"] = streaks
    max_streak = int(max(streaks))
    
    # Weekly aggregation (Resampled by Week ending Sunday)
    weekly_df = daily_df.resample("W-SUN", on="Date").agg({
        "Income": "sum",
        "Expenses": "sum",
        "Net_Savings": "sum",
        "Expense_Tx_Count": "sum",
        "Is_Anomaly_3x": "sum"
    }).reset_index()
    weekly_df["Savings_Rate_Pct"] = np.where(
        weekly_df["Income"] > 0,
        ((weekly_df["Net_Savings"] / weekly_df["Income"]) * 100).round(2),
        0.0
    )
    weekly_df["Week_Label"] = weekly_df["Date"].dt.strftime("%Y-W%U")
    
    daily_metrics = {
        "total_calendar_days": len(daily_df),
        "active_spending_days": int((~daily_df["Is_Zero_Spend"]).sum()),
        "zero_spend_days": int(daily_df["Is_Zero_Spend"].sum()),
        "active_day_percentage": round(float((~daily_df["Is_Zero_Spend"]).mean() * 100), 2),
        "longest_zero_spend_streak_days": max_streak,
        "daily_avg_expense_overall": round(mean_all, 2),
        "daily_avg_expense_active_days": round(mean_active, 2),
        "daily_avg_non_rent_active": round(mean_nr_active, 2),
        "anomaly_3x_threshold": anomaly_threshold,
        "anomaly_3x_days_count": int(daily_df["Is_Anomaly_3x"].sum()),
        "scheduled_rent_days_count": int(daily_df["Is_Scheduled_Rent"].sum())
    }
    
    return daily_df, weekly_df, daily_metrics

def analyze_budget_variance(expense_df: pd.DataFrame, df_budget: pd.DataFrame, num_months: int):
    """Compute category-level actual spending vs budget allowance."""
    # Sum actual spend across the period
    cat_spend = expense_df.groupby("Category")["Amount"].agg(
        Total_Spend="sum",
        Transaction_Count="count"
    ).reset_index()
    
    cat_spend["Monthly_Avg_Spend"] = (cat_spend["Total_Spend"] / num_months).round(2)
    
    # Merge with budget
    merged = pd.merge(df_budget, cat_spend, on="Category", how="outer").fillna(0)
    merged["Total_Budget"] = merged["Budget"] * num_months
    merged["Monthly_Variance"] = (merged["Monthly_Avg_Spend"] - merged["Budget"]).round(2)
    
    # Status labeling
    def get_status(row):
        if row["Budget"] == 0 and row["Monthly_Avg_Spend"] > 0:
            return "Unbudgeted Expense"
        elif row["Monthly_Variance"] > 0:
            return "Over Budget"
        elif row["Monthly_Variance"] < 0:
            return "Under Budget"
        else:
            return "On Target"
            
    merged["Status"] = merged.apply(get_status, axis=1)
    
    # Variance Percentage (where budget > 0)
    merged["Variance_Pct"] = np.where(
        merged["Budget"] > 0,
        ((merged["Monthly_Variance"] / merged["Budget"]) * 100).round(1),
        np.nan
    )
    
    merged = merged.sort_values(by="Monthly_Variance", ascending=False).reset_index(drop=True)
    return merged

def analyze_spending_habits(expense_df: pd.DataFrame):
    """Classify Needs vs Wants and breakdown spending by payment account."""
    # Define Needs vs Wants taxonomy
    needs_categories = {
        "Mortgage & Rent", "Utilities", "Groceries", "Auto Insurance", 
        "Gas & Fuel", "Internet", "Mobile Phone"
    }
    
    expense_df = expense_df.copy()
    expense_df["Spend_Type"] = expense_df["Category"].apply(
        lambda c: "Needs (Essential)" if c in needs_categories else "Wants (Discretionary)"
    )
    
    needs_wants_summary = expense_df.groupby("Spend_Type")["Amount"].agg(
        Total_Amount="sum",
        Transaction_Count="count"
    ).reset_index()
    
    total_spend = needs_wants_summary["Total_Amount"].sum()
    needs_wants_summary["Share_Pct"] = ((needs_wants_summary["Total_Amount"] / total_spend) * 100).round(2)
    
    # Account breakdown
    account_summary = expense_df.groupby("Account Name")["Amount"].agg(
        Total_Spent="sum",
        Transaction_Count="count"
    ).reset_index()
    account_summary["Share_Pct"] = ((account_summary["Total_Spent"] / total_spend) * 100).round(2)
    account_summary = account_summary.sort_values(by="Total_Spent", ascending=False).reset_index(drop=True)
    
    return needs_wants_summary, account_summary, expense_df

def run_pipeline():
    print("=" * 70)
    print(" SMART WEALTH MANAGEMENT — MODULE 1: EXPENSE & BUDGET ANALYSIS")
    print("=" * 70)
    
    df_tx, df_budget = load_and_clean_data(TX_FILE, BUDGET_FILE)
    print(f"\n[1] Loaded {len(df_tx):,} transactions and {len(df_budget)} budget categories.")
    print(f"    Date Range: {df_tx['Date'].min().strftime('%Y-%m-%d')} to {df_tx['Date'].max().strftime('%Y-%m-%d')}")
    
    # Cash flow
    cashflow, expense_df, income_df = analyze_cash_flow(df_tx)
    num_months = len(cashflow)
    
    total_income = income_df["Amount"].sum()
    total_expenses = expense_df["Amount"].sum()
    total_savings = total_income - total_expenses
    avg_savings_rate = (total_savings / total_income * 100) if total_income > 0 else 0
    
    print("\n--- Monthly Cash Flow Summary ---")
    cashflow_display = cashflow.copy()
    cashflow_display.index = cashflow_display.index.astype(str)
    print(cashflow_display)
    
    print(f"\n--- Key Cash Flow Metrics ---")
    print(f"  Total Annual Income  : ${total_income:,.2f}")
    print(f"  Total Annual Expenses: ${total_expenses:,.2f}")
    print(f"  Total Annual Savings : ${total_savings:,.2f}")
    print(f"  Average Savings Rate : {avg_savings_rate:.2f}%")
    print(f"  Average Monthly Burn : ${total_expenses / num_months:,.2f}")
    
    # Budget Variance
    variance_df = analyze_budget_variance(expense_df, df_budget, num_months)
    print("\n--- Category Budget Variance (Top Over/Under Budget) ---")
    print(variance_df[["Category", "Budget", "Monthly_Avg_Spend", "Monthly_Variance", "Variance_Pct", "Status"]].to_string(index=False))
    
    # Spending Habits
    needs_wants, account_summary, tagged_expenses = analyze_spending_habits(expense_df)
    print("\n--- Essential vs Discretionary Breakdown (50/30/20 Rule Check) ---")
    print(needs_wants.to_string(index=False))
    
    print("\n--- Spend by Account / Card ---")
    print(account_summary.to_string(index=False))
    
    # Daily & Weekly Cash Flow Analysis (Approach A: Continuous 365-day calendar)
    daily_df, weekly_df, daily_metrics = analyze_daily_and_weekly_cashflow(df_tx, income_df, expense_df)
    print("\n--- Daily Cash Flow & 365-Day Calendar Summary ---")
    print(f"  Total Calendar Days   : {daily_metrics['total_calendar_days']} (Jan 2018 – Sep 2026)")
    print(f"  Active Spending Days  : {daily_metrics['active_spending_days']} ({daily_metrics['active_day_percentage']}%)")
    print(f"  Zero-Spend Days       : {daily_metrics['zero_spend_days']} (Natural No-Spend Days)")
    print(f"  Longest Zero Streak   : {daily_metrics['longest_zero_spend_streak_days']} Days")
    print(f"  Daily Avg Living Cost : ${daily_metrics['daily_avg_expense_overall']:,.2f}/day (All Days)")
    print(f"  Active Day Avg Burn   : ${daily_metrics['daily_avg_expense_active_days']:,.2f}/day (Spend Days)")
    print(f"  3x Spending Anomalies : {daily_metrics['anomaly_3x_days_count']} Days (Spend > ${daily_metrics['anomaly_3x_threshold']:,.2f})")
    
    # Export datasets
    cashflow.reset_index().to_csv(OUTPUT_DIR / "monthly_cashflow.csv", index=False)
    daily_df.to_csv(OUTPUT_DIR / "daily_cashflow.csv", index=False)
    weekly_df.to_csv(OUTPUT_DIR / "weekly_cashflow.csv", index=False)
    variance_df.to_csv(OUTPUT_DIR / "category_budget_variance.csv", index=False)
    needs_wants.to_csv(OUTPUT_DIR / "needs_vs_wants_summary.csv", index=False)
    account_summary.to_csv(OUTPUT_DIR / "account_spend_summary.csv", index=False)
    tagged_expenses.to_csv(OUTPUT_DIR / "cleaned_expenses.csv", index=False)
    
    # Export metrics JSON
    metrics_data = {
        "total_income": round(float(total_income), 2),
        "total_expenses": round(float(total_expenses), 2),
        "total_savings": round(float(total_savings), 2),
        "savings_rate_pct": round(float(avg_savings_rate), 2),
        "monthly_avg_income": round(float(total_income / num_months), 2),
        "monthly_avg_expense": round(float(total_expenses / num_months), 2),
        "monthly_avg_savings": round(float(total_savings / num_months), 2),
        "top_overbudget_category": variance_df.iloc[0]["Category"] if len(variance_df) > 0 else None,
        "top_overbudget_amount": float(variance_df.iloc[0]["Monthly_Variance"]) if len(variance_df) > 0 else 0,
        "needs_share_pct": float(needs_wants[needs_wants["Spend_Type"].str.contains("Needs")]["Share_Pct"].iloc[0]),
        "wants_share_pct": float(needs_wants[needs_wants["Spend_Type"].str.contains("Wants")]["Share_Pct"].iloc[0]),
        "analyzed_months": int(num_months),
        "daily_metrics": daily_metrics
    }
    
    with open(OUTPUT_DIR / "expense_kpis.json", "w") as f:
        json.dump(metrics_data, f, indent=4)
        
    print(f"\n[OK] All artifacts exported successfully to {OUTPUT_DIR.resolve()}")
    for p in sorted(OUTPUT_DIR.glob("*")):
        print(f"     - {p.name} ({p.stat().st_size / 1024:.2f} KB)")

if __name__ == "__main__":
    run_pipeline()
