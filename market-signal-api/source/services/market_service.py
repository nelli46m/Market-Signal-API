import asyncio

import aiohttp
from source.cache import get_cache, set_cache
from source.providers.binance import fetch_binance_price, fetch_binance_klines
from source.services.normalizers import normalize_binance_klines
from source.services.signal_engine import generate_trading_signal


async def get_raw_market_data(
    symbol: str = "BTCUSDT",
    interval: str = "1m",
    limit: int = 100,
) -> dict:
    """
    Fetch raw Binance price and kline data without processing.
    Useful for demonstrating raw input data in the API.
    """

    async with aiohttp.ClientSession() as session:
        price_data = await fetch_binance_price(session, symbol)
        kline_data = await fetch_binance_klines(session, symbol, interval, limit)

    return {
        "symbol": symbol,
        "interval": interval,
        "raw_price": price_data,
        "raw_kline_count": len(kline_data),
        "raw_klines_sample": kline_data[:3],
    }



async def analyze_market_signal(
    symbol: str = "BTCUSDT",
    interval: str = "1m",
    limit: int = 100,
) -> dict:
    """
    Fetch live Binance market data, normalize it, and generate a trading signal.
    Uses short in-memory cache to reduce repeated API calls.
    """

    cache_key = f"signal:{symbol}:{interval}:{limit}"
    cached_result = get_cache(cache_key)

    if cached_result is not None:
        cached_result["cache_hit"] = True
        return cached_result

    async with aiohttp.ClientSession() as session:
        price_data = await fetch_binance_price(session, symbol)
        kline_data = await fetch_binance_klines(session, symbol, interval, limit)

    df = normalize_binance_klines(kline_data)
    signal_result = generate_trading_signal(df)

    result = {
        "symbol": symbol,
        "interval": interval,
        "latest_raw_price": price_data,
        "analysis": signal_result,
        "cache_hit": False,
    }

    set_cache(cache_key, result)

    return result


async def scan_multiple_markets(
    symbols: list[str],
    interval: str = "1m",
    limit: int = 100,
) -> dict:
    """
    Analyze multiple market symbols concurrently using asyncio.gather.
    """

    tasks = [
        analyze_market_signal(symbol=symbol, interval=interval, limit=limit)
        for symbol in symbols
    ]

    results = await asyncio.gather(*tasks, return_exceptions=True)

    successful_results = []
    failed_symbols = []

    for symbol, result in zip(symbols, results):
        if isinstance(result, Exception):
            failed_symbols.append(symbol)
        else:
            successful_results.append(result)

    ranked_results = sorted(
        successful_results,
        key=lambda item: item["analysis"].get("price_zscore", 0),
        reverse=True,
    )

    return {
        "symbols_requested": symbols,
        "symbols_successful": len(successful_results),
        "symbols_failed": failed_symbols,
        "results": ranked_results,
    }