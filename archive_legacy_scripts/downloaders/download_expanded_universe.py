"""
Script to batch download historical daily data for the expanded ~75-80 Indian market leaders
plus the NIFTY 500 Broad Benchmark Index (^CRSLDX) from Yahoo Finance (2020–2026).
"""

from pathlib import Path
import time
import yfinance as yf
import pandas as pd

OUTPUT_DIR = Path("data/market_prices")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

TICKERS_TO_DOWNLOAD = {
    # Broad Benchmark
    "^CRSLDX": "CRSLDX",

    # Large-Cap Titans
    "TITAN.NS": "TITAN_NS",
    "BAJFINANCE.NS": "BAJFINANCE_NS",
    "BAJAJFINSV.NS": "BAJAJFINSV_NS",
    "ASIANPAINT.NS": "ASIANPAINT_NS",
    "KOTAKBANK.NS": "KOTAKBANK_NS",
    "AXISBANK.NS": "AXISBANK_NS",
    "ADANIENT.NS": "ADANIENT_NS",
    "ADANIPORTS.NS": "ADANIPORTS_NS",
    "NTPC.NS": "NTPC_NS",
    "POWERGRID.NS": "POWERGRID_NS",
    "ONGC.NS": "ONGC_NS",
    "COALINDIA.NS": "COALINDIA_NS",
    "WIPRO.NS": "WIPRO_NS",
    "HCLTECH.NS": "HCLTECH_NS",
    "TECHM.NS": "TECHM_NS",
    "ULTRACEMCO.NS": "ULTRACEMCO_NS",
    "GRASIM.NS": "GRASIM_NS",
    "JSWSTEEL.NS": "JSWSTEEL_NS",
    "HINDALCO.NS": "HINDALCO_NS",
    "NESTLEIND.NS": "NESTLEIND_NS",
    "TATACONSUM.NS": "TATACONSUM_NS",
    "DRREDDY.NS": "DRREDDY_NS",
    "CIPLA.NS": "CIPLA_NS",
    "APOLLOHOSP.NS": "APOLLOHOSP_NS",
    "EICHERMOT.NS": "EICHERMOT_NS",
    "BAJAJ-AUTO.NS": "BAJAJ_AUTO_NS",
    "TATAMOTORS.NS": "TATAMOTORS_NS",

    # Mid-Cap High-Growth Champions
    "TRENT.NS": "TRENT_NS",
    "DIXON.NS": "DIXON_NS",
    "HAL.NS": "HAL_NS",
    "BEL.NS": "BEL_NS",
    "TATAPOWER.NS": "TATAPOWER_NS",
    "COFORGE.NS": "COFORGE_NS",
    "MPHASIS.NS": "MPHASIS_NS",
    "PRESTIGE.NS": "PRESTIGE_NS",
    "DLF.NS": "DLF_NS",
    "INDIANB.NS": "INDIANB_NS",
    "LTIM.NS": "LTIM_NS",

    # Small-Cap Alpha Disrupters
    "ANGELONE.NS": "ANGELONE_NS",
    "CENTRALBK.NS": "CENTRALBK_NS",
    "IRFC.NS": "IRFC_NS",
    "RVNL.NS": "RVNL_NS",
    "HUDCO.NS": "HUDCO_NS",
    "CYIENT.NS": "CYIENT_NS",
    "ZOMATO.NS": "ZOMATO_NS"
}

def main():
    print(f"Starting download for {len(TICKERS_TO_DOWNLOAD)} new market assets (2020-01-01 to 2026-01-01)...")
    success_count = 0
    fail_count = 0

    # Group into chunks of 10 to be gentle on Yahoo Finance
    items = list(TICKERS_TO_DOWNLOAD.items())
    chunk_size = 10

    for i in range(0, len(items), chunk_size):
        chunk = items[i:i + chunk_size]
        chunk_symbols = [pair[0] for pair in chunk]
        print(f"\nFetching batch {i//chunk_size + 1}/{(len(items)-1)//chunk_size + 1}: {chunk_symbols}")
        
        try:
            raw_data = yf.download(
                chunk_symbols,
                start="2020-01-01",
                end="2026-01-01",
                interval="1d",
                group_by="ticker",
                progress=False,
                threads=True
            )
            
            for yf_sym, clean_name in chunk:
                csv_path = OUTPUT_DIR / f"{clean_name}.csv"
                try:
                    if len(chunk_symbols) == 1:
                        df = raw_data.copy()
                    else:
                        if yf_sym in raw_data.columns.levels[0]:
                            df = raw_data[yf_sym].dropna(how="all").copy()
                        else:
                            df = pd.DataFrame()

                    if df is not None and not df.empty and len(df) > 50:
                        if isinstance(df.columns, pd.MultiIndex):
                            df.columns = [col[0] for col in df.columns]
                        df.reset_index(inplace=True)
                        # Ensure standard column naming
                        date_col = [c for c in df.columns if 'date' in c.lower()]
                        if date_col and date_col[0] != 'Date':
                            df.rename(columns={date_col[0]: 'Date'}, inplace=True)
                        
                        df.to_csv(csv_path, index=False)
                        print(f"  [OK] {yf_sym} -> {clean_name}.csv ({len(df)} rows)")
                        success_count += 1
                    else:
                        # Fallback to single fetch
                        print(f"  [RETRY] Fetching {yf_sym} individually...")
                        single_df = yf.download(yf_sym, start="2020-01-01", end="2026-01-01", interval="1d", progress=False)
                        if single_df is not None and not single_df.empty:
                            if isinstance(single_df.columns, pd.MultiIndex):
                                single_df.columns = [col[0] for col in single_df.columns]
                            single_df.reset_index(inplace=True)
                            single_df.to_csv(csv_path, index=False)
                            print(f"  [OK-RETRY] {yf_sym} -> {clean_name}.csv ({len(single_df)} rows)")
                            success_count += 1
                        else:
                            print(f"  [WARN] No data returned for {yf_sym}")
                            fail_count += 1
                except Exception as e:
                    print(f"  [ERROR] {yf_sym}: {e}")
                    fail_count += 1

        except Exception as e:
            print(f"  [BATCH ERROR] {e}")
            fail_count += len(chunk)

        time.sleep(1.0)  # Gentle spacing between batches

    print(f"\n==========================================")
    print(f" Download Complete: {success_count} succeeded, {fail_count} failed")
    print(f" Total files in {OUTPUT_DIR}: {len(list(OUTPUT_DIR.glob('*.csv')))}")
    print(f"==========================================")

if __name__ == "__main__":
    main()
