from fastapi import FastAPI, Query

from source.services.market_service import (
    analyze_market_signal,
    scan_multiple_markets,
    get_raw_market_data,
)

app = FastAPI(title="Real-Time Financial Market Signal API")


@app.get("/health")
def health_check() -> dict:
    """Return API health status."""
    return {"status": "ok"}


@app.get("/api/v1/signal")
async def get_market_signal(
    symbol: str = Query("BTCUSDT"),
    interval: str = Query("1m"),
    limit: int = Query(100, ge=50, le=1000),
) -> dict:
    """Return a trading signal for a market symbol."""
    return await analyze_market_signal(
        symbol=symbol,
        interval=interval,
        limit=limit,
    )
    
@app.get("/api/v1/scan")
async def scan_markets(
    symbols: str = Query("BTCUSDT,ETHUSDT,BNBUSDT,SOLUSDT"),
    interval: str = Query("1m"),
    limit: int = Query(100, ge=50, le=1000),
) -> dict:
    """Scan multiple market symbols concurrently and return ranked signals."""
    symbol_list = [
        symbol.strip().upper()
        for symbol in symbols.split(",")
        if symbol.strip()
    ]

    return await scan_multiple_markets(
        symbols=symbol_list,
        interval=interval,
        limit=limit,
    )
    
@app.get("/api/v1/raw")
async def get_raw_data(
    symbol: str = Query("BTCUSDT"),
    interval: str = Query("1m"),
    limit: int = Query(100, ge=1, le=1000),
) -> dict:
    """Return raw provider data for demo and debugging."""
    return await get_raw_market_data(
        symbol=symbol,
        interval=interval,
        limit=limit,
    )