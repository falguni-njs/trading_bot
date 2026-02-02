from bot.validators import *
from bot.client import BinanceFuturesClient

class OrderService:
    def __init__(self, logger):
        self.client = BinanceFuturesClient()
        self.logger = logger

    def create_order(self, symbol, side, order_type, quantity, price=None):
        validate_side(side)
        validate_order_type(order_type)
        validate_quantity(quantity)
        validate_price(price, order_type)

        payload = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity
        }

        if order_type == "LIMIT":
            payload["price"] = price
            payload["timeInForce"] = "GTC"

        self.logger.info(f"Request: {payload}")
        response = self.client.place_order(**payload)
        self.logger.info(f"Response: {response}")
        return response
