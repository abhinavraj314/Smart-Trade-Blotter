import random
import sys
from datetime import datetime, timezone
import uuid
import numpy as np

# Adjust imports to be absolute and relative to workspace root
from backend.services.trade_generator import TradeGenerator
from backend.services.anomaly_detector import (
    ZScoreDetector,
    IsolationForestDetector,
    composite_score,
    classify_severity
)

def main():
    print("====================================================")
    print("Starting Anomaly Detection Simulation & Validation")
    print("====================================================")
    
    print("Initializing Z-Score and Isolation Forest detectors...")
    z_detector = ZScoreDetector(window=100)
    if_detector = IsolationForestDetector(contamination=0.05, n_estimators=100, random_state=42)

    # 1. Generate 200 synthetic trades for AAPL around vwap of 180.0
    print("Generating 200 baseline trades for AAPL (VWAP = 180.0)...")
    trades = []
    for _ in range(200):
        trade = TradeGenerator.generate_trade(vwap=180.0, symbol="AAPL")
        trades.append(trade)

    # 2. Inject 10 large anomalies into the mix
    # Inserting in the second half of the list to ensure detectors are fully warmed up
    print("Manually injecting 10 large-size anomalies (Qty: 500k-2M)...")
    injected_ids = set()
    for i in range(10):
        trade = TradeGenerator.generate_trade(vwap=180.0, symbol="AAPL")
        
        # Override with large quantity between 500k and 2M (rounded to 100)
        qty = int(random.randint(5000, 20000) * 100)
        trade["quantity"] = qty
        trade["trade_value"] = float(trade["price"] * qty)
        
        # Inject larger price deviation on some of them to test multivariable anomalies
        if i % 2 == 0:
            # 2% or -2% price deviation
            dev = random.choice([0.02, -0.02])
            trade["price"] = float(180.0 * (1.0 + dev))
            trade["price_deviation"] = dev
            trade["trade_value"] = float(trade["price"] * qty)

        insert_idx = random.randint(60, len(trades))
        trades.insert(insert_idx, trade)
        injected_ids.add(trade["trade_id"])

    # 3. Process every trade sequentially
    print(f"Processing {len(trades)} total trades sequentially...")
    
    flagged_high_or_critical = 0
    flagged_injected = 0
    anomalies_detected = []
    
    for idx, trade in enumerate(trades):
        z_scores = z_detector.score(trade)
        if_score = if_detector.score(trade)
        
        comp_score = composite_score(z_scores, if_score)
        severity = classify_severity(comp_score)
        
        is_injected = trade["trade_id"] in injected_ids
        
        if severity in ["HIGH", "CRITICAL"]:
            flagged_high_or_critical += 1
            if is_injected:
                flagged_injected += 1
            anomalies_detected.append((idx, trade, comp_score, severity, is_injected))

    print("\n====================================================")
    print("DETECTION RESULTS SUMMARY")
    print("====================================================")
    print(f"Total Trades Run:                       {len(trades)}")
    print(f"Total Injected Anomalies:               {len(injected_ids)}")
    print(f"Total Flags Raised (HIGH/CRITICAL):      {flagged_high_or_critical}")
    print(f"Injected Anomalies Detected (Accuracy): {flagged_injected}/{len(injected_ids)} ({flagged_injected * 10.0:.1f}%)")
    
    print("\n====================================================")
    print("FLAGGED TRADES DETAILS")
    print("====================================================")
    for idx, t, score, sev, is_inj in anomalies_detected:
        type_str = "[INJECTED ANOMALY]" if is_inj else "[PSEUDO-ANOMALY]"
        print(f"Index: {idx:3d} | Qty: {t['quantity']:9,d} | Dev: {t['price_deviation'] * 100.0:+6.2f}% | Score: {score:.4f} | Severity: {sev:8s} | Type: {type_str}")
        
    print("\n====================================================")
    print("ALL INJECTED ANOMALIES DETAILED SCORES")
    print("====================================================")
    # Reset detectors to run again and print detailed breakdown for injected ones
    z_detector_dbg = ZScoreDetector(window=100)
    if_detector_dbg = IsolationForestDetector(contamination=0.05, n_estimators=100, random_state=42)
    for idx, trade in enumerate(trades):
        z_scores = z_detector_dbg.score(trade)
        if_score = if_detector_dbg.score(trade)
        comp_score = composite_score(z_scores, if_score)
        severity = classify_severity(comp_score)
        is_injected = trade["trade_id"] in injected_ids
        if is_injected:
            print(f"Index: {idx:3d} | Qty: {trade['quantity']:9,d} | Z-Qty: {z_scores['zscore_quantity']:+6.2f} | Z-Val: {z_scores['zscore_value']:+6.2f} | IF: {if_score:+.4f} | Comp: {comp_score:.4f} | Severity: {severity}")
    print("====================================================")

if __name__ == "__main__":
    main()
