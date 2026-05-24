import numpy as np
import pandas as pd
from scipy.stats import zscore


def generate_trading_signal(df: pd.DataFrame) -> dict:
    """
    Generate a simple trading signal using moving averages,
    rolling volatility, and price z-score.
    """

    if df.empty or len(df) < 50:
        return {
            "signal": "NO_DATA",
            "reason": "At least 50 candles are required.",
        }

    data = df.sort_values("timestamp_utc").copy()

    data["return_1"] = data["close"].pct_change()
    data["sma_fast"] = data["close"].rolling(window=20).mean()
    data["sma_slow"] = data["close"].rolling(window=50).mean()
    data["volatility_20"] = data["return_1"].rolling(window=20).std()

    data["price_zscore"] = zscore(
        data["close"].to_numpy(),
        nan_policy="omit",
    )

    latest = data.iloc[-1]

    trend_up = latest["sma_fast"] > latest["sma_slow"]
    momentum_up = latest["close"] > latest["sma_fast"]
    volatility_ok = latest["volatility_20"] < 0.01

    if trend_up and momentum_up and volatility_ok:
        signal = "BUY"
    elif not trend_up and latest["close"] < latest["sma_fast"]:
        signal = "SELL"
    else:
        signal = "HOLD"

    return {
        "signal": signal,
        "latest_price": round(float(latest["close"]), 2),
        "sma_fast_20": round(float(latest["sma_fast"]), 2),
        "sma_slow_50": round(float(latest["sma_slow"]), 2),
        "volatility_20": round(float(latest["volatility_20"]), 6),
        "price_zscore": round(float(latest["price_zscore"]), 4),
        "candles_used": int(len(data)),
    }