import asyncio
import time

from source.services.market_service import analyze_market_signal, scan_multiple_markets


SYMBOLS = ["BTCUSDT", "ETHUSDT", "BNBUSDT", "SOLUSDT"]


async def run_sequential():
    results = []

    for symbol in SYMBOLS:
        result = await analyze_market_signal(symbol=symbol, interval="1m", limit=100)
        results.append(result)

    return results


async def run_concurrent():
    return await scan_multiple_markets(
        symbols=SYMBOLS,
        interval="1m",
        limit=100,
    )


async def main():
    start = time.perf_counter()
    await run_sequential()
    sequential_time = time.perf_counter() - start

    start = time.perf_counter()
    await run_concurrent()
    concurrent_time = time.perf_counter() - start

    speedup = sequential_time / concurrent_time if concurrent_time > 0 else 0

    print("\nConcurrency Benchmark")
    print("---------------------")
    print(f"Symbols tested: {SYMBOLS}")
    print(f"Sequential time: {sequential_time:.3f} seconds")
    print(f"Concurrent time: {concurrent_time:.3f} seconds")
    print(f"Speedup: {speedup:.2f}x faster")


if __name__ == "__main__":
    asyncio.run(main())