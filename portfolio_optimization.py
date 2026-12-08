"""
Smart Wealth Management — Module 3: Portfolio Optimization & Risk Modeling (Multi-Sector Edition)
Performs Modern Portfolio Theory (Markowitz) analysis across Indian Sector Leaders:
- 14 Market Leaders spanning Banking, IT, Conglomerates, FMCG, Auto, Telecom, Pharma, Metals
- NIFTY 50 Benchmark comparison
- Pre-defined Sector Baskets & Dynamic Optimizer (SLSQP)
- 10,000 Monte Carlo Simulations
- Value at Risk (VaR), CVaR, Sortino, Alpha, Beta
"""

from pathlib import Path
import json
import numpy as np
import pandas as pd
import scipy.optimize as sco

DATA_DIR = Path("data")
MARKET_DIR = DATA_DIR / "market_prices"
OUTPUT_DIR = DATA_DIR / "processed" / "portfolio"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

BENCHMARK = "NSEI"
TRADING_DAYS = 252
RISK_FREE_RATE = 0.065  # 6.5% 10-Yr Indian G-Sec Yield

# Master Registry of All Market Leaders across Large-Cap, Mid-Cap, Small-Cap, and Broad Benchmarks
SECTOR_LEADERS = {
    # --- BENCHMARK & GLOBAL MACRO ASSETS ---
    "CRSLDX": {"name": "NIFTY 500 Index", "sector": "Broad Market Benchmark (96% NSE)", "cap_tier": "Global Macro / Index"},
    "NSEI": {"name": "NIFTY 50 Index", "sector": "Indian Benchmark Index", "cap_tier": "Global Macro / Index"},
    "BSESN": {"name": "BSE SENSEX", "sector": "Indian Benchmark Index", "cap_tier": "Global Macro / Index"},
    "SPY": {"name": "S&P 500 ETF (US)", "sector": "US Broad Equities", "cap_tier": "Global Macro / Index"},
    "GLD": {"name": "SPDR Gold Trust", "sector": "Global Commodity / Safe Haven", "cap_tier": "Global Macro / Index"},

    # --- LARGE-CAP / HIGH MARKET CAP (> ₹50,000 Cr Titans) ---
    "RELIANCE_NS": {"name": "Reliance Industries", "sector": "Energy & Conglomerate", "cap_tier": "Large-Cap"},
    "TCS_NS": {"name": "Tata Consultancy Services", "sector": "Information Technology", "cap_tier": "Large-Cap"},
    "HDFCBANK_NS": {"name": "HDFC Bank", "sector": "Private Banking", "cap_tier": "Large-Cap"},
    "INFY_NS": {"name": "Infosys", "sector": "Information Technology", "cap_tier": "Large-Cap"},
    "ICICIBANK_NS": {"name": "ICICI Bank", "sector": "Private Banking", "cap_tier": "Large-Cap"},
    "SBIN_NS": {"name": "State Bank of India", "sector": "PSU Banking", "cap_tier": "Large-Cap"},
    "KOTAKBANK_NS": {"name": "Kotak Mahindra Bank", "sector": "Private Banking", "cap_tier": "Large-Cap"},
    "AXISBANK_NS": {"name": "Axis Bank", "sector": "Private Banking", "cap_tier": "Large-Cap"},
    "BAJFINANCE_NS": {"name": "Bajaj Finance", "sector": "NBFC & Consumer Lending", "cap_tier": "Large-Cap"},
    "BAJAJFINSV_NS": {"name": "Bajaj Finserv", "sector": "Financial Services & Insurance", "cap_tier": "Large-Cap"},
    "BHARTIARTL_NS": {"name": "Bharti Airtel", "sector": "Telecommunications", "cap_tier": "Large-Cap"},
    "ITC_NS": {"name": "ITC Ltd", "sector": "FMCG & Consumer", "cap_tier": "Large-Cap"},
    "HINDUNILVR_NS": {"name": "Hindustan Unilever", "sector": "FMCG Consumer", "cap_tier": "Large-Cap"},
    "NESTLEIND_NS": {"name": "Nestle India", "sector": "FMCG Foods & Nutrition", "cap_tier": "Large-Cap"},
    "TATACONSUM_NS": {"name": "Tata Consumer Products", "sector": "FMCG Foods & Beverages", "cap_tier": "Large-Cap"},
    "ASIANPAINT_NS": {"name": "Asian Paints", "sector": "Consumer Paints & Home Decor", "cap_tier": "Large-Cap"},
    "TITAN_NS": {"name": "Titan Company", "sector": "Consumer Jewellery & Watches", "cap_tier": "Large-Cap"},
    "LT_NS": {"name": "Larsen & Toubro", "sector": "Infrastructure & Capital Goods", "cap_tier": "Large-Cap"},
    "MARUTI_NS": {"name": "Maruti Suzuki", "sector": "Automotive", "cap_tier": "Large-Cap"},
    "MM_NS": {"name": "Mahindra & Mahindra", "sector": "Automotive & Tractors", "cap_tier": "Large-Cap"},
    "EICHERMOT_NS": {"name": "Eicher Motors", "sector": "Automotive (Royal Enfield)", "cap_tier": "Large-Cap"},
    "BAJAJ_AUTO_NS": {"name": "Bajaj Auto", "sector": "Automotive & Two-Wheelers", "cap_tier": "Large-Cap"},
    "SUNPHARMA_NS": {"name": "Sun Pharma", "sector": "Pharmaceuticals", "cap_tier": "Large-Cap"},
    "DRREDDY_NS": {"name": "Dr. Reddy's Laboratories", "sector": "Pharmaceuticals & Biotech", "cap_tier": "Large-Cap"},
    "CIPLA_NS": {"name": "Cipla", "sector": "Pharmaceuticals & Respiratory", "cap_tier": "Large-Cap"},
    "APOLLOHOSP_NS": {"name": "Apollo Hospitals", "sector": "Healthcare & Diagnostics", "cap_tier": "Large-Cap"},
    "NTPC_NS": {"name": "NTPC Limited", "sector": "Power Generation", "cap_tier": "Large-Cap"},
    "POWERGRID_NS": {"name": "Power Grid Corporation", "sector": "Power Transmission", "cap_tier": "Large-Cap"},
    "ONGC_NS": {"name": "Oil & Natural Gas Corp", "sector": "Oil & Gas Exploration", "cap_tier": "Large-Cap"},
    "COALINDIA_NS": {"name": "Coal India", "sector": "Mining & Energy", "cap_tier": "Large-Cap"},
    "TATASTEEL_NS": {"name": "Tata Steel", "sector": "Metals & Mining", "cap_tier": "Large-Cap"},
    "JSWSTEEL_NS": {"name": "JSW Steel", "sector": "Steel & Metallurgy", "cap_tier": "Large-Cap"},
    "HINDALCO_NS": {"name": "Hindalco Industries", "sector": "Aluminium & Non-Ferrous Metals", "cap_tier": "Large-Cap"},
    "ULTRACEMCO_NS": {"name": "UltraTech Cement", "sector": "Cement & Building Materials", "cap_tier": "Large-Cap"},
    "GRASIM_NS": {"name": "Grasim Industries", "sector": "Materials & Chemicals", "cap_tier": "Large-Cap"},
    "ADANIENT_NS": {"name": "Adani Enterprises", "sector": "Conglomerate & Incubator", "cap_tier": "Large-Cap"},
    "ADANIPORTS_NS": {"name": "Adani Ports & SEZ", "sector": "Ports & Logistics", "cap_tier": "Large-Cap"},
    "WIPRO_NS": {"name": "Wipro", "sector": "Information Technology", "cap_tier": "Large-Cap"},
    "HCLTECH_NS": {"name": "HCL Technologies", "sector": "Information Technology", "cap_tier": "Large-Cap"},
    "TECHM_NS": {"name": "Tech Mahindra", "sector": "Information Technology", "cap_tier": "Large-Cap"},

    # --- MID-CAP / MEDIUM MARKET CAP (₹15,000 Cr – ₹60,000 Cr High-Growth Champions) ---
    "TRENT_NS": {"name": "Trent Ltd (Zudio/Westside)", "sector": "Retail & Apparel", "cap_tier": "Mid-Cap"},
    "DIXON_NS": {"name": "Dixon Technologies", "sector": "Electronics Manufacturing Services", "cap_tier": "Mid-Cap"},
    "HAL_NS": {"name": "Hindustan Aeronautics", "sector": "Defense & Aerospace", "cap_tier": "Mid-Cap"},
    "BEL_NS": {"name": "Bharat Electronics", "sector": "Defense Electronics & Radar", "cap_tier": "Mid-Cap"},
    "TATAPOWER_NS": {"name": "Tata Power", "sector": "Power & Renewable Energy", "cap_tier": "Mid-Cap"},
    "POLYCAB_NS": {"name": "Polycab India", "sector": "Electricals & Cables", "cap_tier": "Mid-Cap"},
    "PERSISTENT_NS": {"name": "Persistent Systems", "sector": "IT & Digital Cloud", "cap_tier": "Mid-Cap"},
    "COFORGE_NS": {"name": "Coforge", "sector": "IT Services & AI Engineering", "cap_tier": "Mid-Cap"},
    "MPHASIS_NS": {"name": "Mphasis", "sector": "IT & BFSI Cloud Solutions", "cap_tier": "Mid-Cap"},
    "TATACOMM_NS": {"name": "Tata Communications", "sector": "Digital Infrastructure", "cap_tier": "Mid-Cap"},
    "CUMMINSIND_NS": {"name": "Cummins India", "sector": "Industrial Power & Machinery", "cap_tier": "Mid-Cap"},
    "MAXHEALTH_NS": {"name": "Max Healthcare", "sector": "Healthcare & Hospitals", "cap_tier": "Mid-Cap"},
    "BHARATFORG_NS": {"name": "Bharat Forge", "sector": "Forgings & Auto Components", "cap_tier": "Mid-Cap"},
    "ASTRAL_NS": {"name": "Astral Ltd", "sector": "Building Materials & Pipes", "cap_tier": "Mid-Cap"},
    "FEDERALBNK_NS": {"name": "Federal Bank", "sector": "Mid-Cap Banking", "cap_tier": "Mid-Cap"},
    "IDFCFIRSTB_NS": {"name": "IDFC First Bank", "sector": "Mid-Cap Banking", "cap_tier": "Mid-Cap"},
    "INDIANB_NS": {"name": "Indian Bank", "sector": "Mid-Cap PSU Banking", "cap_tier": "Mid-Cap"},
    "PRESTIGE_NS": {"name": "Prestige Estates", "sector": "Real Estate & Construction", "cap_tier": "Mid-Cap"},
    "DLF_NS": {"name": "DLF Limited", "sector": "Real Estate Developer", "cap_tier": "Mid-Cap"},

    # --- SMALL-CAP / SMALL MARKET CAP (< ₹25,000 Cr High Alpha Disrupters) ---
    "CDSL_NS": {"name": "CDSL India", "sector": "FinTech & Depository", "cap_tier": "Small-Cap"},
    "BSE_NS": {"name": "BSE Limited", "sector": "Stock Exchange & Capital Markets", "cap_tier": "Small-Cap"},
    "ANGELONE_NS": {"name": "Angel One", "sector": "FinTech & Broking", "cap_tier": "Small-Cap"},
    "CAMS_NS": {"name": "CAMS India", "sector": "Mutual Fund Infrastructure", "cap_tier": "Small-Cap"},
    "KPITTECH_NS": {"name": "KPIT Technologies", "sector": "Auto Software & EV Tech", "cap_tier": "Small-Cap"},
    "SUZLON_NS": {"name": "Suzlon Energy", "sector": "Renewable Wind Energy", "cap_tier": "Small-Cap"},
    "MAZDOCK_NS": {"name": "Mazagon Dock", "sector": "Defence & Shipbuilding", "cap_tier": "Small-Cap"},
    "KAYNES_NS": {"name": "Kaynes Technology", "sector": "Electronics & IoT Manufacturing", "cap_tier": "Small-Cap"},
    "SONACOMS_NS": {"name": "Sona BLW", "sector": "EV Powertrains & Components", "cap_tier": "Small-Cap"},
    "TANLA_NS": {"name": "Tanla Platforms", "sector": "Cloud Communications & CPaaS", "cap_tier": "Small-Cap"},
    "CYIENT_NS": {"name": "Cyient", "sector": "Engineering & Technology", "cap_tier": "Small-Cap"},
    "IRFC_NS": {"name": "Indian Railway Finance Corp", "sector": "Railway Infrastructure Finance", "cap_tier": "Small-Cap"},
    "RVNL_NS": {"name": "Rail Vikas Nigam", "sector": "Railway Engineering & EPC", "cap_tier": "Small-Cap"},
    "HUDCO_NS": {"name": "HUDCO", "sector": "Housing & Urban Infrastructure", "cap_tier": "Small-Cap"},
    "CENTRALBK_NS": {"name": "Central Bank of India", "sector": "PSU Banking", "cap_tier": "Small-Cap"},
    "ETERNAL_NS": {"name": "Eternal Ltd (Zomato)", "sector": "Consumer Tech & Quick Commerce", "cap_tier": "Small-Cap"}
}

SECTOR_BASKETS = {
    "Ultimate All-in-One Global Wealth": [
        "NSEI", "CRSLDX", "BSESN", "SPY", "GLD", "RELIANCE_NS", "TCS_NS", "HDFCBANK_NS", "INFY_NS", "BHARTIARTL_NS"
    ],
    "Large-Cap Bluechip Fortresses (High-Cap)": [
        "RELIANCE_NS", "TCS_NS", "HDFCBANK_NS", "ICICIBANK_NS", "BHARTIARTL_NS", "LT_NS", "ITC_NS", "SUNPHARMA_NS", "TITAN_NS", "BAJFINANCE_NS"
    ],
    "Mid-Cap High-Growth Champions (Medium-Cap)": [
        "TRENT_NS", "DIXON_NS", "HAL_NS", "BEL_NS", "POLYCAB_NS", "PERSISTENT_NS", "TATAPOWER_NS", "MAXHEALTH_NS", "CUMMINSIND_NS", "BHARATFORG_NS"
    ],
    "Small-Cap Alpha Disrupters (Small-Cap)": [
        "CDSL_NS", "BSE_NS", "ANGELONE_NS", "KPITTECH_NS", "SUZLON_NS", "MAZDOCK_NS", "KAYNES_NS", "IRFC_NS"
    ],
    "Multi-Cap Balanced Alpha (Large + Mid + Small)": [
        "RELIANCE_NS", "HDFCBANK_NS", "TRENT_NS", "POLYCAB_NS", "PERSISTENT_NS", "BSE_NS", "CDSL_NS", "MAZDOCK_NS"
    ],
    "Defense, Aerospace & Sovereignty": [
        "HAL_NS", "BEL_NS", "MAZDOCK_NS", "BHARATFORG_NS", "CYIENT_NS"
    ],
    "Green Energy, EV & Power Supercycle": [
        "TATAPOWER_NS", "NTPC_NS", "SUZLON_NS", "KPITTECH_NS", "SONACOMS_NS", "POWERGRID_NS"
    ],
    "Consumer Discretionary, Retail & FMCG": [
        "TRENT_NS", "TITAN_NS", "ITC_NS", "NESTLEIND_NS", "TATACONSUM_NS", "ASIANPAINT_NS", "ETERNAL_NS"
    ],
    "Banking & FinTech Ecosystem (Across Caps)": [
        "HDFCBANK_NS", "ICICIBANK_NS", "SBIN_NS", "KOTAKBANK_NS", "BAJFINANCE_NS", "CDSL_NS", "BSE_NS", "ANGELONE_NS"
    ],
    "Tech & AI Innovation (Across Caps)": [
        "TCS_NS", "INFY_NS", "PERSISTENT_NS", "COFORGE_NS", "DIXON_NS", "KPITTECH_NS", "MPHASIS_NS"
    ],
    "Healthcare & Diagnostics Fortresses": [
        "SUNPHARMA_NS", "DRREDDY_NS", "CIPLA_NS", "APOLLOHOSP_NS", "MAXHEALTH_NS"
    ],
    "Infrastructure, Railways & Capital Goods": [
        "LT_NS", "IRFC_NS", "RVNL_NS", "HUDCO_NS", "COALINDIA_NS", "ONGC_NS"
    ],
    "Core Capstone (Original 4)": ["HDFCBANK_NS", "INFY_NS", "RELIANCE_NS", "TCS_NS"],
    "Global Macro All-Weather (India + US + Gold)": ["BSESN", "CRSLDX", "SPY", "GLD"]
}

def load_all_prices():
    """Load daily closing prices for all sector leaders and NIFTY 50."""
    price_dict = {}
    for ticker in SECTOR_LEADERS:
        file_path = MARKET_DIR / f"{ticker}.csv"
        if file_path.exists():
            try:
                df = pd.read_csv(file_path)
                date_cols = [c for c in df.columns if 'date' in c.lower()]
                if not date_cols:
                    continue
                df['Date'] = pd.to_datetime(df[date_cols[0]], utc=True).dt.tz_localize(None).dt.floor('D')
                if "Close" in df.columns:
                    s = df.set_index("Date")["Close"]
                elif "Adj Close" in df.columns:
                    s = df.set_index("Date")["Adj Close"]
                else:
                    s = df.set_index("Date").iloc[:, 0]
                s = pd.to_numeric(s, errors='coerce').dropna()
                price_dict[ticker] = s[~s.index.duplicated(keep='first')]
            except Exception as e:
                print(f"Warning: could not parse {ticker}: {e}")
                
    bench_file = MARKET_DIR / f"{BENCHMARK}.csv"
    if bench_file.exists():
        bench_df = pd.read_csv(bench_file)
        b_date_cols = [c for c in bench_df.columns if 'date' in c.lower()]
        bench_df['Date'] = pd.to_datetime(bench_df[b_date_cols[0]], utc=True).dt.tz_localize(None).dt.floor('D')
        if "Close" in bench_df.columns:
            bs = bench_df.set_index("Date")["Close"]
        else:
            bs = bench_df.set_index("Date").iloc[:, 0]
        bs = pd.to_numeric(bs, errors='coerce').dropna()
        price_dict[BENCHMARK] = bs[~bs.index.duplicated(keep='first')]
    
    prices_df = pd.DataFrame(price_dict).sort_index()
    return prices_df

def compute_all_asset_metrics(prices_df: pd.DataFrame):
    """Compute risk, return, Sharpe, Sortino, Beta, Alpha, and Max Drawdown for all assets."""
    all_returns = prices_df.pct_change()
    bench_returns = all_returns[BENCHMARK].dropna()
    bench_var = bench_returns.var()
    bench_ann_ret = bench_returns.mean() * TRADING_DAYS
    
    metrics = []
    available_tickers = [t for t in SECTOR_LEADERS if t in prices_df.columns]
    
    for ticker in available_tickers:
        # Align asset returns with benchmark returns
        pair = pd.concat([all_returns[ticker], bench_returns], axis=1).dropna()
        if len(pair) < 100:
            continue
        r = pair.iloc[:, 0]
        b = pair.iloc[:, 1]
        
        ann_ret = r.mean() * TRADING_DAYS
        ann_vol = r.std() * np.sqrt(TRADING_DAYS)
        sharpe = (ann_ret - RISK_FREE_RATE) / ann_vol if ann_vol > 0 else 0
        
        downside_returns = r[r < 0]
        downside_vol = downside_returns.std() * np.sqrt(TRADING_DAYS)
        sortino = (ann_ret - RISK_FREE_RATE) / downside_vol if downside_vol > 0 else np.nan
        
        cov = np.cov(r, b)[0, 1]
        beta = cov / b.var() if b.var() > 0 else 1.0
        alpha = ann_ret - (RISK_FREE_RATE + beta * (b.mean() * TRADING_DAYS - RISK_FREE_RATE))
        
        cum_ret = (1 + r).cumprod()
        peak = cum_ret.cummax()
        drawdown = (cum_ret - peak) / peak
        max_dd = drawdown.min()
        
        metrics.append({
            "Ticker": ticker,
            "Company": SECTOR_LEADERS[ticker]["name"],
            "Sector": SECTOR_LEADERS[ticker]["sector"],
            "Cap_Tier": SECTOR_LEADERS[ticker].get("cap_tier", "Large-Cap"),
            "Annual_Return": round(float(ann_ret), 4),
            "Annual_Volatility": round(float(ann_vol), 4),
            "Sharpe_Ratio": round(float(sharpe), 2),
            "Sortino_Ratio": round(float(sortino), 2),
            "Beta_vs_Nifty": round(float(beta), 2),
            "Alpha_Annual": round(float(alpha), 4),
            "Max_Drawdown": round(float(max_dd), 4),
            "History_Days": len(pair)
        })
        
    bench_vol = bench_returns.std() * np.sqrt(TRADING_DAYS)
    bench_sharpe = (bench_ann_ret - RISK_FREE_RATE) / bench_vol
    bench_cum = (1 + bench_returns).cumprod()
    bench_mdd = ((bench_cum - bench_cum.cummax()) / bench_cum.cummax()).min()
    
    metrics.append({
        "Ticker": "NIFTY_50",
        "Company": "NIFTY 50 Benchmark",
        "Sector": "Macro Benchmark Index",
        "Cap_Tier": "Global Macro / Index",
        "Annual_Return": round(float(bench_ann_ret), 4),
        "Annual_Volatility": round(float(bench_vol), 4),
        "Sharpe_Ratio": round(float(bench_sharpe), 2),
        "Sortino_Ratio": round(float((bench_ann_ret - RISK_FREE_RATE) / (bench_returns[bench_returns < 0].std() * np.sqrt(TRADING_DAYS))), 2),
        "Beta_vs_Nifty": 1.0,
        "Alpha_Annual": 0.0,
        "Max_Drawdown": round(float(bench_mdd), 4),
        "History_Days": len(bench_returns)
    })
    
    metrics_df = pd.DataFrame(metrics).sort_values(by="Sharpe_Ratio", ascending=False).reset_index(drop=True)
    return metrics_df, all_returns

def portfolio_performance(weights, mean_returns, cov_matrix):
    port_return = np.sum(mean_returns * weights) * TRADING_DAYS
    port_vol = np.sqrt(np.dot(weights.T, np.dot(cov_matrix * TRADING_DAYS, weights)))
    sharpe = (port_return - RISK_FREE_RATE) / port_vol if port_vol > 0 else 0
    return port_return, port_vol, sharpe

def optimize_basket(tickers, returns_df):
    """Optimizes weights for any given stock basket using SLSQP."""
    avail_tickers = [t for t in tickers if t in returns_df.columns]
    sub_returns = returns_df[avail_tickers].dropna()
    mean_returns = sub_returns.mean()
    cov_matrix = sub_returns.cov()
    num_assets = len(avail_tickers)
    if num_assets == 0:
        return {}
    
    bounds = tuple((0.0, 1.0) for _ in range(num_assets))
    init_guess = num_assets * [1.0 / num_assets]
    constraints = {"type": "eq", "fun": lambda w: np.sum(w) - 1.0}
    
    # 1. Max Sharpe
    res_sharpe = sco.minimize(
        lambda w: -portfolio_performance(w, mean_returns, cov_matrix)[2],
        init_guess,
        method="SLSQP",
        bounds=bounds,
        constraints=constraints
    )
    max_sharpe_w = res_sharpe.x
    ret_ms, vol_ms, sr_ms = portfolio_performance(max_sharpe_w, mean_returns, cov_matrix)
    
    # 2. Min Volatility
    res_vol = sco.minimize(
        lambda w: portfolio_performance(w, mean_returns, cov_matrix)[1],
        init_guess,
        method="SLSQP",
        bounds=bounds,
        constraints=constraints
    )
    min_vol_w = res_vol.x
    ret_mv, vol_mv, sr_mv = portfolio_performance(min_vol_w, mean_returns, cov_matrix)
    
    # 3. Equal Weight
    eq_w = np.array([1.0 / num_assets] * num_assets)
    ret_eq, vol_eq, sr_eq = portfolio_performance(eq_w, mean_returns, cov_matrix)
    
    summary = {
        "max_sharpe": {
            "return": round(float(ret_ms), 4),
            "volatility": round(float(vol_ms), 4),
            "sharpe": round(float(sr_ms), 2),
            "weights": {t: round(float(w), 4) for t, w in zip(avail_tickers, max_sharpe_w)}
        },
        "min_volatility": {
            "return": round(float(ret_mv), 4),
            "volatility": round(float(vol_mv), 4),
            "sharpe": round(float(sr_mv), 2),
            "weights": {t: round(float(w), 4) for t, w in zip(avail_tickers, min_vol_w)}
        },
        "equal_weight": {
            "return": round(float(ret_eq), 4),
            "volatility": round(float(vol_eq), 4),
            "sharpe": round(float(sr_eq), 2),
            "weights": {t: round(float(w), 4) for t, w in zip(avail_tickers, eq_w)}
        }
    }
    return summary

def run_multi_sector_pipeline():
    print("=" * 80)
    print(" SMART WEALTH MANAGEMENT — MODULE 3: MULTI-SECTOR PORTFOLIO OPTIMIZATION")
    print("=" * 80)
    
    prices_df = load_all_prices()
    print(f"\n[1] Loaded price series for {len(prices_df.columns)-1} sector leaders + NIFTY 50.")
    print(f"    Date Range: {prices_df.index.min().strftime('%Y-%m-%d')} to {prices_df.index.max().strftime('%Y-%m-%d')} ({len(prices_df)} trading days)")
    
    metrics_df, returns_df = compute_all_asset_metrics(prices_df)
    print("\n--- All Sector Leaders Risk & Return Leaderboard ---")
    print(metrics_df[["Ticker", "Company", "Sector", "Annual_Return", "Annual_Volatility", "Sharpe_Ratio", "Alpha_Annual"]].to_string(index=False))
    
    # Optimize each sector basket
    print("\n[2] Optimizing Sector Baskets via Modern Portfolio Theory...")
    baskets_results = {}
    comparison_rows = []
    
    for basket_name, tickers in SECTOR_BASKETS.items():
        avail = [t for t in tickers if t in returns_df.columns]
        opt = optimize_basket(avail, returns_df)
        baskets_results[basket_name] = opt
        
        comparison_rows.append({
            "Basket": basket_name,
            "Assets_Count": len(avail),
            "Max_Sharpe_CAGR": f"{opt['max_sharpe']['return']:.2%}",
            "Max_Sharpe_Vol": f"{opt['max_sharpe']['volatility']:.2%}",
            "Max_Sharpe_Ratio": opt['max_sharpe']['sharpe'],
            "Min_Vol_Risk": f"{opt['min_volatility']['volatility']:.2%}",
            "Top_Allocated_Asset": max(opt['max_sharpe']['weights'], key=opt['max_sharpe']['weights'].get)
        })
        
    comp_df = pd.DataFrame(comparison_rows)
    print("\n--- Sector Baskets Optimization Summary ---")
    print(comp_df.to_string(index=False))
    
    # Export artifacts
    metrics_df.to_csv(OUTPUT_DIR / "all_sector_leaders_metrics.csv", index=False)
    comp_df.to_csv(OUTPUT_DIR / "sector_baskets_summary.csv", index=False)
    
    # Save full multi-sector database metadata
    with open(OUTPUT_DIR / "multi_sector_optimization.json", "w") as f:
        json.dump({
            "sector_leaders_registry": SECTOR_LEADERS,
            "baskets_results": baskets_results,
            "risk_free_rate": RISK_FREE_RATE
        }, f, indent=4)
        
    print(f"\n[OK] Multi-sector portfolio datasets successfully exported to {OUTPUT_DIR.resolve()}")
    for f in OUTPUT_DIR.glob("*"):
        print(f"     - {f.name} ({f.stat().st_size / 1024:.2f} KB)")

if __name__ == "__main__":
    run_multi_sector_pipeline()
