"""CLI entry point for the trading bot."""

import argparse
import os
import sys
from pathlib import Path
from typing import Optional, Tuple

# Add parent directory to path to allow imports
current_dir = Path(__file__).parent
if str(current_dir) not in sys.path:
    sys.path.insert(0, str(current_dir))

from bot.client import BinanceFuturesClient
from bot.logging_config import setup_logging
from bot.orders import OrderPlacer
from bot.validators import ValidationError

logger = None


def get_api_credentials() -> Tuple[str, str]:
    """
    Get API credentials from environment variables or prompt user.
    
    Returns:
        Tuple of (api_key, api_secret)
    """
    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")
    
    if not api_key or not api_secret:
        print("\n" + "=" * 60)
        print("Binance Futures Testnet API Credentials Required")
        print("=" * 60)
        print("You can set environment variables:")
        print("  - BINANCE_API_KEY")
        print("  - BINANCE_API_SECRET")
        print("\nOr enter them now:")
        print("=" * 60)
        
        if not api_key:
            api_key = input("Enter your Binance Futures Testnet API Key: ").strip()
        if not api_secret:
            api_secret = input("Enter your Binance Futures Testnet API Secret: ").strip()
    
    if not api_key or not api_secret:
        print("\n❌ Error: API credentials are required!")
        sys.exit(1)
    
    return api_key, api_secret


def main():
    """Main CLI entry point."""
    global logger
    
    # Set up logging
    logger = setup_logging()
    
    # Parse command line arguments
    parser = argparse.ArgumentParser(
        description="Trading Bot for Binance Futures Testnet",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Place a MARKET BUY order
  python cli.py BTCUSDT BUY MARKET 0.001

  # Place a LIMIT SELL order
  python cli.py BTCUSDT SELL LIMIT 0.001 --price 50000

  # Using environment variables for API credentials
  $env:BINANCE_API_KEY="your_key"
  $env:BINANCE_API_SECRET="your_secret"
  python cli.py ETHUSDT BUY MARKET 0.01
        """
    )
    
    parser.add_argument(
        "symbol",
        type=str,
        help="Trading symbol (e.g., BTCUSDT, ETHUSDT)"
    )
    
    parser.add_argument(
        "side",
        type=str,
        choices=["BUY", "SELL", "buy", "sell"],
        help="Order side: BUY or SELL"
    )
    
    parser.add_argument(
        "order_type",
        type=str,
        choices=["MARKET", "LIMIT", "market", "limit"],
        help="Order type: MARKET or LIMIT"
    )
    
    parser.add_argument(
        "quantity",
        type=str,
        help="Order quantity (e.g., 0.001)"
    )
    
    parser.add_argument(
        "--price",
        type=str,
        help="Order price (required for LIMIT orders)"
    )
    
    args = parser.parse_args()
    
    try:
        # Get API credentials
        api_key, api_secret = get_api_credentials()
        
        # Initialize client
        logger.info("Initializing Binance Futures Testnet client...")
        client = BinanceFuturesClient(api_key, api_secret)
        
        # Initialize order placer
        order_placer = OrderPlacer(client)
        
        # Place order
        print("\n" + "=" * 60)
        print("Placing Order...")
        print("=" * 60 + "\n")
        
        order_response = order_placer.validate_and_place_order(
            symbol=args.symbol,
            side=args.side,
            order_type=args.order_type,
            quantity=args.quantity,
            price=args.price
        )
        
        # Print summary to console
        print("\n" + "=" * 60)
        print("ORDER SUMMARY")
        print("=" * 60)
        print(f"Order ID: {order_response.get('orderId', 'N/A')}")
        print(f"Status: {order_response.get('status', 'N/A')}")
        print(f"Symbol: {order_response.get('symbol', 'N/A')}")
        print(f"Side: {order_response.get('side', 'N/A')}")
        print(f"Type: {order_response.get('type', 'N/A')}")
        print(f"Quantity: {order_response.get('origQty', 'N/A')}")
        
        if order_response.get('price'):
            print(f"Price: {order_response.get('price', 'N/A')}")
        
        print(f"Executed Quantity: {order_response.get('executedQty', '0')}")
        
        avg_price = order_response.get('avgPrice')
        if avg_price and avg_price != '0':
            print(f"Average Price: {avg_price}")
        
        print("=" * 60)
        
        status = order_response.get('status', '')
        if status in ['NEW', 'PARTIALLY_FILLED', 'FILLED']:
            print("\n✓ Order placed successfully!")
        else:
            print(f"\n⚠ Order status: {status}")
        
        print(f"\nCheck the log file for detailed information.\n")
        
    except ValidationError as e:
        logger.error(f"Validation error: {e}")
        print(f"\n❌ Validation Error: {e}\n")
        sys.exit(1)
    except Exception as e:
        logger.error(f"Error: {e}", exc_info=True)
        print(f"\n❌ Error: {e}\n")
        print("Check the log file for detailed error information.\n")
        sys.exit(1)


if __name__ == "__main__":
    main()
