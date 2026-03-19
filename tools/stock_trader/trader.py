#!/usr/bin/env python3
"""
Stock Trading AI Main Controller
Educational purposes only - Use paper trading mode by default
"""

import json
import argparse
import sys
from datetime import datetime
from typing import List, Dict
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent))

try:
    from data_collector import StockDataCollector
    from analyzer import TechnicalAnalyzer, Signal
    from strategy import TradingStrategy
    from risk_manager import RiskManager
    from paper_trader import PaperTrader
except ImportError as e:
    print(f"Import error: {e}")
    print("Please install required packages: uv pip install yfinance pandas pandas-ta numpy")
    sys.exit(1)


class StockTradingAI:
    """Main stock trading AI controller"""
    
    VERSION = "1.0.0"
    
    def __init__(self, config_path: str = None):
        self.config = self._load_config(config_path)
        self.collector = StockDataCollector()
        self.analyzer = TechnicalAnalyzer()
        self.strategy = TradingStrategy()
        self.risk_manager = RiskManager(self.config)
        self.trader = PaperTrader(self.config)
        
        print(f"🤖 Stock Trading AI v{self.VERSION}")
        print("⚠️  PAPER TRADING MODE - No real money at risk")
        print("=" * 60)
    
    def _load_config(self, config_path: str) -> Dict:
        """Load configuration"""
        default_config = {
            "initial_balance": 100000,
            "max_positions": 5,
            "max_position_size": 0.2,  # 20% of portfolio
            "stop_loss_pct": 5,
            "take_profit_pct": 10,
            "risk_per_trade": 0.02,  # 2% risk per trade
            "paper_trading": True,
            "watchlist": ["AAPL", "MSFT", "GOOGL", "AMZN", "NVDA", "TSLA"]
        }
        
        if config_path and Path(config_path).exists():
            with open(config_path, 'r') as f:
                user_config = json.load(f)
                default_config.update(user_config)
        
        return default_config
    
    def scan_market(self, symbols: List[str] = None) -> None:
        """Scan market for trading opportunities"""
        if symbols is None:
            symbols = self.config.get('watchlist', ["AAPL", "MSFT"])
        
        print(f"\n📊 Scanning {len(symbols)} stocks for opportunities...")
        print("-" * 60)
        
        opportunities = []
        
        for symbol in symbols:
            try:
                df = self.collector.get_historical_data(symbol, period="3mo")
                if not df.empty:
                    result = self.analyzer.analyze(symbol, df)
                    
                    if result.signal in [Signal.BUY, Signal.STRONG_BUY]:
                        opportunities.append(result)
                        print(f"\n🟢 {symbol}: {result.signal.value} (Confidence: {result.confidence:.1%})")
                        print(f"   Price: ${result.current_price:.2f}")
                        print(f"   {result.recommendation}")
                    elif result.signal in [Signal.SELL, Signal.STRONG_SELL]:
                        print(f"\n🔴 {symbol}: {result.signal.value}")
                        print(f"   Price: ${result.current_price:.2f}")
            except Exception as e:
                print(f"❌ Error analyzing {symbol}: {e}")
        
        print("\n" + "=" * 60)
        print(f"Found {len(opportunities)} buy opportunities")
        
        if opportunities:
            self._present_opportunities(opportunities)
    
    def _present_opportunities(self, opportunities: List):
        """Present opportunities to user"""
        print("\n💡 Top Opportunities (sorted by confidence):")
        print("-" * 60)
        
        for i, opp in enumerate(opportunities[:5], 1):
            print(f"\n{i}. {opp.symbol}")
            print(f"   Signal: {opp.signal.value}")
            print(f"   Confidence: {opp.confidence:.1%}")
            print(f"   Risk Level: {opp.risk_level}")
            print(f"   → {opp.recommendation}")
    
    def simulate_trade(self, symbol: str, shares: int = None) -> None:
        """Simulate a paper trade"""
        print(f"\n📈 Simulating trade for {symbol}")
        print("-" * 60)
        
        # Get analysis
        df = self.collector.get_historical_data(symbol, period="3mo")
        if df.empty:
            print(f"❌ No data available for {symbol}")
            return
        
        result = self.analyzer.analyze(symbol, df)
        current_price = result.current_price
        
        print(f"Current Price: ${current_price:.2f}")
        print(f"Signal: {result.signal.value}")
        print(f"Recommendation: {result.recommendation}")
        
        # Calculate position size if not specified
        if shares is None:
            shares = self.risk_manager.calculate_position_size(
                current_price, result.indicators
            )
            print(f"\n💰 Calculated Position Size: {shares} shares")
        
        # Execute paper trade
        trade = self.trader.execute_trade(symbol, shares, current_price, result)
        
        if trade:
            print(f"\n✅ Paper Trade Executed:")
            print(f"   Symbol: {trade['symbol']}")
            print(f"   Shares: {trade['shares']}")
            print(f"   Entry: ${trade['entry_price']:.2f}")
            print(f"   Total: ${trade['total_value']:.2f}")
            print(f"   Stop Loss: ${trade['stop_loss']:.2f}")
            print(f"   Take Profit: ${trade['take_profit']:.2f}")
    
    def show_portfolio(self) -> None:
        """Show current portfolio"""
        self.trader.show_portfolio()
    
    def show_history(self) -> None:
        """Show trading history"""
        self.trader.show_history()
    
    def backtest(self, symbol: str, days: int = 30) -> None:
        """Run backtest on strategy"""
        print(f"\n📊 Backtesting {symbol} for last {days} days")
        print("-" * 60)
        
        try:
            period = f"{days}d" if days <= 60 else f"{days//30}mo"
            df = self.collector.get_historical_data(symbol, period=period)
            
            if df.empty:
                print("❌ No data available for backtest")
                return
            
            # Simple backtest logic
            results = self.strategy.backtest(df, self.config)
            
            print(f"\n📈 Backtest Results for {symbol}:")
            print(f"   Total Return: {results['total_return']:.2%}")
            print(f"   Win Rate: {results['win_rate']:.1%}")
            print(f"   Total Trades: {results['total_trades']}")
            print(f"   Profitable Trades: {results['profitable_trades']}")
            print(f"   Average Return per Trade: {results['avg_return']:.2%}")
            
            if results['max_drawdown'] < 0:
                print(f"   Max Drawdown: {results['max_drawdown']:.2%}")
            
        except Exception as e:
            print(f"❌ Backtest error: {e}")
    
    def run_monitor(self, symbols: List[str] = None, interval: int = 60) -> None:
        """Run continuous monitoring mode"""
        if symbols is None:
            symbols = self.config.get('watchlist', ["AAPL"])
        
        print(f"\n📡 Starting monitoring mode for {symbols}")
        print(f"   Update interval: {interval} minutes")
        print("   Press Ctrl+C to stop\n")
        
        try:
            while True:
                import time
                current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                print(f"\n⏰ {current_time}")
                print("-" * 60)
                
                prices = self.collector.get_multiple_prices(symbols)
                for symbol, price in prices.items():
                    df = self.collector.get_historical_data(symbol, period="5d")
                    if not df.empty:
                        result = self.analyzer.analyze(symbol, df)
                        emoji = "🟢" if result.signal in [Signal.BUY, Signal.STRONG_BUY] else \
                                "🔴" if result.signal in [Signal.SELL, Signal.STRONG_SELL] else "🟡"
                        print(f"{emoji} {symbol}: ${price:.2f} | {result.signal.value} | Conf: {result.confidence:.0%}")
                
                print(f"\n   (Sleeping for {interval} minutes...)")
                time.sleep(interval * 60)
                
        except KeyboardInterrupt:
            print("\n\n👋 Monitoring stopped")


def main():
    parser = argparse.ArgumentParser(
        description="Stock Trading AI - Paper Trading System",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s scan --symbols AAPL,MSFT,NVDA
  %(prog)s simulate AAPL --shares 10
  %(prog)s portfolio
  %(prog)s backtest TSLA --days 30
  %(prog)s monitor --interval 5
        """
    )
    
    parser.add_argument(
        "command",
        choices=["scan", "simulate", "portfolio", "history", "backtest", "monitor"],
        help="Command to execute"
    )
    parser.add_argument("symbol", nargs="?", help="Stock symbol (for simulate/backtest)")
    parser.add_argument("--symbols", help="Comma-separated list of symbols")
    parser.add_argument("--shares", type=int, help="Number of shares (for simulate)")
    parser.add_argument("--days", type=int, default=30, help="Days for backtest")
    parser.add_argument("--interval", type=int, default=60, help="Monitoring interval in minutes")
    parser.add_argument("--config", help="Path to config file")
    
    args = parser.parse_args()
    
    # Initialize AI
    ai = StockTradingAI(config_path=args.config)
    
    # Execute command
    if args.command == "scan":
        symbols = args.symbols.split(",") if args.symbols else None
        ai.scan_market(symbols)
    
    elif args.command == "simulate":
        if not args.symbol:
            print("❌ Please specify a symbol: simulate SYMBOL")
            sys.exit(1)
        ai.simulate_trade(args.symbol, args.shares)
    
    elif args.command == "portfolio":
        ai.show_portfolio()
    
    elif args.command == "history":
        ai.show_history()
    
    elif args.command == "backtest":
        if not args.symbol:
            print("❌ Please specify a symbol: backtest SYMBOL")
            sys.exit(1)
        ai.backtest(args.symbol, args.days)
    
    elif args.command == "monitor":
        symbols = args.symbols.split(",") if args.symbols else None
        ai.run_monitor(symbols, args.interval)


if __name__ == "__main__":
    main()
