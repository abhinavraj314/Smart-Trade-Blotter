import pytest
from datetime import datetime, timezone
from pydantic import ValidationError
from backend.models.trade import Trade, Side
from backend.models.anomaly import AnomalyEvent, AnomalySeverity
from backend.models.market import OHLCVBar

def test_trade_valid_creation():
    trade = Trade(
        symbol="AAPL",
        trader_id="T001",
        side=Side.BUY,
        quantity=100,
        price=150.0,
        timestamp=datetime.now(timezone.utc),
        venue="NYSE",
        order_type="LIMIT",
        trade_value=15000.0,
    )
    assert trade.trade_id is not None
    assert trade.quantity == 100
    assert trade.price == 150.0

def test_trade_invalid_quantity():
    with pytest.raises(ValidationError):
        Trade(
            symbol="AAPL",
            trader_id="T001",
            side=Side.BUY,
            quantity=0,
            price=150.0,
            timestamp=datetime.now(timezone.utc),
            venue="NYSE",
            order_type="LIMIT",
            trade_value=0.0,
        )

def test_trade_invalid_price():
    with pytest.raises(ValidationError):
        Trade(
            symbol="AAPL",
            trader_id="T001",
            side=Side.BUY,
            quantity=100,
            price=-5.0,
            timestamp=datetime.now(timezone.utc),
            venue="NYSE",
            order_type="LIMIT",
            trade_value=-500.0,
        )

def test_trade_json_serialization():
    trade = Trade(
        symbol="AAPL",
        trader_id="T001",
        side=Side.BUY,
        quantity=100,
        price=150.0,
        timestamp=datetime(2026, 7, 9, 12, 0, 0, tzinfo=timezone.utc),
        venue="NYSE",
        order_type="LIMIT",
        trade_value=15000.0,
    )
    serialized = trade.model_dump_json()
    assert "2026-07-09T12:00:00+00:00" in serialized or "2026-07-09T12:00:00Z" in serialized

def test_anomaly_event_severities():
    for severity in AnomalySeverity:
        event = AnomalyEvent(
            trade_id="T123",
            symbol="AAPL",
            trader_id="T001",
            timestamp=datetime.now(timezone.utc),
            zscore_quantity=1.2,
            zscore_price=0.5,
            zscore_value=0.8,
            isolation_score=-0.1,
            composite_score=0.6,
            severity=severity,
            flags=["above_average_trade_size"],
        )
        assert event.severity == severity

def test_ohlcv_bar_to_dict():
    bar = OHLCVBar(
        symbol="AAPL",
        timestamp=datetime.now(timezone.utc),
        open=150.0,
        high=155.0,
        low=149.0,
        close=152.0,
        volume=100000,
        vwap=152.5,
    )
    data = bar.model_dump()
    assert data["symbol"] == "AAPL"
    assert data["volume"] == 100000
    assert data["vwap"] == 152.5
