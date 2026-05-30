from bot.client import get_client
import logging

client = get_client()

def place_market_order(symbol, side, quantity):
    try:
        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="MARKET",
            quantity=quantity
        )
        logging.info(f"Market Order: {order}")
        return order
    except Exception as e:
        logging.error(f"Market Order Error: {e}")
        return None


def place_limit_order(symbol, side, quantity, price):
    try:
        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="LIMIT",
            quantity=quantity,
            price=price,
            timeInForce="GTC"
        )
        logging.info(f"Limit Order: {order}")
        return order
    except Exception as e:
        logging.error(f"Limit Order Error: {e}")
        print(f"Error: {e}")   # ✅ Properly indented
        return None