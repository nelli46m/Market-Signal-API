import asyncio
import json
from pathlib import Path

import aiohttp


BASE_URL = "https://data-api.binance.vision"


async def fetch_json(session, endpoint, params=None):
    """Fetch JSON data from Binance public market API."""
    url = f"{BASE_URL}{endpoint}"

    async with session.get(url, params=params, timeout=10) as response:
        response.raise_for_status()
        return await response.json()


async def main():
    """Fetch real BTC price and kline data from Binance."""
    async with aiohttp.ClientSession() as session:
        price_data = await fetch_json(
            session,
            "/api/v3/ticker/price",
            {"symbol": "BTCUSDT"},
        )

        kline_data = await fetch_json(
            session,
            "/api/v3/klines",
            {
                "symbol": "BTCUSDT",
                "interval": "1m",
                "limit": 100,
            },
        )

    fixture_dir = Path("tests/fixtures")
    fixture_dir.mkdir(parents=True, exist_ok=True)

    (fixture_dir / "binance_btc_price.json").write_text(
        json.dumps(price_data, indent=2),
        encoding="utf-8",
    )

    (fixture_dir / "binance_btc_klines.json").write_text(
        json.dumps(kline_data, indent=2),
        encoding="utf-8",
    )

    print("Latest BTC price:")
    print(price_data)

    print(f"\nSaved {len(kline_data)} candle rows.")
    print("Files created:")
    print("tests/fixtures/binance_btc_price.json")
    print("tests/fixtures/binance_btc_klines.json")


if __name__ == "__main__":
    asyncio.run(main())