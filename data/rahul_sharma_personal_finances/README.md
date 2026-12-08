# Synthetic Indian Personal Finance Dataset — Rahul Sharma

**Synthetic data only. No real person, bank account, card, employer, property, fund, NAV, or transaction is represented.**
Date coverage: 2017-01-01 through 2026-09-30 inclusive.
Currency: INR.

## Scenario
Rahul Sharma is a fictional salaried professional living in Pune, Maharashtra. Net monthly salary begins around INR 72,000 in 2017 (within the requested INR 60,000–100,000 starting band), rising over time. He buys a commuter motorcycle in June 2020 using a INR 100,000 loan and INR 20,000 down payment; the synthetic EMI is INR 4,628 for 24 months from July 2020 through June 2022. He purchases a INR 1.40 crore 2 BHK apartment in April 2025, with a INR 35 lakh down payment, a INR 1.05 crore 25-year home loan, and INR 8.5 lakh modeled registration/stamp-duty costs. Home EMI is modeled at INR 84,500/month from May 2025.

## Down payment funding
The synthetic scenario explicitly records INR 25 lakh of accumulated savings moved from a separately identified accumulated-savings/term-deposit reserve (BANK004) and INR 10 lakh of one-time family assistance. The property purchase settlement funded by the home loan is represented as a memo-only ledger row and excluded from cash account balance reconciliation. The down payment and closing costs are actual cash outflows in the synthetic bank ledger. This is a simplified scenario and not a lending/affordability assessment.

## Files
- `transactions.csv`: detailed master ledger, including expenses, salary, internal transfers, card purchases and payments, loan payments, and property-related events.
- `accounts.csv`: synthetic bank accounts and opening balances, including BANK004 accumulated-savings/term-deposit reserve.
- `credit_cards.csv`: two synthetic credit cards and billing metadata.
- `loans.csv`: two synthetic loans and terms.
- `loan_schedule.csv`: amortization schedules with monthly principal/interest splits.
- `investments_master.csv`: five synthetic fund-style holdings plus five direct-equity holdings named after real listed Indian companies. Company names/tickers are real; Rahul's purchase dates, prices, quantities and returns in this personal scenario are simulated.
- `real_stock_annual_history.csv`: sourced historical annual closing-price/return reference data for Reliance Industries, HDFC Bank, Infosys, Tata Motors and Eternal. This is actual market-reference data from the listed source pages; 2026 figures are partial-year/YTD and source as-of dates differ. It is annual summary data, not a complete daily price series.
- `investments.csv`: fund-style and direct-equity purchases, units, synthetic NAV/prices, and COVID-accelerated contributions. Direct-equity company names include Reliance Industries Ltd (RELIANCE), HDFC Bank Ltd (HDFCBANK), Infosys Ltd (INFY), Tata Motors Ltd (TATAMOTORS), and Eternal Ltd (ETERNAL; formerly Zomato Ltd). These are real listed companies, but all portfolio activity and prices in this dataset are simulated, not Rahul's real investments or actual historical prices.
- `portfolio_valuations.csv`: monthly end valuation, invested capital, and unrealized gain/loss by holding.
- `income_history.csv`: monthly salary and bonus assumptions.
- `account_balances_summary.csv`: opening and closing balances by bank/card account.
- `monthly_summary.csv`: monthly summary for analysis.
- `data_dictionary.csv`: selected field definitions.

## Itemization and balance notes
Expense and card-purchase records are expanded into multiple smaller itemized synthetic purchase records. The itemized components preserve the original amount totals, while keeping credit-card purchases separate from bill repayments. BANK004 starts with a synthetic opening accumulated-savings reserve of INR 25 lakh to make the documented home-purchase funding source explicit.

## Important modeling notes
1. Every row is labeled synthetic.
2. `amount_inr` is positive; `direction` defines inflow/outflow.
3. Internal transfers are not income or expenses. Investment funding transfers are recorded in the master ledger and the detailed purchases are in `investments.csv`; do not count both as consumption.
4. Card purchases are counted as expenses at purchase time. Credit-card bill payments are liability settlements and must not be counted as expenses again.
5. `CARD001` and `CARD002` ledger balances represent outstanding payable liability (positive means due), not cash.
6. Lender-funded purchase settlements are represented as memo rows with `reconciliation_scope=memo_only_excluded_from_balance`; they are excluded from bank cash balances to avoid falsely making cash negative.
7. The investment NAV/returns are synthetic simulated values, not real historical market data. COVID-era contributions are increased in selected 2020–2021 months; simulated NAVs also include a March 2020 drawdown and subsequent recovery behavior.
8. Monthly portfolio valuation is a synthetic model. It is not financial advice, a real fund return series, or a tax calculation.
9. The loan schedule uses fixed illustrative interest rates and EMIs. Real lender amortization can differ due to fees, rate changes, rounding, and payment timing.
10. Inspect the account balance summary for account-level balances and assumptions; card accounts represent liabilities, not cash. The reserve account and family assistance are explicit funding assumptions for the home purchase. Use `running_balance_inr` and `account_balances_summary.csv` to inspect them.


Further itemization: the master ledger contains multiple small synthetic sub-purchases for expense categories. These component rows preserve the original amounts and dates and are intended for transaction-level analytics.


## Direct-equity company holdings (added)
The synthetic portfolio now includes Reliance Industries Ltd, HDFC Bank Ltd, Infosys Ltd, Tata Motors Ltd, and Eternal Ltd (formerly Zomato Ltd). The listed companies and ticker symbols are real. The fictional investor Rahul Sharma, purchase amounts/dates, prices, units and returns are generated for this dataset and must not be interpreted as actual transactions or historical market prices. Direct-equity entries are in `investments.csv` and `portfolio_valuations.csv`; they are investment-ledger simulations and are not separately itemized as new bank-ledger outflows in `transactions.csv`.


## Real company market data vs. fictional personal activity
`real_stock_annual_history.csv` is a separate reference table with actual market-history summary values for the five named companies. Source URLs are included row-by-row. The source providers use different corporate-action adjustment conventions, so do not treat this file as a perfectly harmonized total-return series. The 2026 observations are partial-year and their as-of dates are recorded.

Rahul is fictional. The `investments.csv` purchase dates, amounts, units and prices, and `portfolio_valuations.csv` holdings/market values remain simulated scenario data. The historical reference file does **not** prove that Rahul bought shares on those dates, and the annual close data is not used to calculate the fictional portfolio values. For analysis that requires true historical purchase executions and daily price-based portfolio returns, replace the scenario purchases with an explicitly defined strategy (for example, monthly purchases on the last trading day) and calculate quantities using actual daily historical prices.
