import threading
from datetime import datetime
from backend.models.trade import Trade
from backend.models.anomaly import AnomalyEvent

class TradeStore:
    def __init__(self):
        self._lock = threading.Lock()
        self._trades: list[Trade] = []
        self._anomalies: list[AnomalyEvent] = []

    def add_trade(self, trade: Trade) -> None:
        with self._lock:
            self._trades.append(trade)

    def add_anomaly(self, anomaly: AnomalyEvent) -> None:
        with self._lock:
            self._anomalies.append(anomaly)

    def get_trades(self, symbol=None, trader_id=None, side=None, limit=100, offset=0) -> list[Trade]:
        with self._lock:
            filtered = self._trades
            if symbol is not None:
                filtered = [t for t in filtered if t.symbol == symbol]
            if trader_id is not None:
                filtered = [t for t in filtered if t.trader_id == trader_id]
            if side is not None:
                filtered = [t for t in filtered if t.side == side]
            # Sort by timestamp descending, so most recent is first
            filtered = sorted(filtered, key=lambda t: t.timestamp, reverse=True)
            return filtered[offset : offset + limit]

    def get_anomalies(self, symbol=None, severity=None, since=None, limit=100) -> list[AnomalyEvent]:
        with self._lock:
            filtered = self._anomalies
            if symbol is not None:
                filtered = [a for a in filtered if a.symbol == symbol]
            if severity is not None:
                filtered = [a for a in filtered if a.severity == severity]
            if since is not None:
                filtered = [a for a in filtered if a.timestamp >= since]
            # Sort by timestamp descending, so most recent is first
            filtered = sorted(filtered, key=lambda a: a.timestamp, reverse=True)
            return filtered[:limit]
