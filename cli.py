import argparse
from bot.orders import place_market_order, place_limit_order
from bot.validators import *
from bot.logging_config import setup_logging

setup_logging()

def main():
    parser = argparse.ArgumentParser()

    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True)
    parser.add_argument("--quantity", required=True)
    parser.add_argument("--price")

    args = parser.parse_args()

    try:
        validate_side(args.side)
        validate_order_type(args.type)
        validate_quantity(args.quantity)

        print("\n📌 Order Summary:")
        print(vars(args))

        if args.type == "MARKET":
            order = place_market_order(
                args.symbol, args.side, args.quantity
            )

        elif args.type == "LIMIT":
            if not args.price:
                raise ValueError("Price required for LIMIT order")

            order = place_limit_order(
                args.symbol, args.side, args.quantity, args.price
            )

        if order:
            print("\n✅ Success")
            print("Order ID:", order.get("orderId"))
            print("Status:", order.get("status"))
            print("Executed Qty:", order.get("executedQty"))
            print(f"Avg Price: {order.get('avgPrice', 'N/A')}") 
        else:
            print("\n❌ Failed")

    except Exception as e:
        print("\n❌ Error:", e)

if __name__ == "__main__":
    main()