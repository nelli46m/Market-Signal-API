import asyncio

from source.services.market_service import analyze_market_signal


async def main():
    result = await analyze_market_signal(
        symbol="BTCUSDT",
        interval="1m",
        limit=100,
    )

    print(result)


if __name__ == "__main__":
    asyncio.run(main())