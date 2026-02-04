# Trading Bot for Binance Futures Testnet

A Python application that places orders on Binance Futures Testnet (USDT-M) with proper logging, error handling, and a clean CLI interface.

## Features

- ✅ Place **MARKET** and **LIMIT** orders on Binance Futures Testnet
- ✅ Support for both **BUY** and **SELL** orders
- ✅ Command-line interface with argument parsing
- ✅ Comprehensive input validation
- ✅ Structured logging to file and console
- ✅ Robust error handling for API errors and network failures
- ✅ Clean, modular code structure

## Prerequisites

1. **Python 3.8+** installed on your system
2. **Binance Futures Testnet Account**:
   - Register at [Binance Futures Testnet](https://testnet.binancefuture.com/)
   - Generate API credentials (API Key and Secret)
   - Ensure your testnet account is activated

## Setup

### 1. Clone or Download the Project

```bash
cd "Trading Bot on Binance Futures Testnet"
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Set Up API Credentials

You can provide API credentials in two ways:

**Option A: Environment Variables (Recommended)**

**Windows (PowerShell):**
```powershell
$env:BINANCE_API_KEY="your_api_key_here"
$env:BINANCE_API_SECRET="your_api_secret_here"
```

**Windows (CMD):**
```cmd
set BINANCE_API_KEY=your_api_key_here
set BINANCE_API_SECRET=your_api_secret_here
```

**Linux/Mac:**
```bash
export BINANCE_API_KEY="your_api_key_here"
export BINANCE_API_SECRET="your_api_secret_here"
```

**Option B: Enter When Prompted**

If environment variables are not set, the application will prompt you to enter credentials when you run it.

## Usage

### Running the Application

Navigate to the `trading_bot` directory:

```bash
cd trading_bot
```

### Basic Syntax

```bash
python cli.py <SYMBOL> <SIDE> <ORDER_TYPE> <QUANTITY> [--price PRICE]
```

**Alternatively**, you can run from the root directory:

```bash
python trading_bot/cli.py <SYMBOL> <SIDE> <ORDER_TYPE> <QUANTITY> [--price PRICE]
```

### Arguments

- `SYMBOL`: Trading symbol (e.g., `BTCUSDT`, `ETHUSDT`)
- `SIDE`: Order side - `BUY` or `SELL`
- `ORDER_TYPE`: Order type - `MARKET` or `LIMIT`
- `QUANTITY`: Order quantity (e.g., `0.001`)
- `--price PRICE`: Order price (required for LIMIT orders)

### Examples

#### 1. Place a MARKET BUY Order

```bash
python cli.py BTCUSDT BUY MARKET 0.001
```

#### 2. Place a LIMIT SELL Order

```bash
python cli.py BTCUSDT SELL LIMIT 0.001 --price 50000
```

#### 3. Place a MARKET SELL Order

```bash
python cli.py ETHUSDT SELL MARKET 0.01
```

#### 4. Place a LIMIT BUY Order

```bash
python cli.py ETHUSDT BUY LIMIT 0.01 --price 3000
```

### Output

The application will display:
- Order request summary
- Order response details (Order ID, Status, Executed Quantity, Average Price)
- Success/failure message
- Detailed logs are saved to `logs/trading_bot_YYYYMMDD_HHMMSS.log`

## Project Structure

```
trading_bot/
├── bot/
│   ├── __init__.py
│   ├── client.py          # Binance API client wrapper
│   ├── orders.py          # Order placement logic
│   ├── validators.py      # Input validation
│   └── logging_config.py  # Logging configuration
├── cli.py                  # CLI entry point
├── README.md
└── requirements.txt
```

## Logging

All API requests, responses, and errors are logged to:
- **Console**: Real-time output
- **Log File**: `logs/trading_bot_YYYYMMDD_HHMMSS.log`

Log files include:
- Timestamped entries
- API request details
- API response details
- Error messages with stack traces
- Order summaries

## Error Handling

The application handles various error scenarios:

1. **Validation Errors**: Invalid input (symbol, side, order type, quantity, price)
2. **API Errors**: Binance API errors (invalid credentials, insufficient balance, etc.)
3. **Network Errors**: Connection failures, timeouts
4. **Unexpected Errors**: Caught and logged with full stack traces

## Assumptions

1. **Testnet Environment**: The bot is configured to use Binance Futures Testnet only
2. **USDT-M Contracts**: All orders are placed on USDT-Margined futures contracts
3. **Time in Force**: LIMIT orders use "GTC" (Good Till Cancel) by default
4. **Symbol Format**: Symbols should be in uppercase (e.g., BTCUSDT), but the application will convert them automatically
5. **Quantity Precision**: Users should provide quantities that match the symbol's precision requirements (the API will reject invalid quantities)

## Testing

### Test with MARKET Order

```bash
python cli.py BTCUSDT BUY MARKET 0.001
```

### Test with LIMIT Order

```bash
python cli.py BTCUSDT SELL LIMIT 0.001 --price 50000
```

**Note**: Use realistic prices for LIMIT orders. For testnet, check current prices or use prices that are likely to execute.

## Troubleshooting

### Common Issues

1. **"API credentials are required"**
   - Ensure you've set environment variables or entered credentials when prompted

2. **"Validation Error: Price is required for LIMIT orders"**
   - Add `--price` argument when placing LIMIT orders

3. **"Binance API error: -1021"**
   - This usually indicates a timestamp issue. Check your system clock.

4. **"Insufficient balance"**
   - Ensure your testnet account has sufficient testnet USDT

5. **"Invalid symbol"**
   - Verify the symbol exists on Binance Futures Testnet and is in the correct format (e.g., BTCUSDT)

## Log Files

Sample log files are included in the `logs/` directory:
- `trading_bot_*.log`: Contains detailed logs of all operations

## Dependencies

- `python-binance==1.0.19`: Official Binance API Python library

## License

This project is created for evaluation purposes.

## Contact

For questions or issues, please refer to the task submission guidelines.
