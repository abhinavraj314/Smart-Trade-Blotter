import pytest
import numpy as np
from backend.services.anomaly_detector import (
    ZScoreDetector,
    composite_score,
    classify_severity
)

def test_z_score_detector_calculation():
    detector = ZScoreDetector(window=100)
    
    # Generate 20 mock trades
    quantities = [float(i * 100) for i in range(1, 21)]
    price_deviations = [float(i * 0.001) for i in range(1, 21)]
    trade_values = [float(i * 500) for i in range(1, 21)]
    
    trades = []
    for i in range(20):
        trades.append({
            "quantity": quantities[i],
            "price_deviation": price_deviations[i],
            "trade_value": trade_values[i]
        })
        
    # Feed first 10 trades and ensure they return 0.0 (deque size < 10 before scoring)
    for i in range(10):
        scores = detector.score(trades[i])
        assert scores["zscore_quantity"] == 0.0
        assert scores["zscore_price"] == 0.0
        assert scores["zscore_value"] == 0.0
        
    # The 11th trade (index 10) and onward are scored against history
    for i in range(10, 20):
        # We manually compute mean and std of the current deques (which holds elements from 0 to i-1)
        hist_qty = quantities[:i]
        hist_p_dev = price_deviations[:i]
        hist_val = trade_values[:i]
        
        q_mean, q_std = np.mean(hist_qty), np.std(hist_qty)
        p_mean, p_std = np.mean(hist_p_dev), np.std(hist_p_dev)
        v_mean, v_std = np.mean(hist_val), np.std(hist_val)
        
        expected_z_qty = (quantities[i] - q_mean) / q_std if q_std > 0 else 0.0
        expected_z_price = (price_deviations[i] - p_mean) / p_std if p_std > 0 else 0.0
        expected_z_val = (trade_values[i] - v_mean) / v_std if v_std > 0 else 0.0
        
        scores = detector.score(trades[i])
        
        assert abs(scores["zscore_quantity"] - expected_z_qty) < 1e-7
        assert abs(scores["zscore_price"] - expected_z_price) < 1e-7
        assert abs(scores["zscore_value"] - expected_z_val) < 1e-7


def test_z_score_detector_fewer_than_10():
    detector = ZScoreDetector(window=100)
    for i in range(9):
        scores = detector.score({
            "quantity": 100.0,
            "price_deviation": 0.01,
            "trade_value": 1000.0
        })
        assert scores["zscore_quantity"] == 0.0
        assert scores["zscore_price"] == 0.0
        assert scores["zscore_value"] == 0.0


def test_composite_score_known_inputs():
    # Test case 1:
    # zscores max absolute value is 3.0 (which is 3.0/5.0 = 0.6 normalized)
    # if_score is -0.2 (which is -(-0.2)*2 = 0.4 clamped)
    # composite: 0.6 * 0.6 + 0.4 * 0.4 = 0.36 + 0.16 = 0.52
    zscores1 = {
        "zscore_quantity": 2.0,
        "zscore_price": -1.0,
        "zscore_value": 3.0
    }
    if_score1 = -0.2
    assert abs(composite_score(zscores1, if_score1) - 0.52) < 1e-7

    # Test case 2 (capping at 5.0):
    # zscores max absolute value is 6.0 (which caps to 5.0 -> 5.0/5.0 = 1.0 normalized)
    # if_score is -0.8 (which is -(-0.8)*2 = 1.6 clamped to 1.0)
    # composite: 0.6 * 1.0 + 0.4 * 1.0 = 1.0
    zscores2 = {
        "zscore_quantity": -6.0,
        "zscore_price": 0.5,
        "zscore_value": 1.2
    }
    if_score2 = -0.8
    assert abs(composite_score(zscores2, if_score2) - 1.0) < 1e-7

    # Test case 3 (clamping IF score lower bound):
    # zscores max absolute value is 0.0 -> 0.0 normalized
    # if_score is 0.5 (which is -(0.5)*2 = -1.0 clamped to 0.0)
    # composite: 0.0
    zscores3 = {
        "zscore_quantity": 0.0,
        "zscore_price": 0.0,
        "zscore_value": 0.0
    }
    if_score3 = 0.5
    assert abs(composite_score(zscores3, if_score3) - 0.0) < 1e-7


def test_classify_severity_boundary():
    assert classify_severity(0.85) == "CRITICAL"
    assert classify_severity(0.86) == "CRITICAL"
    assert classify_severity(0.65) == "HIGH"
    assert classify_severity(0.70) == "HIGH"
    assert classify_severity(0.40) == "MEDIUM"
    assert classify_severity(0.45) == "MEDIUM"
    assert classify_severity(0.0) == "LOW"
    assert classify_severity(0.39) == "LOW"
