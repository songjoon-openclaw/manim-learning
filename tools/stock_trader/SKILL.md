---
name: stock-trader
description: Educational stock trading AI with paper trading support. Use when analyzing stocks, simulating trades, backtesting strategies, or tracking portfolios. NOT for real trading or investment advice.
---

# Stock Trader

## Description

An educational stock trading AI system with paper trading support. Uses technical analysis to identify trading opportunities and simulate trades without real money.

**⚠️ IMPORTANT: This is for educational purposes only. Paper trading mode is enabled by default.**

**Use when:**
- Analyzing stock data and technical indicators
- Simulating trades for learning purposes
- Backtesting trading strategies
- Tracking a virtual portfolio
- Scanning for trading opportunities

**Don't use when:**
- Making real investment decisions → Consult financial advisors
- Executing actual trades → Use real brokerage platforms
- Needing guaranteed returns → Markets are unpredictable

## Setup

```bash
cd tools/stock_trader
chmod +x trader_wrapper.sh
./trader_wrapper.sh --help
```

**Requirements:**
- Python 3.8+
- yfinance, pandas, numpy packages (auto-installed)
- Internet connection for market data

## Usage

### Scan for Opportunities

```bash
./trader_wrapper.sh scan --symbols AAPL,MSFT,NVDA
```

### Simulate Trade

```bash
./trader_wrapper.sh simulate AAPL --shares 10
```

### Show Portfolio

```bash
./trader_wrapper.sh portfolio
```

### Backtest Strategy

```bash
./trader_wrapper.sh backtest TSLA --days 30
```

### Monitor Mode

```bash
./trader_wrapper.sh monitor --interval 5
```

## Examples

### Example 1: Scan tech stocks for opportunities

```bash
./trader_wrapper.sh scan --symbols AAPL,MSFT,GOOGL,NVDA,TSLA
```

**Output:**
```
Scanning 5 symbols...
AAPL: RSI=45.2, MACD=Bullish, Signal=BUY
NVDA: RSI=72.5, MACD=Bullish, Signal=HOLD (Overbought)
```

### Example 2: Simulate a trade

```bash
./trader_wrapper.sh simulate MSFT --shares 5
```

**Output:**
```
Simulated Trade: BUY 5 MSFT @ $412.50
Total: $2,062.50
Strategy: RSI + MACD confirmation
```

### Example 3: Backtest a strategy

```bash
./trader_wrapper.sh backtest AAPL --days 90 --strategy rsi_macd
```

**Output:**
```
Backtest Results (90 days):
Total Return: +12.4%
Win Rate: 58%
Max Drawdown: -3.2%
Trades: 23
```

## Notes

- Paper trading only - no real money is used
- Data from Yahoo Finance (delayed 15-20 min)
- Strategies include: RSI, MACD, Bollinger Bands, Moving Averages
- Risk management: stop-loss and take-profit enabled by default
- Configuration in `config.json`: initial balance, watchlist, risk parameters
- Backtesting shows historical performance, not future results

## Related

- yfinance documentation: https://pypi.org/project/yfinance/
- Technical analysis concepts: RSI, MACD, Bollinger Bands
- Paper trading vs live trading differences
- Portfolio management principles
