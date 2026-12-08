# Data dictionary

## transactions.csv
| Column | Meaning |
|---|---|
| `txn_id` | `TXN000001…`, in date/time order |
| `date`, `time` | ISO date, HH:MM (time is illustrative) |
| `account` / `account_name` | `HDFC_SAV`, `SBI_SAV`, `CASH`, `HDFC_CC`, `ICICI_AMZ` and a readable label |
| `description` | Clean merchant / purpose |
| `narration` | Raw-style bank string (`UPI-SWIGGY-swiggy@ybl-…`, `NEFT CR-…`, `ACH D- …`, `POS …`, card `MERCHANT CITY IN`) |
| `amount` | Positive rupees |
| `direction` | `debit` (money out of the account, or a card charge) / `credit` |
| `category`, `subcategory` | Mint-style categories plus extras (`Family Support`, `Property`, `Investments`, …) |
| `txn_type` | See below |
| `payment_mode` | `UPI, Cash, Credit Card, Debit Card, NetBanking, NACH, NEFT, IMPS, RTGS, ECS, ATM, Auto-credit` |
| `is_transfer` | True for card payments, ATM withdrawals and own-account transfers (exclude from spending) |
| `is_recurring` | Salary, rent, EMIs, subscriptions, premiums, fixed monthly bills |
| `is_anomaly` | Planted one-off events (ground truth for anomaly detection) |
| `event_tag` | e.g. `covid_lockdown`, `covid_dip_buy`, `house_purchase`, `trip_goa_2021`, `child_birth`, `job_switch` |
| `balance_after` | Bank/cash: balance. Credit card: amount outstanding |

### txn_type
`expense` · `income` · `transfer` · `investment` (money into stocks/MF/PPF/FD) · `redemption` (money back from investments, EPF) ·
`loan_emi` · `loan_prepayment` · `loan_disbursal` · `property` (purchase payments, stamp duty) · `deposit` (rent deposit, refundable) ·
`refund` (insurance claim, card rewards) · `one_off_inflow` (family help for the house)

## Other files (key columns)
* **monthly_cashflow.csv**: `Month, Total_Income, Living_Expenses, EMI_Payments, Total_Expenses (=living+EMI), Net_Savings, Savings_Rate_pct, Investments_Made, Loan_Prepayment`. Refunds reduce living expenses; investments are *not* expenses.
* **net_worth_monthly.csv**: bank/cash/Zerodha cash, `Stocks`, `Mutual_fund` (NAV proxy = Nifty/100), `FD`, `PPF`, `EPF`, `House_value_est`, loans and card dues, `Net_Worth`, `Liquid_Assets`.
* **loan_schedule.csv**: `loan_id, installment_no, due_date, opening_balance, rate_pct, emi, interest, principal, prepayment, closing_balance, after_data_end`.
* **credit_card_statements.csv**: `card, statement_date, period_start/end, previous_statement_balance, payments_received, unpaid_carried_over, purchases, refunds_credits, finance_charges, late_fee, annual_fee, gst, closing_balance, minimum_due, due_date, amount_paid, paid_date, status`.
* **portfolio_trades.csv**: `trade_id, date, ticker, company, cap_tier, side, quantity, price, gross_value, stt, exchange_charges, sebi_charges, stamp_duty, gst, dp_charges, total_charges, net_amount, holding_after, avg_cost_after, rationale` (`covid_dip_buy`, `regular_buy`, `sell_for_house_down_payment`). Quantities and prices are *as traded* (before later splits/bonus).
* **portfolio_holdings.csv**: snapshot at 30-Sep-2026 in today's share count, with `unrealised_pnl`, `weight_pct`, `xirr_pct`.
* **stock_prices_daily.csv**: `close_as_traded`, `close_adjusted` (current-share basis), `source` (MODELLED or real).
