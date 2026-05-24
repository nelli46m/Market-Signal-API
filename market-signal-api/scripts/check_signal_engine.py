import json
from pathlib import Path

from source.services.normalizers import normalize_binance_klines
from source.services.signal_engine import generate_trading_signal


fixture_path = Path("tests/fixtures/binance_btc_klines.json")

with open(fixture_path, "r", encoding="utf-8") as f:
    raw_klines = json.load(f)

df = normalize_binance_klines(raw_klines)

signal_result = generate_trading_signal(df)

print("\nTrading signal result:")
print(signal_result)