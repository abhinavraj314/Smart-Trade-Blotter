import pandas as pd
from backend.services.market_data import MarketDataService
from backend.services.vwap import calculate_vwap

def main():
    service = MarketDataService()
    # Try fetching 1d (today) first, fallback to 5d if empty
    print("Fetching AAPL 1-minute bars...")
    df = service.fetch_intraday_bars("AAPL", period="1d", interval="1m")
    if df.empty:
        print("Today's data empty (market closed or weekend). Falling back to 5d...")
        df = service.fetch_intraday_bars("AAPL", period="5d", interval="1m")

    if df.empty:
        print("Failed to retrieve any data for AAPL.")
        return

    vwap_series = calculate_vwap(df)
    df["vwap"] = vwap_series

    print(f"Total rows fetched: {len(df)}")
    print("\n--- FIRST 5 ROWS ---")
    print(df[["close", "volume", "vwap"]].head(5))
    
    print("\n--- LAST 5 ROWS ---")
    print(df[["close", "volume", "vwap"]].tail(5))

if __name__ == "__main__":
    main()
