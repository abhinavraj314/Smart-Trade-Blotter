import pandas as pd
import numpy as np
from backend.services.market_data import MarketDataService

# Shared default instance of MarketDataService
_market_data_service = MarketDataService()

def calculate_vwap(df: pd.DataFrame) -> pd.Series:
    if df.empty:
        return pd.Series(dtype=float)

    typical_price = (df["high"] + df["low"] + df["close"]) / 3
    cumulative_volume = df["volume"].cumsum()
    cumulative_value = (typical_price * df["volume"]).cumsum()

    # Prevent division by zero if all volumes are zero
    if cumulative_volume.iloc[-1] == 0:
        return pd.Series(np.nan, index=df.index, dtype=float)

    vwap = cumulative_value / cumulative_volume
    return vwap

def get_current_vwap(symbol: str) -> float | None:
    df = _market_data_service.fetch_intraday_bars(symbol)
    if df.empty:
        return None
    vwap_series = calculate_vwap(df)
    if vwap_series.empty or pd.isna(vwap_series.iloc[-1]):
        return None
    return float(vwap_series.iloc[-1])
