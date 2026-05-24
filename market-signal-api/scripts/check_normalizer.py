import json
from pathlib import Path

from source.services.normalizers import normalize_binance_klines


fixture_path = Path("tests/fixtures/binance_btc_klines.json")

with open(fixture_path, "r", encoding="utf-8") as f:
    raw_klines = json.load(f)

df = normalize_binance_klines(raw_klines)

print("\nFirst 5 rows:")
print(df.head())

print("\nColumns:")
print(df.columns.tolist())

print("\nData types:")
print(df.dtypes)

print("\nShape:")
print(df.shape)

print("\nMemory usage:")
print(df.memory_usage(deep=True))