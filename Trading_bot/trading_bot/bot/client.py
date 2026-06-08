import time
import hmac
import hashlib
import requests
from urllib.parse import urlencode

from bot.logging_config import setup_logger

# testnet base, NOT production
BASE_URL = "https://testnet.binancefuture.com"

logger = setup_logger()


class BinanceClient:
    def __init__(self, api_key, api_secret):
        self.api_key = api_key
        self.api_secret = api_secret
        self.session = requests.Session()
        self.session.headers.update({
            "X-MBX-APIKEY": self.api_key
        })

    def _sign(self, params):
        # binance needs HMAC SHA256 signature on query string
        query = urlencode(params)
        sig = hmac.new(
            self.api_secret.encode("utf-8"),
            query.encode("utf-8"),
            hashlib.sha256
        ).hexdigest()
        params["signature"] = sig
        return params

    def _timestamp(self):
        return int(time.time() * 1000)

    def get_server_time(self):
        # quick connectivity check
        try:
            r = self.session.get(f"{BASE_URL}/fapi/v1/time", timeout=10)
            r.raise_for_status()
            return r.json()
        except requests.RequestException as e:
            logger.error(f"Failed to reach testnet: {e}")
            raise

    def place_order(self, symbol, side, order_type, quantity, price=None):
        endpoint = "/fapi/v1/order"
        url = BASE_URL + endpoint

        params = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity,
            "timestamp": self._timestamp(),
        }

        # limit orders need price + timeInForce
        if order_type == "LIMIT":
            if price is None:
                raise ValueError("Price cant be None for LIMIT order")
            params["price"] = price
            params["timeInForce"] = "GTC"  # good till cancelled

        params = self._sign(params)

        logger.debug(f"Sending order request -> {params}")

        try:
            resp = self.session.post(url, params=params, timeout=15)
            resp_json = resp.json()
            logger.debug(f"Raw response <- {resp_json}")

            # binance returns error codes in json even with 400
            if resp.status_code != 200:
                err_msg = resp_json.get("msg", "Unknown API error")
                err_code = resp_json.get("code", -1)
                logger.error(f"API Error {err_code}: {err_msg}")
                raise RuntimeError(f"Binance API error [{err_code}]: {err_msg}")

            logger.info(f"Order placed successfully - ID: {resp_json.get('orderId')}")
            return resp_json

        except requests.exceptions.ConnectionError:
            logger.error("Network error - cant connect to testnet")
            raise RuntimeError("Connection failed. Check your internet / testnet URL.")
        except requests.exceptions.Timeout:
            logger.error("Request timed out")
            raise RuntimeError("Request timed out. Try again.")
        except requests.exceptions.RequestException as e:
            logger.error(f"Unexpected request error: {e}")
            raise
