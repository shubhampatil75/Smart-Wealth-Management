"""
Smart Wealth Management — Module 1B: Amit Kulkarni Personal Expense & Budget Pipeline
Processes 10-year Indian Personal Finance Ledger (2017–2026) in INR (Rs.) for Amit Kulkarni:
1. Monthly, Daily & Weekly Cash Flow Analytics across 117 months & 3,560 calendar days.
2. Category Budget Variance against realistic Indian family benchmarks.
3. 50/30/20 Needs vs. Wants classification.
4. Account & Card Spend Breakdown (HDFC_SAV, SBI_SAV, CASH, HDFC_CC, ICICI_AMZ).
5. Comprehensive Profile KPIs including Wakad Flat, Home Loan, Persistent Systems Multibaggers, and Net Worth.
"""

from pathlib import Path
import json
import numpy as np
import pandas as pd

# Paths
BASE_DIR = Path("data/amit_kulkarni_financial_expenses")
TX_FILE = BASE_DIR / "transactions.csv"
OUTPUT_DIR = Path("data/processed/expenses_amit")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

def run_pipeline():
    print("=" * 75)
    print(" PROCESSING AMIT KULKARNI PERSONAL EXPENSES & BUDGET PIPELINE (INR Rs.)")
    print("=" * 75)

    df_tx = pd.read_csv(TX_FILE)
    df_cf = pd.read_csv(BASE_DIR / "monthly_cashflow.csv")
    df_nw = pd.read_csv(BASE_DIR / "net_worth_monthly.csv")
    df_holdings = pd.read_csv(BASE_DIR / "portfolio_holdings.csv")
    df_loans = pd.read_csv(BASE_DIR / "loan_schedule.csv")
    df_accounts = pd.read_csv(BASE_DIR / "accounts.csv")
    df_cc = pd.read_csv(BASE_DIR / "credit_card_statements.csv")

    df_tx["Date"] = pd.to_datetime(df_tx["date"])
    df_tx["Year"] = df_tx["Date"].dt.year
    df_tx["Month"] = df_tx["Date"].dt.month
    df_tx["YearMonth"] = df_tx["Date"].dt.to_period("M").astype(str)
    df_tx["DayOfWeek"] = df_tx["Date"].dt.day_name()
    df_tx["Amount"] = df_tx["amount"].astype(float)
    df_tx["Category"] = df_tx["category"].astype(str).str.strip()
    df_tx["Description"] = df_tx["description"].fillna("General Transaction").astype(str)
    df_tx["Account Name"] = df_tx["account"].map({
        "HDFC_SAV": "HDFC Salary Account (HDFC_SAV)",
        "SBI_SAV": "SBI Savings Reserve (SBI_SAV)",
        "CASH": "Cash in Hand (CASH)",
        "HDFC_CC": "HDFC Everyday Card (HDFC_CC)",
        "ICICI_AMZ": "ICICI Amazon Pay Card (ICICI_AMZ)"
    }).fillna(df_tx["account"])

    print(f"\n[1] Loaded {len(df_tx):,} transactions across {df_tx['YearMonth'].nunique()} months.")
    print(f"    Date Range: {df_tx['Date'].min().strftime('%Y-%m-%d')} to {df_tx['Date'].max().strftime('%Y-%m-%d')}")

    # 1. Income & Expense Isolation
    income_df = df_tx[df_tx["txn_type"].isin(["income", "one_off_inflow"])].copy()
    expense_df = df_tx[df_tx["txn_type"] == "expense"].copy()
    expense_df["Description"] = expense_df["description"].fillna("General Transaction").astype(str)

    # 2. Monthly Cashflow Table (from verified monthly_cashflow.csv)
    cashflow = df_cf.copy()
    cashflow["YearMonth"] = cashflow["Month"]
    total_income = float(cashflow["Total_Income"].sum())
    total_expenses = float(cashflow["Total_Expenses"].sum())
    total_savings = float(cashflow["Net_Savings"].sum())
    num_months = len(cashflow)
    avg_savings_rate = round((total_savings / total_income * 100), 2) if total_income > 0 else 0.0

    print("\n--- Key Cash Flow Metrics ---")
    print(f"  Total Cumulative Income  : Rs. {total_income:,.2f}")
    print(f"  Total Living Expenses    : Rs. {total_expenses:,.2f}")
    print(f"  Total Cumulative Savings : Rs. {total_savings:,.2f}")
    print(f"  Average Savings Rate     : {avg_savings_rate:.2f}%")
    print(f"  Monthly Average Inflow   : Rs. {total_income / num_months:,.2f}")
    print(f"  Monthly Average Expense  : Rs. {total_expenses / num_months:,.2f}")

    # 3. Needs vs. Wants Classification (50/30/20 Rule)
    needs_categories = {
        "Mortgage & Rent", "Groceries", "Family Support", "Health Insurance",
        "Doctor", "Life Insurance", "Tuition", "Utilities", "Pharmacy",
        "Baby Supplies", "Mobile Phone", "Gas & Fuel", "Internet", "Taxes",
        "Home Insurance", "Eyecare", "Auto Insurance", "Dentist", "Education"
    }

    expense_df["Spend_Type"] = expense_df["Category"].apply(
        lambda c: "Needs (Essential)" if c in needs_categories else "Wants (Discretionary)"
    )

    needs_wants_summary = expense_df.groupby("Spend_Type")["Amount"].agg(
        Total_Amount="sum",
        Transaction_Count="count"
    ).reset_index()
    needs_wants_summary["Share_Pct"] = ((needs_wants_summary["Total_Amount"] / expense_df["Amount"].sum()) * 100).round(2)

    # 4. Account Spend Summary
    account_summary = expense_df.groupby("Account Name")["Amount"].agg(
        Total_Spent="sum",
        Transaction_Count="count"
    ).reset_index()
    account_summary["Share_Pct"] = ((account_summary["Total_Spent"] / expense_df["Amount"].sum()) * 100).round(2)
    account_summary = account_summary.sort_values(by="Total_Spent", ascending=False).reset_index(drop=True)

    # 5. Category Budget Variance against Indian Family Norms
    budget_map = {
        "Mortgage & Rent": 16000,
        "Groceries": 11000,
        "Family Support": 9000,
        "Shopping": 5000,
        "Home Services": 4500,
        "Restaurants": 4500,
        "Electronics & Software": 3500,
        "Health Insurance": 3000,
        "Doctor": 2500,
        "Home Improvement": 2000,
        "Life Insurance": 2200,
        "Travel": 2500,
        "Auto & Transport": 2200,
        "Tuition": 2200,
        "Clothing": 2000,
        "Utilities": 1800,
        "Pharmacy": 1600,
        "Hotel": 1500,
        "Baby Supplies": 1500,
        "Alcohol & Bars": 1200,
        "Spa & Massage": 1000,
        "Internet": 1000,
        "Gift": 1000,
        "Gym": 900,
        "Taxes": 800,
        "Movies & DVDs": 800,
        "Gas & Fuel": 800,
        "Television": 700,
        "Fees & Charges": 500,
        "Charity": 400,
        "Mobile Phone": 450,
        "Rental Car & Taxi": 450,
        "Fast Food": 400,
        "Furnishings": 300,
        "Coffee Shops": 300,
        "Hair": 250,
        "Kids Activities": 250,
        "Home Insurance": 150,
        "Eyecare": 150,
        "Auto Insurance": 150,
        "Music": 100,
        "Education": 100,
        "Dentist": 50,
        "Late Fee": 0,
        "Finance Charge": 0
    }

    macro_map = {
        "Mortgage & Rent": "🏠 Housing & Living Space",
        "Home Improvement": "🏠 Housing & Living Space",
        "Furnishings": "🏠 Housing & Living Space",
        "Home Insurance": "🏠 Housing & Living Space",
        "Home Services": "🏠 Housing & Living Space",
        "Groceries": "🛒 Food & Daily Essentials",
        "Utilities": "🛒 Food & Daily Essentials",
        "Internet": "🛒 Food & Daily Essentials",
        "Mobile Phone": "🛒 Food & Daily Essentials",
        "Television": "🛒 Food & Daily Essentials",
        "Auto & Transport": "🚗 Commute & Mobility",
        "Gas & Fuel": "🚗 Commute & Mobility",
        "Rental Car & Taxi": "🚗 Commute & Mobility",
        "Auto Insurance": "🚗 Commute & Mobility",
        "Family Support": "👨‍👩‍👧 Family, Health & Buffer",
        "Health Insurance": "👨‍👩‍👧 Family, Health & Buffer",
        "Doctor": "👨‍👩‍👧 Family, Health & Buffer",
        "Life Insurance": "👨‍👩‍👧 Family, Health & Buffer",
        "Tuition": "👨‍👩‍👧 Family, Health & Buffer",
        "Pharmacy": "👨‍👩‍👧 Family, Health & Buffer",
        "Baby Supplies": "👨‍👩‍👧 Family, Health & Buffer",
        "Kids Activities": "👨‍👩‍👧 Family, Health & Buffer",
        "Eyecare": "👨‍👩‍👧 Family, Health & Buffer",
        "Dentist": "👨‍👩‍👧 Family, Health & Buffer",
        "Education": "👨‍👩‍👧 Family, Health & Buffer",
        "Shopping": "🎉 Lifestyle & Leisure",
        "Restaurants": "🎉 Lifestyle & Leisure",
        "Electronics & Software": "🎉 Lifestyle & Leisure",
        "Travel": "🎉 Lifestyle & Leisure",
        "Clothing": "🎉 Lifestyle & Leisure",
        "Hotel": "🎉 Lifestyle & Leisure",
        "Alcohol & Bars": "🎉 Lifestyle & Leisure",
        "Spa & Massage": "🎉 Lifestyle & Leisure",
        "Gift": "🎉 Lifestyle & Leisure",
        "Gym": "🎉 Lifestyle & Leisure",
        "Movies & DVDs": "🎉 Lifestyle & Leisure",
        "Fees & Charges": "🎉 Lifestyle & Leisure",
        "Charity": "🎉 Lifestyle & Leisure",
        "Fast Food": "🎉 Lifestyle & Leisure",
        "Coffee Shops": "🎉 Lifestyle & Leisure",
        "Hair": "🎉 Lifestyle & Leisure",
        "Music": "🎉 Lifestyle & Leisure",
        "Late Fee": "🎉 Lifestyle & Leisure",
        "Finance Charge": "🎉 Lifestyle & Leisure",
        "Taxes": "👨‍👩‍👧 Family, Health & Buffer"
    }

    cat_spend = expense_df.groupby("Category")["Amount"].agg(
        Total_Spend="sum",
        Tx_Count="count"
    ).reset_index()

    cat_spend["Budget"] = cat_spend["Category"].map(budget_map).fillna(1000)
    cat_spend["Monthly_Avg_Spend"] = (cat_spend["Total_Spend"] / num_months).round(2)
    cat_spend["Monthly_Variance"] = (cat_spend["Monthly_Avg_Spend"] - cat_spend["Budget"]).round(2)
    cat_spend["Variance_Pct"] = np.where(
        cat_spend["Budget"] > 0,
        ((cat_spend["Monthly_Variance"] / cat_spend["Budget"]) * 100).round(2),
        0.0
    )
    cat_spend["Status"] = cat_spend["Monthly_Variance"].apply(
        lambda x: "Over Budget" if x > 10 else ("Under Budget" if x < -10 else "On Track")
    )
    cat_spend["Macro_Category"] = cat_spend["Category"].map(macro_map).fillna("🎉 Lifestyle & Leisure")
    variance_df = cat_spend.sort_values(by="Monthly_Variance", ascending=False).reset_index(drop=True)

    # 6. Continuous Daily & Weekly Cash Flow Series
    min_date = df_tx["Date"].min().normalize()
    max_date = df_tx["Date"].max().normalize()
    full_idx = pd.date_range(min_date, max_date, freq="D")

    daily_inc = income_df.groupby(income_df["Date"].dt.date)["Amount"].sum()
    daily_exp = expense_df.groupby(expense_df["Date"].dt.date)["Amount"].sum()
    daily_cnt = expense_df.groupby(expense_df["Date"].dt.date)["Amount"].count()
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

    non_rent_exp_df = expense_df[~expense_df["Category"].str.lower().str.contains("mortgage & rent|property")]
    daily_nr_map = non_rent_exp_df.groupby(non_rent_exp_df["Date"].dt.date)["Amount"].sum()
    daily_df["Non_Rent_Expenses"] = daily_df["Date"].apply(lambda d: float(daily_nr_map.get(d.date(), 0.0)))

    daily_df["Is_Scheduled_Rent"] = (daily_df["Primary_Category"].str.lower().str.contains("rent|mortgage")) & (daily_df["Expenses"] >= 500.0)

    mean_active = float(daily_df[daily_df["Expenses"] > 0]["Expenses"].mean())
    threshold_3x = mean_active * 3.0
    daily_df["Is_3x_Anomaly"] = daily_df["Expenses"] > threshold_3x
    daily_df["Is_Anomaly_3x"] = daily_df["Is_3x_Anomaly"]

    streaks = []
    current_streak = 0
    for is_zero in daily_df["Is_Zero_Spend"]:
        if is_zero:
            current_streak += 1
        else:
            current_streak = 0
        streaks.append(current_streak)
    daily_df["Zero_Spend_Streak"] = streaks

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

    zero_days = int((daily_df["Expenses"] == 0).sum())
    total_days = len(daily_df)
    active_days = total_days - zero_days

    daily_metrics = {
        "total_calendar_days": total_days,
        "active_spending_days": active_days,
        "active_day_percentage": round(active_days / total_days * 100, 1),
        "zero_spend_days": zero_days,
        "zero_spend_percentage": round(zero_days / total_days * 100, 1),
        "daily_avg_expense_overall": round(float(daily_df["Expenses"].mean()), 2),
        "daily_avg_expense_active_days": round(mean_active, 2),
        "anomaly_3x_threshold": round(threshold_3x, 2),
        "anomaly_3x_days_count": int(daily_df["Is_3x_Anomaly"].sum()),
        "longest_zero_spend_streak_days": int(max(streaks)) if streaks else 0
    }

    # 7. Portfolio & Net Worth Integration (Amit Specific)
    latest_nw = df_nw.iloc[-1]
    tot_invested = float(df_holdings["invested_value"].sum())
    tot_portfolio_val = float(df_holdings["market_value"].sum())
    tot_unrealized_gain = float(df_holdings["unrealised_pnl"].sum())
    home_loan_balance = float(latest_nw["Home_loan_outstanding"])
    flat_market_val = float(latest_nw["House_value_est"])
    liquid_cash = float(latest_nw["Liquid_Assets"])
    card_debt = float(latest_nw["Card_dues"])
    net_worth = float(latest_nw["Net_Worth"])

    paychecks = df_tx[df_tx["category"] == "Paycheck"].sort_values("date")
    start_sal = float(paychecks.iloc[0]["amount"])
    latest_sal = float(paychecks.iloc[-1]["amount"])

    needs_share = float(needs_wants_summary[needs_wants_summary["Spend_Type"].str.contains("Needs")]["Share_Pct"].iloc[0])
    wants_share = float(needs_wants_summary[needs_wants_summary["Spend_Type"].str.contains("Wants")]["Share_Pct"].iloc[0])

    kpis_data = {
        "profile_name": "Amit Kulkarni",
        "city": "Wakad, Pune, Maharashtra",
        "currency": "INR",
        "total_income": round(total_income, 2),
        "total_expenses": round(total_expenses, 2),
        "total_savings": round(total_savings, 2),
        "savings_rate_pct": avg_savings_rate,
        "monthly_avg_income": round(total_income / num_months, 2),
        "monthly_avg_expense": round(total_expenses / num_months, 2),
        "monthly_avg_savings": round(total_savings / num_months, 2),
        "latest_monthly_salary": latest_sal,
        "starting_monthly_salary": start_sal,
        "top_overbudget_category": variance_df.iloc[0]["Category"] if len(variance_df) > 0 else "None",
        "top_overbudget_amount": float(variance_df.iloc[0]["Monthly_Variance"]) if len(variance_df) > 0 else 0.0,
        "needs_share_pct": needs_share,
        "wants_share_pct": wants_share,
        "analyzed_months": int(num_months),
        "daily_metrics": daily_metrics,
        "portfolio_invested_inr": round(tot_invested, 2),
        "portfolio_market_value_inr": round(tot_portfolio_val, 2),
        "portfolio_unrealized_gain_inr": round(tot_unrealized_gain, 2),
        "portfolio_return_pct": round(tot_unrealized_gain / tot_invested * 100, 2),
        "liquid_cash_inr": round(liquid_cash, 2),
        "emergency_cushion_inr": float(latest_nw["SBI_savings"]),
        "credit_card_debt_inr": round(card_debt, 2),
        "home_loan_balance_inr": round(home_loan_balance, 2),
        "home_loan_emi_inr": 83953.0,
        "property_value_inr": round(flat_market_val, 2),
        "estimated_net_worth_inr": round(net_worth, 2)
    }

    # Export All Artifacts
    cashflow.reset_index(drop=True).to_csv(OUTPUT_DIR / "monthly_cashflow.csv", index=False)
    daily_df.to_csv(OUTPUT_DIR / "daily_cashflow.csv", index=False)
    weekly_df.to_csv(OUTPUT_DIR / "weekly_cashflow.csv", index=False)
    variance_df.to_csv(OUTPUT_DIR / "category_budget_variance.csv", index=False)
    needs_wants_summary.to_csv(OUTPUT_DIR / "needs_vs_wants_summary.csv", index=False)
    account_summary.to_csv(OUTPUT_DIR / "account_spend_summary.csv", index=False)
    expense_df.to_csv(OUTPUT_DIR / "cleaned_expenses.csv", index=False)

    with open(OUTPUT_DIR / "expense_kpis.json", "w") as f:
        json.dump(kpis_data, f, indent=4)

    print(f"\n[OK] All Amit Kulkarni artifacts successfully generated in {OUTPUT_DIR.resolve()}")
    for p in sorted(OUTPUT_DIR.glob("*")):
        print(f"     * {p.name:<32} ({p.stat().st_size / 1024:.2f} KB)")

if __name__ == "__main__":
    run_pipeline()
