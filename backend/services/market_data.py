import time
import logging
import pandas as pd
import yfinance as yf

logger = logging.getLogger(__name__)

class MarketDataService:
    def __init__(self):
        # Dictionary cache mapping symbol -> cached data
        self._cache = {}
        # 60 second cache duration
        self._cache_duration = 60.0

    def fetch_intraday_bars(self, symbol: str, period='1d', interval='1m') -> pd.DataFrame:
        now = time.time()
        cached = self._cache.get(symbol)
        if cached:
            is_valid_cache = (
                (now - cached["timestamp"] < self._cache_duration)
                and (cached["period"] == period)
                and (cached["interval"] == interval)
            )
            if is_valid_cache:
                return cached["df"]

        try:
            ticker = yf.Ticker(symbol)
            df = ticker.history(period=period, interval=interval)
            if df.empty:
                logger.warning(f"No market data returned from yfinance for symbol {symbol}")
                return pd.DataFrame(columns=["open", "high", "low", "close", "volume"])

            df = df.rename(columns={
                "Open": "open",
                "High": "high",
                "Low": "low",
                "Close": "close",
                "Volume": "volume"
            })
            target_cols = ["open", "high", "low", "close", "volume"]
            # Ensure only required columns exist and drop any row containing NaNs
            df = df[target_cols].dropna()

            self._cache[symbol] = {
                "timestamp": now,
                "df": df,
                "period": period,
                "interval": interval
            }
            return df
        except Exception as e:
            logger.warning(f"Error fetching market data for symbol {symbol}: {e}")
            return pd.DataFrame(columns=["open", "high", "low", "close", "volume"])
