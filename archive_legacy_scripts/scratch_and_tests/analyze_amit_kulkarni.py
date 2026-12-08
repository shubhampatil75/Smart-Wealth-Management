import pandas as pd
import numpy as np
import json

amit_dir = 'data/amit_kulkarni_financial_expenses/'
tx = pd.read_csv(amit_dir + 'transactions.csv')
cf = pd.read_csv(amit_dir + 'monthly_cashflow.csv')
nw = pd.read_csv(amit_dir + 'net_worth_monthly.csv')
holdings = pd.read_csv(amit_dir + 'portfolio_holdings.csv')
trades = pd.read_csv(amit_dir + 'portfolio_trades.csv')
accounts = pd.read_csv(amit_dir + 'accounts.csv')
loans = pd.read_csv(amit_dir + 'loan_schedule.csv')
cc = pd.read_csv(amit_dir + 'credit_card_statements.csv')
events = pd.read_csv(amit_dir + 'life_events.csv')
mf = pd.read_csv(amit_dir + 'mutual_fund_ledger.csv')

print('=== 1. SALARY EVOLUTION ===')
paychecks = tx[tx['category'] == 'Paycheck'].sort_values('date')
print('Starting Paycheck:', paychecks.iloc[0]['date'], paychecks.iloc[0]['amount'])
print('Latest Paycheck:', paychecks.iloc[-1]['date'], paychecks.iloc[-1]['amount'])
print('Total Paycheck Credits:', paychecks['amount'].sum(), 'Count:', len(paychecks))

print('\n=== 2. MUTUAL FUND LEDGER ===')
print('MF Latest Row:\n', mf.iloc[-1])

print('\n=== 3. LOANS SCHEDULE ===')
for lid, ldf in loans.groupby('loan_id'):
    print(f'Loan: {lid}, Rows: {len(ldf)}, First: {ldf["due_date"].iloc[0]}, Last: {ldf["due_date"].iloc[-1]}, EMI: {ldf["emi"].iloc[0]}, Prepayment sum: {ldf["prepayment"].sum()}')

print('\n=== 4. PROPERTY TRANSACTIONS ===')
prop_tx = tx[tx['txn_type'].isin(['property', 'one_off_inflow', 'loan_disbursal', 'loan_prepayment'])].sort_values('date')
for idx, r in prop_tx.iterrows():
    print(f'{r["date"]} | {r["txn_type"]:<16} | Rs. {r["amount"]:>12,.2f} | {r["description"]}')

print('\n=== 5. ANOMALY TRANSACTIONS ===')
anom = tx[tx['is_anomaly'] == True].sort_values('date')
for idx, r in anom.iterrows():
    print(f'{r["date"]} | {r["event_tag"]:<16} | Rs. {r["amount"]:>12,.2f} | {r["description"]}')

print('\n=== 6. NEEDS VS WANTS (Amit) ===')
exp = tx[tx['txn_type'] == 'expense'].copy()
needs_categories = {
    'Mortgage & Rent', 'Groceries', 'Family Support', 'Health Insurance',
    'Doctor', 'Life Insurance', 'Tuition', 'Utilities', 'Pharmacy',
    'Baby Supplies', 'Mobile Phone', 'Gas & Fuel', 'Internet', 'Taxes',
    'Home Insurance', 'Eyecare', 'Auto Insurance', 'Dentist', 'Education'
}
exp['is_need'] = exp['category'].isin(needs_categories)
needs_total = exp[exp['is_need']]['amount'].sum()
wants_total = exp[~exp['is_need']]['amount'].sum()
tot_exp = exp['amount'].sum()
print(f'Total Expense: Rs. {tot_exp:,.2f}')
print(f'Needs: Rs. {needs_total:,.2f} ({needs_total/tot_exp*100:.2f}%)')
print(f'Wants: Rs. {wants_total:,.2f} ({wants_total/tot_exp*100:.2f}%)')

print('\n=== 7. SAVINGS RATE PROGRESSION BY YEAR ===')
cf['Year'] = cf['Month'].str[:4]
year_cf = cf.groupby('Year').agg({
    'Total_Income': 'sum',
    'Total_Expenses': 'sum',
    'Net_Savings': 'sum',
    'Investments_Made': 'sum'
})
year_cf['Savings_Rate_%'] = (year_cf['Net_Savings'] / year_cf['Total_Income'] * 100).round(2)
print(year_cf)
