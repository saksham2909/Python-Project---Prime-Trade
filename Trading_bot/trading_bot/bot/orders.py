from bot.client import BinanceClient
from bot.validators import validate_all
from bot.logging_config import setup_logger

logger = setup_logger()


class OrderManager:
    def __init__(self, api_key, api_secret):
        self.client = BinanceClient(api_key, api_secret)

    def place(self, symbol, side, order_type, quantity, price=None):
        # validate first before hitting API
        sym, sid, ot, qty, pr = validate_all(symbol, side, order_type, quantity, price)

        logger.info(f"Placing {ot} {sid} order | {sym} | qty={qty}" + (f" | price={pr}" if pr else ""))

        # print summary before sending
        print("\n--- Order Summary ---")
        print(f"  Symbol     : {sym}")
        print(f"  Side       : {sid}")
        print(f"  Type       : {ot}")
        print(f"  Quantity   : {qty}")
        if pr:
            print(f"  Price      : {pr}")
        print("---------------------")

        result = self.client.place_order(sym, sid, ot, qty, pr)
        return result

    def print_result(self, resp):
        print("\n--- Order Response ---")
        print(f"  Order ID      : {resp.get('orderId', 'N/A')}")
        print(f"  Status        : {resp.get('status', 'N/A')}")
        print(f"  Executed Qty  : {resp.get('executedQty', '0')}")

        avg = resp.get('avgPrice') or resp.get('price', '0')
        print(f"  Avg Price     : {avg}")
        print(f"  Type          : {resp.get('type', 'N/A')}")
        print(f"  Side          : {resp.get('side', 'N/A')}")
        print("----------------------")

        status = resp.get("status", "")
        if status in ("FILLED", "NEW", "PARTIALLY_FILLED"):
            print(f"[SUCCESS] Order accepted by exchange. Status: {status}")
        else:
            print(f"[WARNING] Unexpected status: {status}")
