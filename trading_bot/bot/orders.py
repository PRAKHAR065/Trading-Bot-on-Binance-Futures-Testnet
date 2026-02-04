"""Order placement logic."""

import logging
from typing import Dict, Optional

from binance.exceptions import BinanceAPIException, BinanceRequestException

from .client import BinanceFuturesClient
from .validators import (
    ValidationError,
    validate_order_type,
    validate_price,
    validate_quantity,
    validate_side,
    validate_symbol
)

logger = logging.getLogger("trading_bot")


class OrderPlacer:
    """Handles order placement with validation and error handling."""
    
    def __init__(self, client: BinanceFuturesClient):
        """
        Initialize order placer.
        
        Args:
            client: Binance Futures client instance
        """
        self.client = client
        logger.info("OrderPlacer initialized")
    
    def validate_and_place_order(
        self,
        symbol: str,
        side: str,
        order_type: str,
        quantity: str,
        price: Optional[str] = None
    ) -> Dict:
        """
        Validate inputs and place an order.
        
        Args:
            symbol: Trading symbol
            side: Order side (BUY or SELL)
            order_type: Order type (MARKET or LIMIT)
            quantity: Order quantity as string
            price: Order price as string (required for LIMIT orders)
            
        Returns:
            Order response dictionary
            
        Raises:
            ValidationError: If validation fails
            BinanceAPIException: If API call fails
            BinanceRequestException: If request fails
        """
        # Validate inputs
        try:
            symbol = validate_symbol(symbol)
            side = validate_side(side)
            order_type = validate_order_type(order_type)
            qty = validate_quantity(quantity)
            price_float = validate_price(price, order_type)
        except ValidationError as e:
            logger.error(f"Validation error: {e}")
            raise
        
        # Log order request summary
        logger.info("=" * 60)
        logger.info("ORDER REQUEST SUMMARY")
        logger.info("=" * 60)
        logger.info(f"Symbol: {symbol}")
        logger.info(f"Side: {side}")
        logger.info(f"Order Type: {order_type}")
        logger.info(f"Quantity: {qty}")
        if price_float:
            logger.info(f"Price: {price_float}")
        logger.info("=" * 60)
        
        # Place order based on type
        try:
            if order_type == "MARKET":
                order_response = self.client.place_market_order(
                    symbol=symbol,
                    side=side,
                    quantity=qty
                )
            else:  # LIMIT
                order_response = self.client.place_limit_order(
                    symbol=symbol,
                    side=side,
                    quantity=qty,
                    price=price_float
                )
            
            # Log order response details
            self._log_order_response(order_response)
            
            return order_response
            
        except BinanceAPIException as e:
            logger.error(f"Binance API error: {e.status_code} - {e.message}")
            raise
        except BinanceRequestException as e:
            logger.error(f"Request error: {e}")
            raise
        except Exception as e:
            logger.error(f"Unexpected error placing order: {e}")
            raise
    
    def _log_order_response(self, response: Dict) -> None:
        """
        Log order response details.
        
        Args:
            response: Order response dictionary from Binance API
        """
        logger.info("=" * 60)
        logger.info("ORDER RESPONSE DETAILS")
        logger.info("=" * 60)
        
        # Extract relevant fields
        order_id = response.get('orderId', 'N/A')
        status = response.get('status', 'N/A')
        executed_qty = response.get('executedQty', '0')
        avg_price = response.get('avgPrice', 'N/A')
        symbol = response.get('symbol', 'N/A')
        side = response.get('side', 'N/A')
        order_type = response.get('type', 'N/A')
        quantity = response.get('origQty', 'N/A')
        price = response.get('price', 'N/A')
        
        logger.info(f"Order ID: {order_id}")
        logger.info(f"Symbol: {symbol}")
        logger.info(f"Side: {side}")
        logger.info(f"Order Type: {order_type}")
        logger.info(f"Status: {status}")
        logger.info(f"Quantity: {quantity}")
        if price != 'N/A':
            logger.info(f"Price: {price}")
        logger.info(f"Executed Quantity: {executed_qty}")
        if avg_price and avg_price != '0' and avg_price != 'N/A':
            logger.info(f"Average Price: {avg_price}")
        
        logger.info("=" * 60)
        
        # Determine success/failure
        if status in ['NEW', 'PARTIALLY_FILLED', 'FILLED']:
            logger.info("✓ Order placed successfully!")
        else:
            logger.warning(f"⚠ Order status: {status}")
