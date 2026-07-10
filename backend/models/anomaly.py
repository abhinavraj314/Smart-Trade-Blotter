from datetime import datetime
from enum import Enum
from uuid import uuid4
from pydantic import BaseModel, Field

class AnomalySeverity(str, Enum):
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"
    CRITICAL = "CRITICAL"

class AnomalyEvent(BaseModel):
    # Unique anomaly identifier generated automatically as UUID4 string
    anomaly_id: str = Field(default_factory=lambda: str(uuid4()))
    # Reference to the trade that generated the anomaly
    trade_id: str
    # Asset ticker symbol
    symbol: str
    # Reference to the trader executing the trade
    trader_id: str
    # Timestamp when the anomaly was detected (UTC)
    timestamp: datetime
    # Statistical Z-score calculated on trade quantity
    zscore_quantity: float
    # Statistical Z-score calculated on trade price
    zscore_price: float
    # Statistical Z-score calculated on trade value
    zscore_value: float
    # Anomaly score assigned by Isolation Forest
    isolation_score: float
    # Combined composite anomaly score
    composite_score: float
    # Severity classification: LOW, MEDIUM, HIGH, CRITICAL
    severity: AnomalySeverity
    # List of descriptive trigger flags explaining the anomaly reason(s)
    flags: list[str]
