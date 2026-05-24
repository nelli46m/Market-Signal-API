from unittest.mock import AsyncMock, patch

import pytest

from source.services.market_service import analyze_market_signal


@pytest.mark.asyncio
@patch("source.services.market_service.fetch_binance_klines")
@patch("source.services.market_service.fetch_binance_price")
async def test_market_service_mock(
    mock_price,
    mock_klines,
):
    mock_price.return_value = {
        "symbol": "BTCUSDT",
        "price": "50000.00",
    }

    mock_klines.return_value = [
        [
            1000,
            "50000",
            "50100",
            "49900",
            "50050",
            "100",
            2000,
            "1000",
            10,
            "50",
            "500",
            "0",
        ]
    ] * 100

    result = await analyze_market_signal(
        symbol="BTCUSDT",
        interval="1m",
        limit=100,
    )

    assert result["symbol"] == "BTCUSDT"
    assert "analysis" in result
    assert result["latest_raw_price"]["price"] == "50000.00"