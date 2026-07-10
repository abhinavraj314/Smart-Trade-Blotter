import random
from datetime import datetime, timezone
import pandas as pd
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.config import settings

# Import models, services, store, and detectors
from backend.models.trade import Trade, Side
from backend.models.anomaly import AnomalyEvent, AnomalySeverity
from backend.services.market_data import MarketDataService
from backend.services.vwap import calculate_vwap
from backend.services.trade_generator import TradeGenerator, SYMBOLS
from backend.services.anomaly_detector import (
    ZScoreDetector,
    IsolationForestDetector,
    composite_score,
    classify_severity
)
from backend.store.in_memory import TradeStore

app = FastAPI(
    title=settings.PROJECT_NAME,
    docs_url="/docs" if settings.ENV == "development" or settings.DEBUG else None,
    redoc_url="/redoc" if settings.ENV == "development" or settings.DEBUG else None,
)

# CORS configuration
if settings.ENV == "development":
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.ALLOWED_ORIGINS,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

# Shared singletons for dev simulation
trade_store = TradeStore()
market_data_service = MarketDataService()
z_score_detector = ZScoreDetector(window=100)
isolation_forest_detector = IsolationForestDetector(contamination=0.05, n_estimators=100, random_state=42)

@app.get("/health")
async def health_check():
    return {"status": "ok", "service": "trade-blotter-api"}

# TEMPORARY — replaced by proper ingestion endpoint in Sprint 4.
@app.post("/api/dev/simulate-trade")
async def simulate_trade():
    # Pick a random symbol from SYMBOLS
    symbol = random.choice(SYMBOLS)
    
    # Get VWAP via MarketDataService + calculate_vwap, fallback to 180.0
    vwap = 180.0
    try:
        df = market_data_service.fetch_intraday_bars(symbol)
        if not df.empty:
            vwap_series = calculate_vwap(df)
            if not vwap_series.empty and not pd.isna(vwap_series.iloc[-1]):
                vwap = float(vwap_series.iloc[-1])
    except Exception:
        pass # fallback is already 180.0
        
    # Generate one trade
    trade_dict = TradeGenerator.generate_trade(vwap, symbol)
    
    # Run through detectors
    z_scores = z_score_detector.score(trade_dict)
    if_score = isolation_forest_detector.score(trade_dict)
    
    # Calculate composite score and severity
    comp_score = composite_score(z_scores, if_score)
    severity_str = classify_severity(comp_score)
    
    # Convert and store trade
    trade_obj = Trade(
        trade_id=trade_dict["trade_id"],
        symbol=trade_dict["symbol"],
        trader_id=trade_dict["trader_id"],
        side=Side(trade_dict["side"]),
        quantity=trade_dict["quantity"],
        price=trade_dict["price"],
        timestamp=trade_dict["timestamp"],
        venue=trade_dict["venue"],
        order_type=trade_dict["order_type"],
        trade_value=trade_dict["trade_value"],
        vwap_at_time=trade_dict["vwap_at_time"],
        price_deviation=trade_dict["price_deviation"]
    )
    trade_store.add_trade(trade_obj)
    
    # Create and store anomaly if severity is not LOW
    anomaly_obj = None
    if severity_str != "LOW":
        # Generate simple triggers/flags based on metrics
        flags = []
        if abs(z_scores.get("zscore_quantity", 0.0)) > 2.0:
            flags.append(f"Large volume deviation: Z-Score Qty = {z_scores['zscore_quantity']:.2f}")
        if abs(z_scores.get("zscore_price", 0.0)) > 2.0:
            flags.append(f"Price deviation from VWAP: Z-Score Price = {z_scores['zscore_price']:.2f}")
        if abs(z_scores.get("zscore_value", 0.0)) > 2.0:
            flags.append(f"Extreme trade value: Z-Score Value = {z_scores['zscore_value']:.2f}")
        if if_score < 0:
            flags.append(f"Isolation Forest anomaly flagged: score = {if_score:.4f}")
            
        anomaly_obj = AnomalyEvent(
            trade_id=trade_obj.trade_id,
            symbol=trade_obj.symbol,
            trader_id=trade_obj.trader_id,
            timestamp=datetime.now(timezone.utc),
            zscore_quantity=z_scores.get("zscore_quantity", 0.0),
            zscore_price=z_scores.get("zscore_price", 0.0),
            zscore_value=z_scores.get("zscore_value", 0.0),
            isolation_score=if_score,
            composite_score=comp_score,
            severity=AnomalySeverity(severity_str),
            flags=flags
        )
        trade_store.add_anomaly(anomaly_obj)
        
    return {
        "trade": trade_obj,
        "severity": severity_str,
        "scores": {
            "z_scores": z_scores,
            "if_score": if_score,
            "composite_score": comp_score
        },
        "anomaly": anomaly_obj
    }
