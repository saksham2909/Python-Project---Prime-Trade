import argparse
import os
import sys
from dotenv import load_dotenv

from bot.orders import OrderManager
from bot.logging_config import setup_logger

load_dotenv()
logger = setup_logger()


def get_credentials():
    key = os.getenv("BINANCE_API_KEY", "").strip()
    secret = os.getenv("BINANCE_API_SECRET", "").strip()

    if not key or not secret:
        print("[ERROR] API keys not found.")
        print("  Set BINANCE_API_KEY and BINANCE_API_SECRET in a .env file or env vars.")
        sys.exit(1)

    return key, secret


def build_parser():
    p = argparse.ArgumentParser(
        description="Binance Futures Testnet - Simple Order Placer",
        epilog="Example: python cli.py --symbol BTCUSDT --side BUY --type MARKET --qty 0.01"
    )

    p.add_argument("--symbol", required=True, help="Trading pair e.g. BTCUSDT")
    p.add_argument("--side", required=True, choices=["BUY", "SELL"], help="BUY or SELL")
    p.add_argument(
        "--type", dest="order_type", required=True,
        choices=["MARKET", "LIMIT"], help="Order type"
    )
    p.add_argument("--qty", required=True, type=float, help="Quantity to trade")
    p.add_argument("--price", type=float, default=None, help="Limit price (only for LIMIT orders)")

    return p


def main():
    parser = build_parser()
    args = parser.parse_args()

    logger.info(f"CLI called with: symbol={args.symbol} side={args.side} type={args.order_type} qty={args.qty} price={args.price}")

    # basic check before even hitting API
    if args.order_type == "LIMIT" and args.price is None:
        print("[ERROR] --price is required for LIMIT orders")
        sys.exit(1)

    api_key, api_secret = get_credentials()

    mgr = OrderManager(api_key, api_secret)

    try:
        resp = mgr.place(
            symbol=args.symbol,
            side=args.side,
            order_type=args.order_type,
            quantity=args.qty,
            price=args.price
        )
        mgr.print_result(resp)

    except ValueError as e:
        # validation errors
        logger.error(f"Validation failed: {e}")
        print(f"[INPUT ERROR] {e}")
        sys.exit(1)

    except RuntimeError as e:
        # API / network errors
        logger.error(f"Runtime error: {e}")
        print(f"[API ERROR] {e}")
        sys.exit(1)

    except Exception as e:
        logger.exception(f"Something unexpected happened: {e}")
        print(f"[UNEXPECTED ERROR] {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
