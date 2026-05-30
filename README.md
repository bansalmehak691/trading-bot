# Binance Futures Testnet Trading Bot

## 📌 Features
- Place MARKET and LIMIT orders
- Supports BUY and SELL
- CLI-based input
- Logging of requests and responses
- Error handling (invalid input, API errors)

## ⚙️ Setup

1. Clone repository
2. Install dependencies:
   pip install -r requirements.txt

3. Create `.env` file:
   API_KEY=your_api_key
   API_SECRET=your_secret

## ▶️ Usage

### Market Order
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

### Limit Order
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 77000

## 📂 Logs
- Logs stored in logs/app.log
- Includes:
  - Market order logs
  - Limit order logs
  - Error logs

## 🧪 Sample Output
- Market order placed successfully
- Limit order placed successfully
- Error handled (invalid price example)

## ⚠️ Assumptions
- Binance Futures Testnet account is used
- API keys are valid