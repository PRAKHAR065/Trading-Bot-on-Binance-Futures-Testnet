"""Binance Futures Testnet API client wrapper."""

import logging
from typing import Dict, Optional

from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceRequestException

logger = logging.getLogger("trading_bot")


class BinanceFuturesClient:
    """Wrapper for Binance Futures Testnet API client."""
    
    TESTNET_BASE_URL = "https://testnet.binancefuture.com"
    
    def __init__(self, api_key: str, api_secret: str):
        """
        Initialize Binance Futures Testnet client.
        
        Args:
            api_key: Binance API key
            api_secret: Binance API secret
        """
        self.api_key = api_key
        self.api_secret = api_secret
        
        try:
            self.client = Client(
                api_key=api_key,
                api_secret=api_secret,
                testnet=True  # Use testnet
            )
            logger.info("Binance Futures Testnet client initialized successfully")
        except Exception as e:
            logger.error(f"Failed to initialize Binance client: {e}")
            raise
    
    def get_account_info(self) -> Dict:
        """
        Get account information.
        
        Returns:
            Account information dictionary
            
        Raises:
            BinanceAPIException: If API call fails
            BinanceRequestException: If request fails
        """
        try:
            logger.info("Fetching account information...")
            account_info = self.client.futures_account()
            logger.info("Account information retrieved successfully")
            return account_info
        except BinanceAPIException as e:
            logger.error(f"Binance API error while fetching account info: {e}")
            raise
        except BinanceRequestException as e:
            logger.error(f"Request error while fetching account info: {e}")
            raise
    
    def get_symbol_info(self, symbol: str) -> Optional[Dict]:
        """
        Get symbol information including price filters.
        
        Args:
            symbol: Trading symbol
            
        Returns:
            Symbol information dictionary or None if not found
        """
        try:
            logger.info(f"Fetching symbol information for {symbol}...")
            exchange_info = self.client.futures_exchange_info()
            
            for s in exchange_info['symbols']:
                if s['symbol'] == symbol:
                    logger.info(f"Symbol information retrieved for {symbol}")
                    return s
            
            logger.warning(f"Symbol {symbol} not found in exchange info")
            return None
        except Exception as e:
            logger.error(f"Error fetching symbol info: {e}")
            return None
    
    def place_market_order(
        self,
        symbol: str,
        side: str,
        quantity: float
    ) -> Dict:
        """
        Place a market order.
        
        Args:
            symbol: Trading symbol
            side: Order side (BUY or SELL)
            quantity: Order quantity
            
        Returns:
            Order response dictionary
            
        Raises:
            BinanceAPIException: If API call fails
            BinanceRequestException: If request fails
        """
        try:
            logger.info(f"Placing MARKET {side} order: {symbol}, quantity: {quantity}")
            
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type=Client.FUTURE_ORDER_TYPE_MARKET,
                quantity=quantity
            )
            
            logger.info(f"Market order placed successfully. Order ID: {order.get('orderId')}")
            return order
            
        except BinanceAPIException as e:
            logger.error(f"Binance API error placing market order: {e}")
            raise
        except BinanceRequestException as e:
            logger.error(f"Request error placing market order: {e}")
            raise
    
    def place_limit_order(
        self,
        symbol: str,
        side: str,
        quantity: float,
        price: float,
        time_in_force: str = "GTC"
    ) -> Dict:
        """
        Place a limit order.
        
        Args:
            symbol: Trading symbol
            side: Order side (BUY or SELL)
            quantity: Order quantity
            price: Order price
            time_in_force: Time in force (default: GTC - Good Till Cancel)
            
        Returns:
            Order response dictionary
            
        Raises:
            BinanceAPIException: If API call fails
            BinanceRequestException: If request fails
        """
        try:
            logger.info(f"Placing LIMIT {side} order: {symbol}, quantity: {quantity}, price: {price}")
            
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type=Client.FUTURE_ORDER_TYPE_LIMIT,
                quantity=quantity,
                price=price,
                timeInForce=time_in_force
            )
            
            logger.info(f"Limit order placed successfully. Order ID: {order.get('orderId')}")
            return order
            
        except BinanceAPIException as e:
            logger.error(f"Binance API error placing limit order: {e}")
            raise
        except BinanceRequestException as e:
            logger.error(f"Request error placing limit order: {e}")
            raise
