"""Input validation utilities."""

import logging
from typing import Optional

logger = logging.getLogger("trading_bot")


class ValidationError(Exception):
    """Custom exception for validation errors."""
    pass


def validate_symbol(symbol: str) -> str:
    """
    Validate trading symbol.
    
    Args:
        symbol: Trading symbol (e.g., BTCUSDT)
        
    Returns:
        Uppercase symbol
        
    Raises:
        ValidationError: If symbol is invalid
    """
    if not symbol:
        raise ValidationError("Symbol cannot be empty")
    
    symbol = symbol.upper().strip()
    
    if len(symbol) < 4:
        raise ValidationError(f"Symbol '{symbol}' is too short")
    
    if not symbol.endswith("USDT"):
        logger.warning(f"Symbol '{symbol}' does not end with USDT. Proceeding anyway.")
    
    return symbol


def validate_side(side: str) -> str:
    """
    Validate order side.
    
    Args:
        side: Order side (BUY or SELL)
        
    Returns:
        Uppercase side
        
    Raises:
        ValidationError: If side is invalid
    """
    if not side:
        raise ValidationError("Side cannot be empty")
    
    side = side.upper().strip()
    
    if side not in ["BUY", "SELL"]:
        raise ValidationError(f"Side must be 'BUY' or 'SELL', got '{side}'")
    
    return side


def validate_order_type(order_type: str) -> str:
    """
    Validate order type.
    
    Args:
        order_type: Order type (MARKET or LIMIT)
        
    Returns:
        Uppercase order type
        
    Raises:
        ValidationError: If order type is invalid
    """
    if not order_type:
        raise ValidationError("Order type cannot be empty")
    
    order_type = order_type.upper().strip()
    
    if order_type not in ["MARKET", "LIMIT"]:
        raise ValidationError(f"Order type must be 'MARKET' or 'LIMIT', got '{order_type}'")
    
    return order_type


def validate_quantity(quantity: str) -> float:
    """
    Validate order quantity.
    
    Args:
        quantity: Order quantity as string
        
    Returns:
        Quantity as float
        
    Raises:
        ValidationError: If quantity is invalid
    """
    if not quantity:
        raise ValidationError("Quantity cannot be empty")
    
    try:
        qty = float(quantity)
    except ValueError:
        raise ValidationError(f"Quantity must be a number, got '{quantity}'")
    
    if qty <= 0:
        raise ValidationError(f"Quantity must be greater than 0, got {qty}")
    
    return qty


def validate_price(price: Optional[str], order_type: str) -> Optional[float]:
    """
    Validate order price.
    
    Args:
        price: Order price as string (optional)
        order_type: Order type (MARKET or LIMIT)
        
    Returns:
        Price as float if provided, None otherwise
        
    Raises:
        ValidationError: If price is invalid or missing for LIMIT orders
    """
    if order_type == "LIMIT":
        if not price:
            raise ValidationError("Price is required for LIMIT orders")
        
        try:
            price_float = float(price)
        except ValueError:
            raise ValidationError(f"Price must be a number, got '{price}'")
        
        if price_float <= 0:
            raise ValidationError(f"Price must be greater than 0, got {price_float}")
        
        return price_float
    
    # For MARKET orders, price is optional
    if price:
        try:
            return float(price)
        except ValueError:
            logger.warning(f"Invalid price '{price}' provided for MARKET order. Ignoring.")
    
    return None
