# Trading Bot – Binance Futures Testnet

A simple CLI-based trading bot for placing Market and Limit orders on Binance Futures Testnet (USDT-M).

---

## Project Structure

```
trading_bot/
  bot/
    __init__.py
    client.py          # Binance API wrapper (auth, signing, requests)
    orders.py          # Order placement + result printing
    validators.py      # Input validation logic
    logging_config.py  # Logger setup
  cli.py               # CLI entry point
  .env.example         # Template for API credentials
  requirements.txt
  README.md
```

---

## Setup

### 1. Get Testnet API Keys

1. Go to [https://testnet.binancefuture.com](https://testnet.binancefuture.com)
2. Login with GitHub (top right)
3. Once logged in, go to **API Key** tab
4. Click **Generate** – copy the API Key and Secret immediately (secret shown only once)

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure Credentials

```bash
cp .env.example .env
```

Edit `.env` and paste your keys:

```
BINANCE_API_KEY=your_key_here
BINANCE_API_SECRET=your_secret_here
```

---

## How to Run

### Place a MARKET order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --qty 0.01
```

### Place a LIMIT order

```bash
python cli.py --symbol ETHUSDT --side SELL --type LIMIT --qty 0.05 --price 3000
```

### All arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--symbol` | Yes | Trading pair e.g. `BTCUSDT` |
| `--side` | Yes | `BUY` or `SELL` |
| `--type` | Yes | `MARKET` or `LIMIT` |
| `--qty` | Yes | Quantity to trade |
| `--price` | Only for LIMIT | Limit price |

---

## Logs

All requests and responses are logged to `logs/bot.log`.

The log captures:
- Every outgoing order request (params)
- Raw API response
- Errors with context

---

## Assumptions

- Only USDT-M Futures Testnet is supported (not spot, not coin-margined)
- Symbol must end with `USDT` – the bot rejects others as a basic sanity check
- LIMIT orders use `timeInForce=GTC` (Good Till Cancelled) by default
- Credentials are loaded from `.env` file in project root
- Testnet account needs to have balance; bot doesn't fund accounts

---

## Notes

- If you get `APIError: -2015`, your API key is invalid or didn't save properly — regenerate
- If order status shows `NEW` for a limit order, that's normal — it's sitting in the order book
- Testnet resets periodically so old orders may disappear
