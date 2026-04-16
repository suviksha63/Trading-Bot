import random

def place_order(symbol, side, order_type, quantity, price=None):

    order = {
        "orderId": random.randint(10000, 99999),
        "symbol": symbol,
        "side": side,
        "type": order_type,
        "status": "FILLED",
        "executedQty": quantity,
        "price": price if price else "MARKET"
    }

    return order