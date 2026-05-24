# Real-Time Financial Market Analysis and Trading Signal API

## Project Overview

This project is a high-performance financial market analysis microservice built using FastAPI, asyncio, aiohttp, pandas, NumPy, and SciPy.

The system fetches live market data from Binance, processes and normalizes the data efficiently, computes statistical indicators, and generates trading signals through a REST API.

The project emphasizes architecture, concurrency, memory optimization, and testing rather than complex machine learning models.

---

## Features

- Live Binance market data
- Async API requests using aiohttp
- Concurrent market scanning with asyncio.gather
- Memory-optimized pandas processing
- Statistical signal engine
- FastAPI REST endpoints
- Swagger documentation
- pytest testing suite
- Mocked API tests
- Performance benchmark

---

## Architecture

The project follows a modular architecture.

```text
source/
├── api.py
├── providers/
├── services/
```

### Provider Layer

Responsible for:

- Fetching raw Binance market data
- HTTP communication
- Returning raw JSON payloads

### Service Layer

Responsible for:

- Data normalization
- DataFrame construction
- Memory optimization
- Statistical analysis
- Signal generation
- Multi-symbol scanning

### API Layer

Responsible for:

- Routing
- Validation
- JSON responses

---

## Technology Stack

- Python
- FastAPI
- aiohttp
- asyncio
- pandas
- NumPy
- SciPy
- pytest
- unittest.mock

---

## Concurrency Design

This project uses:

- asyncio
- aiohttp
- asyncio.gather

The workload is I/O-bound because the bottleneck is waiting for remote market APIs.

Instead of waiting for one HTTP request at a time, the system executes multiple requests concurrently.

### Concurrency Benchmark

Sequential execution:

```text
6.046 seconds
```

Concurrent execution:

```text
1.505 seconds
```

Speedup:

```text
4.02x faster
```

This demonstrates the advantage of asynchronous I/O for market-data systems.

---

## Memory Optimization

The project deliberately optimizes memory usage.

Techniques:

- float64 → float32 downcasting
- category dtype conversion
- removal of unnecessary columns

Example:

```python
astype("float32")
astype("category")
```

These optimizations reduce RAM usage and improve processing efficiency.

---

## Statistical Analysis

The signal engine computes:

- SMA20
- SMA50
- Rolling volatility
- Price z-score

Signal types:

- BUY
- HOLD
- SELL

The system combines trend, momentum, and volatility information to generate signals.

---

## API Endpoints

### Health Check

```text
GET /health
```

Returns:

```json
{
  "status": "ok"
}
```

---

### Raw Market Data

```text
GET /api/v1/raw
```

Returns:

- raw Binance price
- raw candle data sample
- provider payload

---

### Trading Signal

```text
GET /api/v1/signal
```

Returns:

- live price
- SMA20
- SMA50
- volatility
- z-score
- BUY/HOLD/SELL signal

---

### Multi-Symbol Scan

```text
GET /api/v1/scan
```

Scans:

- BTCUSDT
- ETHUSDT
- BNBUSDT
- SOLUSDT

concurrently using asyncio.gather.

---

## Installation

Create virtual environment:

```bash
python -m venv .venv
```

Activate:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run API:

```bash
python main.py
```

Swagger:

```text
http://127.0.0.1:8000/docs
```

---

## Testing


Run tests:

```bash
pytest -q
```

Current status:

```text
5 passed
```

Testing includes:

- Parametrized tests
- Mocked API calls
- FastAPI endpoint tests
- Service-layer tests

---

## Repository Structure

```text
market-signal-api/
├── main.py
├── README.md
├── requirements.txt
├── pytest.ini
├── source/
│   ├── api.py
│   ├── providers/
│   └── services/
├── tests/
└── scripts/
```

---

## Future Improvements

Possible extensions:

- CoinGecko integration
- Stock-market providers
- Caching layer
- Historical backtesting
- WebSocket live streaming