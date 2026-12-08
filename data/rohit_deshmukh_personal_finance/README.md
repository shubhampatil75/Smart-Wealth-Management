# Rohit Deshmukh — Synthetic Household Finance Dataset
Fictional married middle-class Mechanical Design Engineer in Pune, with a spouse who works as a school teacher and one child. Dates: 2017-01-01 through 2026-09-30. Currency: INR.

## Provenance and limitations
Rohit, his spouse, salary history, family events, transactions, loan details, stock trades, quantities, simulated trade prices, and portfolio valuations are fictional scenario data. The five listed-company identities are real: HDFC Bank (HDFCBANK), Infosys (INFY), Reliance Industries (RELIANCE), Tata Motors (TATAMOTORS), and Eternal Ltd (formerly Zomato; ticker/name mapping needs care). `real_stock_history.csv` is a source-ready template only; it intentionally does not invent market prices. Obtain verified daily/monthly prices from NSE or another reputable data provider before computing actual market returns. Personal trade prices are not historical stock prices. This dataset is for analytics practice, not financial advice.

## Scenario assumptions
- Pune, married, one child born in 2024; spouse income begins in 2019.
- Apartment price ₹65 lakh, purchase April 2025, ₹15 lakh down payment, ₹50 lakh home loan; illustrative 8.5% rate and ₹43,400 EMI.
- Two-wheeler purchased June 2021 for ₹1.2 lakh, ₹30,000 down payment, ₹90,000 loan, 24-month illustrative EMI.
- Salary, household costs and investment behavior are modeled assumptions, not verified facts.
- Transactions include transfers; exclude internal transfers from consolidated income/expense. Card purchases and card settlements should not be double-counted.
- Account balances are simplified flow-derived totals and are not reconciled bank statements.
- Home-loan EMI is rounded; use the loan schedule with caution for exact amortization.

## Files
transactions.csv, accounts.csv, credit_cards.csv, loans.csv, loan_schedule.csv, income_history.csv, investments_master.csv, investments.csv, portfolio_valuations.csv, real_stock_history.csv, monthly_summary.csv, account_balances_summary.csv, financial_goals.csv, data_dictionary.csv, quality_checks.json.
