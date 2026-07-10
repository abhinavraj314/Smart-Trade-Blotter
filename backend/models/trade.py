from datetime import datetime
from enum import Enum
from uuid import uuid4
from pydantic import BaseModel, Field, field_validator

class Side(str, Enum):
    BUY = "BUY"
    SELL = "SELL"

class Trade(BaseModel):
    # Unique identifier generated automatically as UUID4 string
    trade_id: str = Field(default_factory=lambda: str(uuid4()))
    # Stock/Equity symbol, e.g. AAPL
    symbol: str
    # Unique identifier of the trader
    trader_id: str
    # Trade execution side: BUY or SELL
    side: Side
    # Executed quantity of shares
    quantity: int
    # Price per share
    price: float
    # Timestamp of when the trade occurred (UTC timezone)
    timestamp: datetime
    # Execution venue, e.g. NYSE, NASDAQ, DARK_POOL
    venue: str
    # Execution order type, e.g. LIMIT, MARKET
    order_type: str
    # Total dollar value of the trade (quantity * price)
    trade_value: float
    # Volume Weighted Average Price at the trade execution time
    vwap_at_time: float | None = None
    # Percentage deviation of execution price compared to VWAP
    price_deviation: float | None = None

    @field_validator("quantity")
    @classmethod
    def validate_quantity(cls, v: int) -> int:
        if v <= 0:
            raise ValueError("quantity must be greater than 0")
        return v

    @field_validator("price")
    @classmethod
    def validate_price(cls, v: float) -> float:
        if v <= 0:
            raise ValueError("price must be greater than 0")
        return v


