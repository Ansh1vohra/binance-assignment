# Binance Futures Testnet Trading Bot (Python)

## Setup
1. Create a Binance Futures account and access [Demo Trading](https://demo.binance.com/en/Futures/BTCUSDT).
2. Generate API credentials in the **API Management** section of the Demo environment.
3. Create a `.env` file in the project root:
   ```text
   BINANCE_API_KEY=your_key
   BINANCE_API_SECRET=your_secret

4. Install dependencies:
pip install -r requirements.txt

## Run Examples

### Market Order
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.002

### Limit Order
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.002 --price 95000

## Logs
All API requests, responses, and errors are logged to:
logs/trading_bot.log

## Assumptions
- USDT-M Futures only
- Testnet environment
- No leverage configuration (default)
