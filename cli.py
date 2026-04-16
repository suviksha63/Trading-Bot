import logging
from bot.orders import place_order
from bot.validators import validate_order
from bot.logging_config import setup_logger

setup_logger()

def get_input(prompt, allowed=None):
    while True:
        value = input(prompt).strip().upper()
        if not allowed or value in allowed:
            return value
        print(f"❌ Invalid input! Allowed: {allowed}")

def main():
    try:
        print("\n🚀 Welcome to Trading Bot\n")

        symbol = input("Enter Symbol (BTCUSDT): ").upper()

        side = get_input("Enter Side (BUY/SELL): ", ["BUY", "SELL"])

        order_type = get_input("Enter Type (MARKET/LIMIT): ", ["MARKET", "LIMIT"])

        quantity = float(input("Enter Quantity: "))

        price = None
        if order_type == "LIMIT":
            price = float(input("Enter Price: "))

        validate_order(order_type, price, side)

        print("\n📊 Order Summary")
        print("-" * 30)
        print(f"Symbol   : {symbol}")
        print(f"Side     : {side}")
        print(f"Type     : {order_type}")
        print(f"Quantity : {quantity}")
        if price:
            print(f"Price    : {price}")
        print("-" * 30)

        confirm = get_input("Confirm order? (YES/NO): ", ["YES", "NO"])

        if confirm != "YES":
            print("❌ Order Cancelled")
            return

        print("\n⏳ Placing order...")

        order = place_order(symbol, side, order_type, quantity, price)

        logging.info(f"Order Success: {order}")

        print("\n✅ Order Placed Successfully!")
        print("-" * 30)
        print(f"Order ID     : {order['orderId']}")
        print(f"Status       : {order['status']}")
        print(f"Executed Qty : {order['executedQty']}")
        print("-" * 30)

    except Exception as e:
        logging.error(str(e))
        print("\n❌ Error:", str(e))


if __name__ == "__main__":
    main()