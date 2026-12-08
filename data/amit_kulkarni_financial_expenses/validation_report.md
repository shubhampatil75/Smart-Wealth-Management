# Validation report

Generated from the files in this folder. 50 PASS / 0 FAIL.

| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | Date range is 2017-01-01 .. 2026-09-30, no future dates | PASS | 2017-01-01 -> 2026-09-30, 7,725 rows |
| 2 | Unique txn_id, positive amounts, valid direction | PASS |  |
| 3 | Mint-style file has the same row count | PASS | 7,725 |
| 4 | Transfers net to zero (own-account moves, ATM, card payments) | PASS | net 0.00 |
| 5 | Bank balances never negative | PASS | min HDFC 22,462, min SBI 3,431 |
| 6 | Running balance reconciles: HDFC_SAV | PASS | opening+flows=849,999.76 vs last balance_after=849,999.76 |
| 7 | Running balance reconciles: SBI_SAV | PASS | opening+flows=175,372.52 vs last balance_after=175,372.52 |
| 8 | Running balance reconciles: CASH | PASS | opening+flows=2,950.00 vs last balance_after=2,950.00 |
| 9 | Cash balance never negative | PASS | min 0 |
| 10 | Home-loan EMI debits equal the schedule | PASS | 32 EMIs, ledger 2,686,496.00 vs schedule 2,686,496.00 |
| 11 | Home-loan prepayments match schedule | PASS | 350,000 |
| 12 | Home-loan EMI starts Feb 2024 and rent stops Jan 2024 | PASS | first EMI 2024-02-05, last rent 2024-01-05 |
| 13 | Home-loan outstanding at Sep-2026 equals net-worth file | PASS | 8,446,001 after 32 EMIs; EMI Rs 83,953 |
| 14 | Bike loan: 24 EMIs, Nov-2020 to Oct-2022 | PASS | 24 EMIs, Rs 7,260/month |
| 15 | House price paid to seller = Rs 1.40 cr (token + own + loan) | PASS | 14,000,000; loan disbursed 9,500,000 |
| 16 | Stamp duty + registration = ~6% + Rs 30k | PASS | Rs 8.7L |
| 17 | Card statement closing balance equals ledger outstanding on statement date | PASS | max difference Rs 0.00 |
| 18 | Card payments from bank equal credits on cards | PASS | 2,927,228 |
| 19 | Cards mostly paid in full; some revolve/late events exist | PASS | 98% paid in full; finance charges Rs 373; late fees Rs 2,400 |
| 20 | ICICI card has no spend before Feb 2019 | PASS | 2019-02-03 |
| 21 | No 'BigBasket' before it existed/was adopted (2018-04-01) | PASS | 2018-04-08 |
| 22 | No 'Blinkit' before it existed/was adopted (2022-01-01) | PASS | 2022-01-03 |
| 23 | No 'Zepto' before it existed/was adopted (2022-01-01) | PASS | 2022-06-19 |
| 24 | No 'Netflix' before it existed/was adopted (2018-03-01) | PASS | 2018-03-05 |
| 25 | No 'Spotify' before it existed/was adopted (2019-03-01) | PASS | 2019-03-12 |
| 26 | No 'Zudio' before it existed/was adopted (2020-01-01) | PASS | 2020-03-18 |
| 27 | No 'Meesho' before it existed/was adopted (2020-01-01) | PASS | 2020-02-22 |
| 28 | No 'Rapido' before it existed/was adopted (2019-06-01) | PASS | 2019-06-11 |
| 29 | No 'Cult.fit' before it existed/was adopted (2022-03-01) | PASS | 2022-03-12 |
| 30 | No 'Country Delight' before it existed/was adopted (2019-06-01) | PASS | 2019-06-03 |
| 31 | UPI share of small payments rises over time; cash share falls | PASS | 2017: UPI 14%/cash 39%; 2018: UPI 26%/cash 26%; 2019: UPI 38%/cash 14%; 2020: UPI 51%/cash 12%; 2021: UPI 57%/cash 6%; 2022: UPI 62%/cash 2%; 2023: UPI 58%/cash 2%; 2024: UPI 64%/cash 2%; 2025: UPI 63%/cash 1%; 2026: UPI 64%/cash 2% |
| 32 | COVID: discretionary spend in Apr-2020 collapses vs Apr-2019 | PASS | Apr-19 Rs 17,663 -> Apr-20 Rs 328 (2%); Feb-20 Rs 14,420 |
| 33 | COVID: grocery spend does not collapse (stays/ rises) | PASS | Apr-19 Rs 3,780 -> Apr-20 Rs 6,043 |
| 34 | No travel spend during Mar-25..Aug-2020 | PASS |  |
| 35 | Festive seasonality: Oct+Nov online shopping > average of other months | PASS | Oct/Nov avg 156,297 vs rest 37,689 |
| 36 | COVID window (Mar-Dec 2020) is the heaviest buying year | PASS | 2018: 0.47L; 2019: 0.43L; 2020: 3.19L; 2021: 0.53L; 2022: 0.75L; 2023: 0.70L; 2024: 0.18L; 2025: 0.58L; 2026: 0.45L |
| 37 | COVID window share of all buys is 30%+ | PASS | 44% of Rs 7.3L |
| 38 | COVID buying tilted to mid+small caps | PASS | Large 38%, Mid 33%, Small 29% |
| 39 | Portfolio = 2 large + 2 mid + 2 small caps | PASS | {'Large': np.int64(2), 'Mid': np.int64(2), 'Small': np.int64(2)} |
| 40 | Every trade falls on a trading day, qty is whole shares, price>0 | PASS |  |
| 41 | Holdings reconcile to trades + corporate actions | PASS | see portfolio_holdings.csv; qty shown in as-traded shares after splits/bonus |
| 42 | Market low is on 23-Mar-2020 (Nifty ~7,600) and it recovers above the Feb-2020 level by Dec-2020 | PASS | low 7,610 on 2020-03-23, 31-Dec-2020 13,980 |
| 43 | Home-loan EMI is 35-55% of his take-home (typical metro stretch) | PASS | avg 46% (with spouse contribution of household income ~40%) |
| 44 | 12 months of salary credits per year, 117 in total | PASS | 117 |
| 45 | Savings rate sensible each year (-15%..55%; house-setup year can be negative) | PASS | 2017: 14%; 2018: 16%; 2019: 15%; 2020: 22%; 2021: 21%; 2022: 33%; 2023: 50%; 2024: -9%; 2025: 17%; 2026: 20% |
| 46 | Net worth positive throughout and rising after 2022 | PASS | Jan-2017 Rs 6.7L -> Sep-2026 Rs 123.0L (house est. 164L, home loan 84L) |
| 47 | Net-worth bank balances match ledger at Sep-2026 | PASS |  |
| 48 | monthly_cashflow: Net_Savings = Income - Expenses | PASS |  |
| 49 | Expense classification: investment/property/transfer rows excluded from Total_Expenses | PASS | by txn_type |
| 50 | Planted anomalies exist and are all large or one-off | PASS | 21 rows, tags: ['bike_purchase', 'child_birth', 'covid_infection', 'home_interiors', 'house_purchase', 'medical_event'] |