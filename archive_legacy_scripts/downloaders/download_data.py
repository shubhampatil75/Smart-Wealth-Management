import yfinance as yf

# Download 5 years of daily adjusted closing prices
tickers = ["SPY", "QQQ", "TLT", "AAPL", "MSFT", "NVDA", "GLD"]
market_data = yf.download(tickers, start="2019-01-01", end="2026-01-01")["Close"]
market_data.to_csv("market_prices.csv")
