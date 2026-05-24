import pandas as pd


def normalize_binance_klines(raw_klines: list) -> pd.DataFrame:
    """
    Convert Binance kline JSON into a clean, memory-optimized pandas DataFrame.
    """

    columns = [
        "open_time_ms",
        "open",
        "high",
        "low",
        "close",
        "volume",
        "close_time_ms",
        "quote_asset_volume",
        "trade_count",
        "taker_buy_base_volume",
        "taker_buy_quote_volume",
        "ignore",
    ]

    df = pd.DataFrame(raw_klines, columns=columns)

    df = df.drop(columns=["ignore"])

    numeric_columns = [
        "open",
        "high",
        "low",
        "close",
        "volume",
        "quote_asset_volume",
        "taker_buy_base_volume",
        "taker_buy_quote_volume",
    ]

    for col in numeric_columns:
        df[col] = pd.to_numeric(df[col], errors="coerce").astype("float32")

    integer_columns = [
        "open_time_ms",
        "close_time_ms",
        "trade_count",
    ]

    for col in integer_columns:
        df[col] = pd.to_numeric(df[col], errors="coerce", downcast="integer")

    df["timestamp_utc"] = pd.to_datetime(
        df["open_time_ms"],
        unit="ms",
        utc=True,
    )

    df["provider"] = "binance"
    df["provider"] = df["provider"].astype("category")

    return df