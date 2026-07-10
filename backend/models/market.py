from datetime import datetime
from pydantic import BaseModel

class OHLCVBar(BaseModel):
    # Stock symbol, e.g. AAPL
    symbol: str
    # Timestamp of the bar interval (UTC)
    timestamp: datetime
    # Opening price during the interval
    open: float
    # Highest price during the interval
    high: float
    # Lowest price during the interval
    low: float
    # Closing price during the interval
    close: float
    # Trading volume during the interval
    volume: int
    # Calculated volume weighted average price for this bar, if available
    vwap: float | None = None

class VWAPSnapshot(BaseModel):
    # Stock symbol, e.g. AAPL
    symbol: str
    # Reference timestamp for this snapshot (UTC)
    timestamp: datetime
    # Calculated benchmark VWAP price
    vwap: float
    # Cumulative volume across the period
    total_volume: int
    # Cumulative trade value (price * quantity) across the period
    total_value: float
    # Time frame period, e.g. 1d, 5m, intraday
    period: str
