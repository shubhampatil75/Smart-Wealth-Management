"""
Generate beginner-level app.py for D:\Imarticus Learning- PGA 45\CP2 Project\cp2\app.py
"""

code = '''"""
=============================================================================
SMART WEALTH MANAGEMENT — BEGINNER LEVEL PROJECT (CP2)
Course: Post Graduate Program in Data Science & Analytics (Imarticus Learning)
Student Name: Shubham Dinkar Patil
Project Guide: Ms. Jagruti Pawshe
=============================================================================
This is a clean, simple, beginner-friendly Streamlit web application.
It contains 4 core modules:
1. Personal Expense Tracker (Pandas groupby and bar chart)
2. News Sentiment Analysis (TF-IDF + Logistic Regression)
3. Portfolio Risk & Return (Daily returns, volatility, Sharpe ratio)
4. Simple AI Financial Advisor (Rule-based emergency buffer & asset allocation)
"""

import os
from pathlib import Path
import pandas as pd
import numpy as np
import streamlit as st
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

# -----------------------------------------------------------------------------
# 1. PAGE SETUP
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="Smart Wealth Management (Beginner Edition)",
    page_icon="💰",
    layout="wide"
)

# App Title & Subtitle
st.title("💰 Smart Wealth Management Platform")
st.caption("Capstone Project 2 (CP2) • Imarticus Learning PGA 45 • Student: Shubham Patil")

# Define Data Directory Path
DATA_DIR = Path("data")

# -----------------------------------------------------------------------------
# 2. HELPER FUNCTIONS (SIMPLE DATA LOADING)
# -----------------------------------------------------------------------------

@st.cache_data
def load_expense_data():
    """
    Step 1: Read the personal transactions CSV file using pandas.
    Clean the date column and numeric amounts.
    """
    file_path = DATA_DIR / "personal_transactions.csv"
    if not file_path.exists():
        st.error(f"File not found: {file_path}")
        return None
    
    df = pd.read_csv(file_path)
    # Convert Date column to datetime format
    df["Date"] = pd.to_datetime(df["Date"])
    # Convert Amount column to numeric numbers
    df["Amount"] = pd.to_numeric(df["Amount"], errors="coerce").fillna(0)
    return df


@st.cache_resource
def train_sentiment_model():
    """
    Step 2: Train a simple Logistic Regression model for sentiment analysis.
    Uses standard TF-IDF Vectorizer on Financial PhraseBank news sentences.
    Labels: 0 = Negative, 1 = Neutral, 2 = Positive
    """
    file_path = DATA_DIR / "financial_phrasebank.csv"
    if not file_path.exists():
        return None, None, 0.0

    df = pd.read_csv(file_path)
    X = df["sentence"]
    y = df["label"]

    # Split data into 80% training and 20% testing
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.20, random_state=42, stratify=y
    )

    # Convert text to TF-IDF feature numbers
    vectorizer = TfidfVectorizer(max_features=2500)
    X_train_vec = vectorizer.fit_transform(X_train)
    X_test_vec = vectorizer.transform(X_test)

    # Train standard Logistic Regression
    model = LogisticRegression(max_iter=1000)
    model.fit(X_train_vec, y_train)

    # Evaluate accuracy score on the test set
    y_pred = model.predict(X_test_vec)
    accuracy = accuracy_score(y_test, y_pred)

    return model, vectorizer, accuracy


@st.cache_data
def load_stock_data():
    """
    Step 3: Load historical closing stock prices for major companies and benchmarks.
    """
    tickers = ["RELIANCE_NS", "TCS_NS", "INFY_NS", "HDFCBANK_NS", "GLD", "NSEI"]
    price_dict = {}

    for ticker in tickers:
        p_path = DATA_DIR / "market_prices" / f"{ticker}.csv"
        if p_path.exists():
            df_stock = pd.read_csv(p_path)
            # Find the date column
            date_col = [c for c in df_stock.columns if "date" in c.lower()][0]
            df_stock["Date"] = pd.to_datetime(df_stock[date_col])
            # Pick Close or Adj Close column
            close_col = "Close" if "Close" in df_stock.columns else ("Adj Close" if "Adj Close" in df_stock.columns else df_stock.columns[1])
            df_stock = df_stock.sort_values("Date").dropna(subset=[close_col])
            price_dict[ticker] = df_stock.set_index("Date")[close_col]

    prices_df = pd.DataFrame(price_dict).dropna()
    return prices_df


# -----------------------------------------------------------------------------
# 3. SIDEBAR NAVIGATION
# -----------------------------------------------------------------------------
st.sidebar.header("📌 Project Modules")
module_choice = st.sidebar.radio(
    "Select a Module to Explore:",
    [
        "1. Personal Expense Tracker",
        "2. News Sentiment Analysis",
        "3. Portfolio Risk & Return",
        "4. AI Financial Advisor"
    ]
)

st.sidebar.markdown("---")
st.sidebar.info(
    "**About this Version**:\\n"
    "Written in simple, clean, beginner-level Python using standard Pandas, "
    "Scikit-Learn, and Streamlit."
)

# -----------------------------------------------------------------------------
# MODULE 1: PERSONAL EXPENSE TRACKER
# -----------------------------------------------------------------------------
if module_choice == "1. Personal Expense Tracker":
    st.header("📊 Module 1: Personal Expense & Cash Flow Tracker")
    st.write("This module analyzes personal banking transactions to calculate income, expenses, and savings.")

    df_tx = load_expense_data()

    if df_tx is not None:
        # Separate Inflows (Income) and Outflows (Expenses)
        inflows = df_tx[(df_tx["Transaction Type"] == "credit") & (df_tx["Category"] == "Paycheck")]
        outflows = df_tx[(df_tx["Transaction Type"] == "debit") & (df_tx["Category"] != "Credit Card Payment")]

        total_income = float(inflows["Amount"].sum())
        total_expense = float(outflows["Amount"].sum())
        net_savings = total_income - total_expense
        savings_rate = (net_savings / total_income * 100) if total_income > 0 else 0

        # Display Top Metrics Cards
        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Total Income Captured", f"${total_income:,.2f}")
        col2.metric("Total Living Expenses", f"${total_expense:,.2f}")
        col3.metric("Net Cumulative Savings", f"${net_savings:,.2f}")
        col4.metric("Average Savings Rate", f"{savings_rate:.1f}%")

        st.markdown("---")

        # Category-wise Spending Breakdown
        st.subheader("Top Spending Categories")
        cat_summary = outflows.groupby("Category")["Amount"].sum().sort_values(ascending=False).head(10)
        st.bar_chart(cat_summary)

        # 50/30/20 Budget Check
        st.subheader("50/30/20 Budget Rule Check")
        st.write("The 50/30/20 rule recommends spending 50% on Needs, 30% on Wants, and saving 20%.")
        
        needs_categories = ["Mortgage & Rent", "Groceries", "Utilities", "Gas & Fuel", "Health & Fitness", "Auto & Transport"]
        needs_spend = outflows[outflows["Category"].isin(needs_categories)]["Amount"].sum()
        wants_spend = total_expense - needs_spend

        pct_needs = (needs_spend / total_income * 100) if total_income > 0 else 0
        pct_wants = (wants_spend / total_income * 100) if total_income > 0 else 0
        pct_savings = savings_rate

        budget_df = pd.DataFrame({
            "Budget Component": ["Needs (Living Essentials)", "Wants (Lifestyle & Dining)", "Savings & Investments"],
            "Recommended Target": ["50.0%", "30.0%", "20.0%"],
            "Actual Percentage": [f"{pct_needs:.1f}%", f"{pct_wants:.1f}%", f"{pct_savings:.1f}%"],
            "Total Amount": [f"${needs_spend:,.2f}", f"${wants_spend:,.2f}", f"${net_savings:,.2f}"]
        })
        st.table(budget_df)

        with st.expander("🔍 View Raw Transactions Table (First 15 Rows)"):
            st.dataframe(df_tx.head(15))


# -----------------------------------------------------------------------------
# MODULE 2: NEWS SENTIMENT ANALYSIS
# -----------------------------------------------------------------------------
elif module_choice == "2. News Sentiment Analysis":
    st.header("📰 Module 2: Financial News Sentiment Analysis")
    st.write("This module uses a trained Machine Learning model (Logistic Regression) to classify financial news.")

    model, vectorizer, accuracy = train_sentiment_model()

    if model is not None:
        st.success(f"✅ Machine Learning Model Loaded! (Test Accuracy: **{accuracy:.2%}**)")

        st.subheader("Test the Model with Your Own Headline")
        user_headline = st.text_input(
            "Enter a financial headline:",
            "HDFC Bank net profit jumps 15% with robust loan growth in Q2"
        )

        if st.button("Predict Sentiment"):
            # Transform user input with our trained vectorizer
            vec_input = vectorizer.transform([user_headline])
            prediction = model.predict(vec_input)[0]

            label_map = {0: "Negative 🔴", 1: "Neutral ⚪", 2: "Positive 🟢"}
            predicted_label = label_map.get(prediction, "Neutral")

            st.markdown(f"### Predicted Sentiment: **{predicted_label}**")

        st.markdown("---")
        st.subheader("Sample Tested Headlines")
        samples = [
            ("Reliance Industries revenue surges 22% on strong retail and oil performance", "Positive 🟢"),
            ("Tech stocks plunge as inflation fears rise and central bank hikes rates", "Negative 🔴"),
            ("Company to hold annual general meeting on Thursday afternoon", "Neutral ⚪")
        ]
        sample_df = pd.DataFrame(samples, columns=["Financial News Headline", "Expected Sentiment"])
        st.table(sample_df)


# -----------------------------------------------------------------------------
# MODULE 3: PORTFOLIO RISK & RETURN
# -----------------------------------------------------------------------------
elif module_choice == "3. Portfolio Risk & Return":
    st.header("📈 Module 3: Portfolio Risk & Return Analysis")
    st.write("This module calculates the annual return, volatility (risk), and Sharpe ratio of major assets.")

    prices_df = load_stock_data()

    if prices_df is not None and not prices_df.empty:
        # Calculate daily percentage returns
        daily_returns = prices_df.pct_change().dropna()

        # Annualized metrics (252 trading days per year)
        annual_returns = daily_returns.mean() * 252
        annual_volatility = daily_returns.std() * np.sqrt(252)
        risk_free_rate = 0.065  # 6.5% Indian 10-Year Government Bond rate
        sharpe_ratios = (annual_returns - risk_free_rate) / annual_volatility

        # Build comparison table
        metrics_df = pd.DataFrame({
            "Asset Name": ["Reliance Industries", "Tata Consultancy Services", "Infosys", "HDFC Bank", "SPDR Gold Trust", "NIFTY 50 Benchmark"],
            "Annual Return": [f"{annual_returns[c]:.2%}" for c in prices_df.columns],
            "Annual Risk (Volatility)": [f"{annual_volatility[c]:.2%}" for c in prices_df.columns],
            "Sharpe Ratio": [f"{sharpe_ratios[c]:.2f}" for c in prices_df.columns]
        }, index=prices_df.columns)

        st.subheader("Individual Asset Performance Leaderboard")
        st.dataframe(metrics_df, use_container_width=True)

        st.markdown("---")
        st.subheader("Compare 3 Simple Investment Portfolios")
        st.write("Choose a portfolio strategy based on your risk tolerance:")

        strategy = st.selectbox(
            "Select Investment Strategy:",
            ["1. Conservative (Low Risk: 20% Stocks, 50% Debt/FD, 30% Gold)",
             "2. Balanced (Moderate Risk: 50% Stocks, 30% Debt/FD, 20% Gold)",
             "3. Aggressive (High Growth: 80% Stocks, 10% Debt/FD, 10% Gold)"]
        )

        if "Conservative" in strategy:
            exp_ret = 0.095  # 9.5%
            exp_vol = 0.065  # 6.5%
            st.info("🛡️ **Conservative Portfolio**: Designed for capital preservation with low volatility and steady FD/Gold cushions.")
        elif "Balanced" in strategy:
            exp_ret = 0.135  # 13.5%
            exp_vol = 0.110  # 11.0%
            st.info("⚖️ **Balanced Portfolio**: Balances steady wealth compounding with moderate equity exposure.")
        else:
            exp_ret = 0.178  # 17.8%
            exp_vol = 0.165  # 16.5%
            st.info("🚀 **Aggressive Portfolio**: Focused on maximum long-term compounding across top equities.")

        col_a, col_b, col_c = st.columns(3)
        col_a.metric("Expected Annual Return (CAGR)", f"{exp_ret:.1%}")
        col_b.metric("Expected Annual Risk (Volatility)", f"{exp_vol:.1%}")
        col_c.metric("Estimated Sharpe Ratio", f"{(exp_ret - risk_free_rate) / exp_vol:.2f}")


# -----------------------------------------------------------------------------
# MODULE 4: SIMPLE AI FINANCIAL ADVISOR
# -----------------------------------------------------------------------------
elif module_choice == "4. AI Financial Advisor":
    st.header("🤖 Module 4: Simple Financial Advisor")
    st.write("Get personalized rule-based financial advice for savings, emergency buffer, and asset allocation.")

    col1, col2 = st.columns(2)
    with col1:
        user_income = st.number_input("Your Monthly Income (₹ or $):", min_value=1000, value=75000, step=5000)
        user_expense = st.number_input("Your Monthly Expenses (₹ or $):", min_value=500, value=40000, step=2000)
    with col2:
        user_savings = st.number_input("Your Current Total Liquid Savings (₹ or $):", min_value=0, value=150000, step=10000)
        user_age = st.slider("Your Age:", min_value=18, max_value=75, value=28)

    if st.button("Generate Financial Recommendation"):
        st.markdown("---")
        st.subheader("💡 Personalized Financial Recommendations")

        # 1. Emergency Fund Calculation (Rule: 6 Months of Living Expenses)
        emergency_needed = user_expense * 6
        current_runway = user_savings / user_expense if user_expense > 0 else 0
        monthly_surplus = user_income - user_expense

        st.write(f"### 1. Emergency Fund Health")
        if user_savings >= emergency_needed:
            st.success(
                f"✅ **Great Job!** Your current savings cover **{current_runway:.1f} months** of living expenses. "
                f"Your 6-month recommended buffer is **{emergency_needed:,.2f}**, so your emergency cushion is safe!"
            )
        else:
            shortfall = emergency_needed - user_savings
            months_to_build = shortfall / monthly_surplus if monthly_surplus > 0 else 12
            st.warning(
                f"⚠️ **Attention Needed!** You currently have **{current_runway:.1f} months** of emergency runway. "
                f"We recommend building a 6-month buffer of **{emergency_needed:,.2f}**. "
                f"You have a shortfall of **{shortfall:,.2f}**, which you can bridge in ~{months_to_build:.0f} months."
            )

        # 2. Monthly Surplus Check
        st.write("### 2. Monthly Cash Flow Health")
        savings_pct = (monthly_surplus / user_income) * 100 if user_income > 0 else 0
        st.info(
            f"You save **{monthly_surplus:,.2f}** per month (**{savings_pct:.1f}%** savings rate). "
            f"This represents your net investing firepower."
        )

        # 3. Age-Based Asset Allocation (100 - Age Rule)
        equity_pct = max(20, min(80, 100 - user_age))
        debt_pct = max(10, user_age - 10)
        gold_pct = 100 - equity_pct - debt_pct

        st.write("### 3. Recommended Asset Allocation (Based on Age & Time Horizon)")
        alloc_df = pd.DataFrame({
            "Asset Class": ["Equities / Stocks", "Debt / Fixed Deposits / Bonds", "Gold / Commodities"],
            "Recommended Percentage": [f"{equity_pct}%", f"{debt_pct}%", f"{gold_pct}%"],
            "Suggested Monthly Investment": [
                f"{monthly_surplus * (equity_pct / 100):,.2f}",
                f"{monthly_surplus * (debt_pct / 100):,.2f}",
                f"{monthly_surplus * (gold_pct / 100):,.2f}"
            ]
        })
        st.table(alloc_df)

'''

out_path = r"D:\Imarticus Learning- PGA 45\CP2 Project\cp2\app.py"
with open(out_path, "w", encoding="utf-8") as f:
    f.write(code)

print(f"Successfully generated beginner app.py at: {out_path} ({len(code)} characters)")
