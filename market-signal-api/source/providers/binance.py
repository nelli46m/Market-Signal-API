import aiohttp


BASE_URL = "https://data-api.binance.vision"


async def fetch_binance_price(session: aiohttp.ClientSession, symbol: str) -> dict:
    """Fetch the latest price for one Binance trading symbol."""
    url = f"{BASE_URL}/api/v3/ticker/price"
    params = {"symbol": symbol}

    async with session.get(url, params=params, timeout=10) as response:
        response.raise_for_status()
        return await response.json()


async def fetch_binance_klines(
    session: aiohttp.ClientSession,
    symbol: str,
    interval: str = "1m",
    limit: int = 100,
) -> list:
    """Fetch Binance candlestick data for one trading symbol."""
    url = f"{BASE_URL}/api/v3/klines"
    params = {
        "symbol": symbol,
        "interval": interval,
        "limit": limit,
    }

    async with session.get(url, params=params, timeout=10) as response:
        response.raise_for_status()
        return await response.json()