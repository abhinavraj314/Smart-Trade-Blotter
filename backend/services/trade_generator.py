import random
import uuid
from datetime import datetime, timezone
import numpy as np

TRADERS = [f"T{i:03d}" for i in range(1, 21)]
SYMBOLS = ['AAPL', 'MSFT', 'GOOGL', 'NVDA', 'TSLA', 'SPY', 'QQQ']
VENUES = ['NYSE', 'NASDAQ', 'BATS', 'IEX', 'DARK_POOL']

class TradeGenerator:
    @staticmethod
    def generate_trade(vwap: float, symbol: str) -> dict:
        # Quantity: log-normal distribution (mean=7.5, sigma=1.2), rounded to nearest 100
        # To prevent quantity = 0, we take max(100, rounded_qty)
        qty_raw = np.random.lognormal(mean=7.5, sigma=1.2)
        quantity = int(max(100, round(qty_raw / 100.0) * 100))

        # Price: normally distributed around vwap (mu=0, sigma=0.003 as % deviation)
        price_dev = np.random.normal(loc=0.0, scale=0.003)
        price = float(vwap * (1.0 + price_dev))

        trader_id = random.choice(TRADERS)
        side = random.choice(["BUY", "SELL"])
        venue = random.choice(VENUES)
        order_type = random.choice(["MARKET", "LIMIT", "TWAP"])
        timestamp = datetime.now(timezone.utc)
        trade_value = float(price * quantity)

        return {
            "trade_id": str(uuid.uuid4()),
            "symbol": symbol,
            "trader_id": trader_id,
            "side": side,
            "quantity": quantity,
            "price": price,
            "timestamp": timestamp,
            "venue": venue,
            "order_type": order_type,
            "trade_value": trade_value,
            "vwap_at_time": vwap,
            "price_deviation": price_dev
        }

    @staticmethod
    def generate_n_trades(n: int, symbols: list, vwap_map: dict) -> list[dict]:
        trades = []
        for _ in range(n):
            symbol = random.choice(symbols)
            vwap = vwap_map.get(symbol, 100.0)
            trades.append(TradeGenerator.generate_trade(vwap, symbol))
        return trades
