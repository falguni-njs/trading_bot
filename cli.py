import argparse
from bot.orders import OrderService
from bot.logging_config import setup_logger

def main():
    parser = argparse.ArgumentParser(description="Binance Futures Trading Bot")
    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True, choices=["BUY", "SELL"])
    parser.add_argument("--type", required=True, choices=["MARKET", "LIMIT"])
    parser.add_argument("--quantity", required=True, type=float)
    parser.add_argument("--price", type=float)
    args = parser.parse_args()

    log_file = "logs/market_order.log" if args.type == "MARKET" else "logs/limit_order.log"
    logger = setup_logger("trading_bot", log_file)

    service = OrderService(logger)

    try:
        print("Order Summary:", vars(args))
        response = service.create_order(
            symbol=args.symbol,
            side=args.side,
            order_type=args.type,
            quantity=args.quantity,
            price=args.price
        )
        print("Order Placed Successfully")
        print(response)
    except Exception as e:
        logger.error(str(e))
        print("Order Failed:", e)

if __name__ == "__main__":
    main()
