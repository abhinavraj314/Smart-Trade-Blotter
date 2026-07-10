from collections import deque
import numpy as np
from sklearn.ensemble import IsolationForest

class ZScoreDetector:
    def __init__(self, window=100):
        self.window = window
        self.quantities = deque(maxlen=window)
        self.price_deviations = deque(maxlen=window)
        self.trade_values = deque(maxlen=window)

    def score(self, trade: dict) -> dict:
        q_val = float(trade.get("quantity", 0))
        p_dev = trade.get("price_deviation")
        if p_dev is None:
            vwap = trade.get("vwap_at_time")
            price = trade.get("price", 0.0)
            if vwap and vwap != 0:
                p_dev = (price - vwap) / vwap
            else:
                p_dev = 0.0
        else:
            p_dev = float(p_dev)
        v_val = float(trade.get("trade_value", 0))

        # Check if we have at least 10 samples before scoring
        if len(self.quantities) < 10:
            scores = {
                "zscore_quantity": 0.0,
                "zscore_price": 0.0,
                "zscore_value": 0.0
            }
        else:
            # Quantity Z-Score
            q_arr = np.array(self.quantities)
            q_mean = np.mean(q_arr)
            q_std = np.std(q_arr)
            z_qty = (q_val - q_mean) / q_std if q_std > 0 else 0.0

            # Price deviation Z-Score
            p_arr = np.array(self.price_deviations)
            p_mean = np.mean(p_arr)
            p_std = np.std(p_arr)
            z_price = (p_dev - p_mean) / p_std if p_std > 0 else 0.0

            # Trade value Z-Score
            v_arr = np.array(self.trade_values)
            v_mean = np.mean(v_arr)
            v_std = np.std(v_arr)
            z_val = (v_val - v_mean) / v_std if v_std > 0 else 0.0

            scores = {
                "zscore_quantity": float(z_qty),
                "zscore_price": float(z_price),
                "zscore_value": float(z_val)
            }

        # Append AFTER scoring
        self.quantities.append(q_val)
        self.price_deviations.append(p_dev)
        self.trade_values.append(v_val)

        return scores


class IsolationForestDetector:
    def __init__(self, contamination=0.05, n_estimators=100, random_state=42):
        self.contamination = contamination
        self.n_estimators = n_estimators
        self.random_state = random_state
        self.model = IsolationForest(
            contamination=self.contamination,
            n_estimators=self.n_estimators,
            random_state=self.random_state
        )
        self.buffer = []
        self.trained = False

    def _extract_features(self, trade: dict) -> list:
        qty = float(trade.get("quantity", 0))
        p_dev = trade.get("price_deviation")
        if p_dev is None:
            vwap = trade.get("vwap_at_time")
            price = trade.get("price", 0.0)
            if vwap and vwap != 0:
                p_dev = (price - vwap) / vwap
            else:
                p_dev = 0.0
        else:
            p_dev = float(p_dev)
        val = float(trade.get("trade_value", 0))
        
        ts = trade.get("timestamp")
        if isinstance(ts, str):
            try:
                from dateutil.parser import parse
                dt = parse(ts)
                hour = dt.hour
            except Exception:
                hour = 12
        elif hasattr(ts, "hour"):
            hour = ts.hour
        else:
            hour = 12
            
        return [qty, abs(p_dev), val, hour]

    def score(self, trade: dict) -> float:
        if not self.trained:
            features = self._extract_features(trade)
            self.buffer.append(features)
            if len(self.buffer) == 50:
                self.model.fit(self.buffer)
                self.trained = True
            return 0.0
        
        features = self._extract_features(trade)
        score_val = self.model.decision_function([features])[0]
        return float(score_val)


def composite_score(zscores: dict, if_score: float) -> float:
    # max_z = max of absolute values of the three zscores, capped at 5.0, normalized to 0-1 (divide by 5.0)
    max_z = max(
        abs(zscores.get("zscore_quantity", 0.0)),
        abs(zscores.get("zscore_price", 0.0)),
        abs(zscores.get("zscore_value", 0.0))
    )
    max_z_capped = min(max_z, 5.0)
    z_norm = max_z_capped / 5.0

    # if_norm = clamp(-if_score * 2, 0, 1)
    if_norm = max(0.0, min(1.0, -if_score * 2))

    return 0.6 * z_norm + 0.4 * if_norm


def classify_severity(score: float) -> str:
    if score >= 0.85:
        return "CRITICAL"
    elif score >= 0.65:
        return "HIGH"
    elif score >= 0.40:
        return "MEDIUM"
    else:
        return "LOW"
