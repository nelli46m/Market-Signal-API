from unittest.mock import patch
from fastapi.testclient import TestClient
from source.api import app


client = TestClient(app)


def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


@patch("source.api.analyze_market_signal")
def test_signal_endpoint_mock(mock_signal):
    mock_signal.return_value = {
        "symbol": "BTCUSDT",
        "analysis": {
            "signal": "BUY"
        }
    }

    response = client.get(
        "/api/v1/signal?symbol=BTCUSDT&interval=1m&limit=100"
    )

    assert response.status_code == 200

    data = response.json()

    assert data["symbol"] == "BTCUSDT"
    assert data["analysis"]["signal"] == "BUY"