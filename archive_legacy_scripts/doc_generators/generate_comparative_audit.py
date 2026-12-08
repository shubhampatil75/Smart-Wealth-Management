"""
Smart Wealth Management — Module 8: Longitudinal Tri-Client Comparative Audit Generator
Generates:
1. data/three_clients_comparison.json (Comprehensive 25-Dimension Matrix across Rahul, Amit, and Rohit)
2. data/amit_vs_rahul_comparison.json (Backwards compatibility for 2-client views)
"""

import json
from pathlib import Path

def generate_tri_client_audit():
    data_dir = Path("data")
    data_dir.mkdir(parents=True, exist_ok=True)

    metrics = [
        (
            "Longitudinal Span",
            "117 Months (Jan 2017 – Sep 2026)",
            "117 Months (Jan 2017 – Sep 2026)",
            "117 Months (Jan 2017 – Sep 2026)",
            "Profile & Inflow Dynamics"
        ),
        (
            "Transaction Count",
            "31,887 transactions",
            "24,845 transactions",
            "27,025 transactions",
            "Profile & Inflow Dynamics"
        ),
        (
            "Profile & Life Stage",
            "Single / Independent, IT Professional (Pune)",
            "Married, 1 Child (Age 5), Tech Architect (Wakad)",
            "Married, 1 Toddler (born 2024), Mechanical Eng (Pune)",
            "Profile & Inflow Dynamics"
        ),
        (
            "Gross Inflow / Total Income",
            "₹1,45,80,684 (₹1.46 Cr)",
            "₹1,73,73,000 (₹1.74 Cr)",
            "₹88,45,473 (~₹88.45 Lakh)",
            "Profile & Inflow Dynamics"
        ),
        (
            "Starting Salary (Jan 2017)",
            "₹72,301 / month",
            "₹61,000 / month",
            "₹25,000 / month",
            "Profile & Inflow Dynamics"
        ),
        (
            "Latest Monthly Income (Sep 2026)",
            "₹1,65,193 / month",
            "₹1,93,079 / month",
            "₹1,24,879 / month (Dual-Earner)",
            "Profile & Inflow Dynamics"
        ),
        (
            "Career Salary Growth Velocity",
            "+128.5% over 10 years",
            "+216.5% over 10 years",
            "+399.5% over 10 years (Fastest Inflow Multiplier 🚀)",
            "Profile & Inflow Dynamics"
        ),
        (
            "Total Living Expenses & EMIs",
            "₹91,25,829 (~₹91.26 Lakh)",
            "₹1,38,36,000 (~₹1.38 Crore)",
            "₹78,13,543 (~₹78.14 Lakh)",
            "Spending & Savings Rate"
        ),
        (
            "Cumulative Net Savings",
            "₹54,54,855 (~₹54.55 Lakh)",
            "₹35,37,000 (~₹35.37 Lakh)",
            "₹10,31,930 (~₹10.32 Lakh)",
            "Spending & Savings Rate"
        ),
        (
            "10-Year Career Savings Rate",
            "37.41% (Highest Frugality 🏆)",
            "20.36% (Balanced Family Lifestyle)",
            "11.67% (Capitalized into Home Purchase)",
            "Spending & Savings Rate"
        ),
        (
            "50/30/20 Rule: Needs Share",
            "52.8% of Living Outflows",
            "58.4% of Living Outflows",
            "62.5% of Living Outflows (Family Priority)",
            "Spending & Savings Rate"
        ),
        (
            "50/30/20 Rule: Wants Share",
            "47.2% of Living Outflows",
            "41.6% of Living Outflows",
            "37.5% of Living Outflows",
            "Spending & Savings Rate"
        ),
        (
            "Current Monthly Burn Rate",
            "₹1,39,500/mo (₹55K bills + ₹84.5K EMI)",
            "₹1,26,900/mo (₹52.4K bills + ₹74.5K EMI)",
            "₹84,762/mo (₹41.4K bills + ₹43.4K EMI)",
            "Spending & Savings Rate"
        ),
        (
            "Free Monthly Cash Surplus",
            "₹25,693 / month",
            "₹66,179 / month (Top Cashflow Driver)",
            "₹31,722 / month (25.4% monthly savings rate)",
            "Spending & Savings Rate"
        ),
        (
            "Real Estate Asset (Pune 2BHK)",
            "₹1,40,00,000 (Bought Apr 2025 for ₹1.35 Cr)",
            "₹1,64,08,000 (Bought Jan 2024 for ₹1.45 Cr)",
            "₹72,00,000 (Bought Apr 2025 for ₹65.0 Lakh)",
            "Real Estate & Debt Amortization"
        ),
        (
            "Home Loan Outstanding Balance",
            "₹1,03,17,767 (17 EMIs, ₹0 prepayments)",
            "₹84,46,472 (32 EMIs + 2 Prepayments ₹3.5L)",
            "₹48,56,313 (17 EMIs, ₹0 prepayments)",
            "Real Estate & Debt Amortization"
        ),
        (
            "Net Home Equity Created",
            "₹36,82,233 (26.3% of Property Value)",
            "₹79,61,528 (48.5% of Property Value - Leader 🏆)",
            "₹23,43,687 (32.6% of Property Value)",
            "Real Estate & Debt Amortization"
        ),
        (
            "Liquid Bank Cash Reserves",
            "₹32,10,533 (Cash-heavy in SBI/HDFC)",
            "₹10,49,507 (Lean buffer in HDFC/SBI)",
            "₹14,50,000 (HDFC ₹8.5L + ICICI ₹6.0L)",
            "Consolidated Balance Sheet"
        ),
        (
            "Emergency Buffer Runway",
            "11.5 Months (vs routine OpEx bills)",
            "7.5 Months (vs full living burn)",
            "17.1 Months (Longest Family Fortress 🛡️)",
            "Consolidated Balance Sheet"
        ),
        (
            "Equity Portfolio Invested",
            "₹29,95,788 (10 holdings: 5 Stocks + 5 Funds)",
            "₹5,73,600 (6 concentrated high-growth stocks)",
            "₹13,82,346 (7 holdings: 5 Stocks + 1 Index + Gold)",
            "Equities & Capital Alpha"
        ),
        (
            "Equity Portfolio Current Valuation",
            "₹57,95,048 (Systematic Compounding Anchor)",
            "₹16,87,915 (High-Conviction Satellite Book)",
            "₹25,75,465 (Balanced Growth & Defense)",
            "Equities & Capital Alpha"
        ),
        (
            "Equity Portfolio Net Gain & Return",
            "+₹27,99,260 (+93.44% Net Gain)",
            "+₹11,14,315 (+194.25% Net Gain - 7x Alpha 🚀)",
            "+₹11,93,119 (+86.31% Net Gain - Tata Motors +181.6% 🏎️)",
            "Equities & Capital Alpha"
        ),
        (
            "Total Consolidated Assets (Sep 2026)",
            "₹2,30,05,581 (~₹2.30 Crore)",
            "₹2,07,73,580 (~₹2.08 Crore)",
            "₹1,12,25,465 (~₹1.12 Crore)",
            "Consolidated Balance Sheet"
        ),
        (
            "Total Liabilities (Debt Outstanding)",
            "₹1,03,61,017 (Home Loan + ₹43K card debt)",
            "₹84,75,054 (Home Loan + revolving balance)",
            "₹48,56,313 (Home Loan, ₹0 credit card debt)",
            "Consolidated Balance Sheet"
        ),
        (
            "Consolidated Net Worth",
            "₹1,26,44,564 (~₹1.26 Crore)",
            "₹1,22,98,526 (~₹1.23 Crore)",
            "₹63,69,152 (~₹63.69 Lakh)",
            "Consolidated Balance Sheet"
        ),
        (
            "Financial Health Grade",
            "85.0 / 100 (Institutional Grade AAA)",
            "80.4 / 100 (Prime Grade AA)",
            "78.2 / 100 (Prime Grade AA)",
            "Consolidated Balance Sheet"
        )
    ]

    # Structure 3-Client comparison
    tri_dict = {}
    two_dict = {}
    for dim, r_val, a_val, ro_val, cat in metrics:
        tri_dict[dim] = {
            "Rahul": r_val,
            "Amit": a_val,
            "Rohit": ro_val,
            "Category": cat
        }
        two_dict[dim] = {
            "Rahul": r_val,
            "Amit": a_val,
            "Category": cat
        }

    with open("data/three_clients_comparison.json", "w", encoding="utf-8") as f:
        json.dump(tri_dict, f, indent=4, ensure_ascii=False)

    with open("data/amit_vs_rahul_comparison.json", "w", encoding="utf-8") as f:
        json.dump(two_dict, f, indent=4, ensure_ascii=False)

    print("[SUCCESS] Successfully generated:")
    print(" - data/three_clients_comparison.json (3 Clients, 26 Dimensions)")
    print(" - data/amit_vs_rahul_comparison.json (Backwards compatibility)")

if __name__ == "__main__":
    generate_tri_client_audit()
