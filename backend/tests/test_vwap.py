import pytest
import pandas as pd
import numpy as np
from backend.services.vwap import calculate_vwap

def test_calculate_vwap_normal():
    # Constructing a 5-row hand-crafted DataFrame
    # Row 0: high=10.0, low=8.0, close=9.0, volume=100
    #   typical_price = (10+8+9)/3 = 9.0
    #   cum_volume = 100, cum_value = 9.0 * 100 = 900.0
    #   expected_vwap = 900.0 / 100 = 9.00
    #
    # Row 1: high=11.0, low=9.0, close=10.0, volume=200
    #   typical_price = (11+9+10)/3 = 10.0
    #   cum_volume = 300, cum_value = 900 + 2000 = 2900.0
    #   expected_vwap = 2900.0 / 300 = 9.6667
    #
    # Row 2: high=12.0, low=10.0, close=11.0, volume=150
    #   typical_price = (12+10+11)/3 = 11.0
    #   cum_volume = 450, cum_value = 2900 + 1650 = 4550.0
    #   expected_vwap = 4550.0 / 450 = 10.1111
    #
    # Row 3: high=11.5, low=10.5, close=11.0, volume=300
    #   typical_price = (11.5+10.5+11)/3 = 11.0
    #   cum_volume = 750, cum_value = 4550 + 3300 = 7850.0
    #   expected_vwap = 7850.0 / 750 = 10.4667
    #
    # Row 4: high=13.0, low=11.0, close=12.0, volume=250
    #   typical_price = (13+11+12)/3 = 12.0
    #   cum_volume = 1000, cum_value = 7850 + 3000 = 10850.0
    #   expected_vwap = 10850.0 / 1000 = 10.85
    data = {
        "high": [10.0, 11.0, 12.0, 11.5, 13.0],
        "low": [8.0, 9.0, 10.0, 10.5, 11.0],
        "close": [9.0, 10.0, 11.0, 11.0, 12.0],
        "volume": [100, 200, 150, 300, 250]
    }
    df = pd.DataFrame(data)
    expected = [9.0, 2900.0/300.0, 4550.0/450.0, 7850.0/750.0, 10.85]
    
    result = calculate_vwap(df)
    
    assert len(result) == 5
    for i in range(5):
        assert abs(result.iloc[i] - expected[i]) < 0.01

def test_calculate_vwap_zero_volume():
    # If volume is all zero, should return NaN series and not raise ZeroDivisionError
    data = {
        "high": [10.0, 11.0],
        "low": [8.0, 9.0],
        "close": [9.0, 10.0],
        "volume": [0, 0]
    }
    df = pd.DataFrame(data)
    result = calculate_vwap(df)
    assert len(result) == 2
    assert np.isnan(result.iloc[0])
    assert np.isnan(result.iloc[1])

def test_calculate_vwap_empty():
    df = pd.DataFrame()
    result = calculate_vwap(df)
    assert result.empty
    assert isinstance(result, pd.Series)
