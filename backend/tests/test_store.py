import pytest
from datetime import datetime, timezone
from backend.models.trade import Trade, Side
from backend.models.anomaly import AnomalyEvent, AnomalySeverity
from backend.store.in_memory import TradeStore

@pytest.fixture
def store():
    return TradeStore()

def test_add_and_get_trade(store):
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
    store.add_trade(trade)
    trades = store.get_trades()
    assert len(trades) == 1
    assert trades[0].trade_id == trade.trade_id

def test_get_trades_filter_by_symbol(store):
    trade_aapl = Trade(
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
    trade_msft = Trade(
        symbol="MSFT",
        trader_id="T002",
        side=Side.SELL,
        quantity=50,
        price=400.0,
        timestamp=datetime.now(timezone.utc),
        venue="NASDAQ",
        order_type="LIMIT",
        trade_value=20000.0,
    )
    store.add_trade(trade_aapl)
    store.add_trade(trade_msft)

    aapl_trades = store.get_trades(symbol="AAPL")
    assert len(aapl_trades) == 1
    assert aapl_trades[0].symbol == "AAPL"

def test_get_trades_respects_limit(store):
    for i in range(15):
        trade = Trade(
            symbol="AAPL",
            trader_id="T001",
            side=Side.BUY,
            quantity=10,
            price=150.0,
            timestamp=datetime.now(timezone.utc),
            venue="NYSE",
            order_type="LIMIT",
            trade_value=1500.0,
        )
        store.add_trade(trade)
    
    trades = store.get_trades(limit=10)
    assert len(trades) == 10

def test_add_and_get_anomaly(store):
    anomaly = AnomalyEvent(
        trade_id="T123",
        symbol="AAPL",
        trader_id="T001",
        timestamp=datetime.now(timezone.utc),
        zscore_quantity=1.0,
        zscore_price=1.0,
        zscore_value=1.0,
        isolation_score=-0.1,
        composite_score=0.5,
        severity=AnomalySeverity.HIGH,
        flags=["flag"],
    )
    store.add_anomaly(anomaly)
    anomalies = store.get_anomalies()
    assert len(anomalies) == 1
    assert anomalies[0].anomaly_id == anomaly.anomaly_id

def test_get_anomalies_filter_by_severity(store):
    anomaly_high = AnomalyEvent(
        trade_id="T1",
        symbol="AAPL",
        trader_id="T001",
        timestamp=datetime.now(timezone.utc),
        zscore_quantity=1.0,
        zscore_price=1.0,
        zscore_value=1.0,
        isolation_score=-0.1,
        composite_score=0.5,
        severity=AnomalySeverity.HIGH,
        flags=["flag"],
    )
    anomaly_critical = AnomalyEvent(
        trade_id="T2",
        symbol="AAPL",
        trader_id="T001",
        timestamp=datetime.now(timezone.utc),
        zscore_quantity=2.0,
        zscore_price=2.0,
        zscore_value=2.0,
        isolation_score=-0.3,
        composite_score=0.9,
        severity=AnomalySeverity.CRITICAL,
        flags=["flag"],
    )
    store.add_anomaly(anomaly_high)
    store.add_anomaly(anomaly_critical)

    critical_anomalies = store.get_anomalies(severity=AnomalySeverity.CRITICAL)
    assert len(critical_anomalies) == 1
    assert critical_anomalies[0].severity == AnomalySeverity.CRITICAL
