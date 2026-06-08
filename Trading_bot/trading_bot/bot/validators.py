VALID_SIDES = ["BUY", "SELL"]
VALID_ORDER_TYPES = ["MARKET", "LIMIT"]

# common futures pairs, not exhaustive but covers most cases
KNOWN_SYMBOLS = ["BTCUSDT", "ETHUSDT", "BNBUSDT", "SOLUSDT", "XRPUSDT", "DOGEUSDT"]


def validate_symbol(sym):
    s = sym.upper().strip()
    # must end with USDT for USDT-M futures, basic check
    if not s.endswith("USDT"):
        raise ValueError(f"Symbol '{sym}' looks wrong - should end with USDT (e.g. BTCUSDT)")
    return s


def validate_side(side):
    s = side.upper().strip()
    if s not in VALID_SIDES:
        raise ValueError(f"Side must be BUY or SELL, got: '{side}'")
    return s


def validate_order_type(otype):
    o = otype.upper().strip()
    if o not in VALID_ORDER_TYPES:
        raise ValueError(f"Order type must be MARKET or LIMIT, got: '{otype}'")
    return o


def validate_quantity(qty):
    try:
        q = float(qty)
    except (TypeError, ValueError):
        raise ValueError(f"Quantity must be a number, got: '{qty}'")
    if q <= 0:
        raise ValueError(f"Quantity must be > 0, got: {q}")
    return q


def validate_price(price):
    # price is optional for market orders so can be None
    if price is None:
        return None
    try:
        p = float(price)
    except (TypeError, ValueError):
        raise ValueError(f"Price must be a number, got: '{price}'")
    if p <= 0:
        raise ValueError(f"Price must be > 0, got: {p}")
    return p


def validate_all(symbol, side, order_type, quantity, price=None):
    sym = validate_symbol(symbol)
    sid = validate_side(side)
    ot = validate_order_type(order_type)
    qty = validate_quantity(quantity)
    pr = validate_price(price)

    # for limit orders price is mandatory
    if ot == "LIMIT" and pr is None:
        raise ValueError("Price is required for LIMIT orders")

    return sym, sid, ot, qty, pr
