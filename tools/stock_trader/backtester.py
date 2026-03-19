#!/usr/bin/env python3
"""
Fast Backtesting System for Stock Trading
Simulates 1 year of trading with historical data
"""

import yfinance as yf
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from typing import Dict, List, Tuple
import warnings
warnings.filterwarnings('ignore')


class FastBacktester:
    """Fast vectorized backtesting engine"""
    
    def __init__(self, initial_capital: float = 100000.0):
        self.initial_capital = initial_capital
        self.cash = initial_capital
        self.positions = {}  # symbol: {'shares': int, 'entry_price': float}
        self.trade_history = []
        self.portfolio_values = []  # Daily tracking
        
    def download_data(self, symbols: List[str], period: str = "1y") -> Dict[str, pd.DataFrame]:
        """Download data for multiple symbols efficiently"""
        print(f"📥 Downloading data for {len(symbols)} symbols...")
        
        # Download all at once
        data = yf.download(
            symbols,
            period=period,
            interval="1d",
            group_by='ticker',
            auto_adjust=True,
            prepost=False
        )
        
        # Organize by symbol
        result = {}
        if len(symbols) == 1:
            result[symbols[0]] = data
        else:
            for symbol in symbols:
                if symbol in data.columns.get_level_values(0):
                    result[symbol] = data[symbol].dropna()
        
        return result
    
    def calculate_signals(self, df: pd.DataFrame) -> pd.DataFrame:
        """Calculate technical signals for all days"""
        df = df.copy()
        
        # Moving Averages
        df['SMA_20'] = df['Close'].rolling(window=20).mean()
        df['SMA_50'] = df['Close'].rolling(window=50).mean()
        
        # RSI
        delta = df['Close'].diff()
        gain = (delta.where(delta > 0, 0)).rolling(window=14).mean()
        loss = (-delta.where(delta < 0, 0)).rolling(window=14).mean()
        rs = gain / loss
        df['RSI'] = 100 - (100 / (1 + rs))
        
        # MACD
        ema_12 = df['Close'].ewm(span=12, adjust=False).mean()
        ema_26 = df['Close'].ewm(span=26, adjust=False).mean()
        df['MACD'] = ema_12 - ema_26
        df['MACD_Signal'] = df['MACD'].ewm(span=9, adjust=False).mean()
        
        # Bollinger Bands
        sma_20 = df['SMA_20']
        std_20 = df['Close'].rolling(window=20).std()
        df['BB_Upper'] = sma_20 + (std_20 * 2)
        df['BB_Lower'] = sma_20 - (std_20 * 2)
        
        # Signals (vectorized)
        df['Signal'] = 'HOLD'
        
        # Buy signals
        buy_condition = (
            (df['RSI'] < 35) |
            ((df['SMA_20'] > df['SMA_50']) & (df['SMA_20'].shift(1) <= df['SMA_50'].shift(1)))  # Golden cross
        )
        df.loc[buy_condition, 'Signal'] = 'BUY'
        
        # Sell signals
        sell_condition = (
            (df['RSI'] > 70) |
            ((df['Close'] > df['BB_Upper']) & (df['Close'].shift(1) <= df['BB_Upper'].shift(1)))
        )
        df.loc[sell_condition, 'Signal'] = 'SELL'
        
        return df
    
    def run_backtest(self, symbols: List[str], period: str = "1y") -> Dict:
        """Run backtest simulation"""
        print(f"\n📊 Running Backtest: {len(symbols)} stocks, {period} period")
        print("=" * 80)
        
        # Download data
        data = self.download_data(symbols, period)
        
        # Get date range
        all_dates = None
        for symbol, df in data.items():
            if df is not None and not df.empty:
                all_dates = df.index
                break
        
        if all_dates is None:
            return {"error": "No data downloaded"}
        
        # Calculate signals for all symbols
        signals_data = {}
        for symbol, df in data.items():
            if df is not None and len(df) > 50:
                signals_data[symbol] = self.calculate_signals(df)
        
        # Simulate day by day
        total_days = len(all_dates)
        print(f"📅 Simulating {total_days} trading days...")
        
        for i, date in enumerate(all_dates):
            # Daily processing
            self._process_day(date, signals_data, i)
            
            # Progress
            if i % 50 == 0:
                print(f"   Day {i}/{total_days} - Portfolio: ${self._get_portfolio_value(signals_data, date):,.2f}")
        
        return self._calculate_performance(all_dates)
    
    def _process_day(self, date, signals_data, day_idx):
        """Process a single trading day"""
        # Check each position for sell signals
        for symbol in list(self.positions.keys()):
            if symbol in signals_data and date in signals_data[symbol].index:
                signal_row = signals_data[symbol].loc[date]
                current_price = signal_row['Close']
                position = self.positions[symbol]
                
                # Check stop loss / take profit
                entry_price = position['entry_price']
                pnl_pct = (current_price - entry_price) / entry_price
                
                # Sell conditions
                if pnl_pct <= -0.05 or pnl_pct >= 0.10 or signal_row['Signal'] == 'SELL':
                    self._sell_position(symbol, current_price, date, pnl_pct)
        
        # Check for buy signals
        for symbol, df in signals_data.items():
            if date in df.index:
                signal_row = df.loc[date]
                price = signal_row['Close']
                
                # Buy condition
                if signal_row['Signal'] == 'BUY' and symbol not in self.positions:
                    if self.cash >= 5000:  # Min $5k per trade
                        shares = int(10000 / price)  # ~$10k per position
                        if shares > 0:
                            self._buy_position(symbol, shares, price, date)
        
        # Track portfolio value
        portfolio_value = self._get_portfolio_value(signals_data, date)
        self.portfolio_values.append({
            'date': date,
            'cash': self.cash,
            'positions': len(self.positions),
            'total_value': portfolio_value
        })
    
    def _buy_position(self, symbol: str, shares: int, price: float, date):
        """Buy a position"""
        cost = shares * price
        self.cash -= cost
        self.positions[symbol] = {
            'shares': shares,
            'entry_price': price,
            'entry_date': date
        }
        self.trade_history.append({
            'date': date,
            'action': 'BUY',
            'symbol': symbol,
            'shares': shares,
            'price': price,
            'value': cost
        })
    
    def _sell_position(self, symbol: str, price: float, date, pnl_pct: float):
        """Sell a position"""
        position = self.positions[symbol]
        value = position['shares'] * price
        cost_basis = position['shares'] * position['entry_price']
        pnl = value - cost_basis
        
        self.cash += value
        del self.positions[symbol]
        
        self.trade_history.append({
            'date': date,
            'action': 'SELL',
            'symbol': symbol,
            'shares': position['shares'],
            'price': price,
            'value': value,
            'pnl': pnl,
            'pnl_pct': pnl_pct
        })
    
    def _get_portfolio_value(self, signals_data, date):
        """Calculate total portfolio value"""
        total = self.cash
        for symbol, position in self.positions.items():
            if symbol in signals_data and date in signals_data[symbol].index:
                price = signals_data[symbol].loc[date]['Close']
                total += position['shares'] * price
        return total
    
    def _calculate_performance(self, dates) -> Dict:
        """Calculate final performance metrics"""
        if not self.portfolio_values:
            return {"error": "No trades executed"}
        
        final_value = self.portfolio_values[-1]['total_value']
        initial = self.initial_capital
        
        total_return = (final_value / initial - 1) * 100
        
        # Calculate max drawdown
        peak = initial
        max_dd = 0
        for pv in self.portfolio_values:
            if pv['total_value'] > peak:
                peak = pv['total_value']
            dd = (peak - pv['total_value']) / peak
            if dd > max_dd:
                max_dd = dd
        
        # Win rate
        closed_trades = [t for t in self.trade_history if t['action'] == 'SELL']
        wins = len([t for t in closed_trades if t.get('pnl', 0) > 0])
        win_rate = (wins / len(closed_trades) * 100) if closed_trades else 0
        
        # Calculate daily returns for Sharpe ratio
        values = [pv['total_value'] for pv in self.portfolio_values]
        returns = [(values[i] / values[i-1] - 1) for i in range(1, len(values))]
        
        sharpe_ratio = 0
        if returns:
            avg_return = np.mean(returns)
            std_return = np.std(returns)
            if std_return > 0:
                sharpe_ratio = (avg_return / std_return) * np.sqrt(252)  # Annualized
        
        return {
            'initial_capital': initial,
            'final_value': final_value,
            'total_return_pct': total_return,
            'total_trades': len(closed_trades),
            'win_rate': win_rate,
            'max_drawdown_pct': max_dd * 100,
            'sharpe_ratio': sharpe_ratio,
            'peak_value': peak,
            'open_positions': len(self.positions),
            'trade_history': self.trade_history[-10:],  # Last 10
            'portfolio_values': self.portfolio_values
        }


def main():
    """Run backtest example"""
    print("=" * 80)
    print("🤖 FAST STOCK TRADING BACKTEST")
    print("=" * 80)
    
    # Test symbols
    symbols = ['AAPL', 'MSFT', 'GOOGL', 'AMZN', 'TSLA', 'NVDA', 'META']
    
    backtest = FastBacktester(initial_capital=100000.0)
    results = backtest.run_backtest(symbols, period="1y")
    
    if 'error' in results:
        print(f"❌ Error: {results['error']}")
        return
    
    print("\n" + "=" * 80)
    print("📊 BACKTEST RESULTS")
    print("=" * 80)
    print(f"\n💰 Initial Capital:  ${results['initial_capital']:,.2f}")
    print(f"💎 Final Value:      ${results['final_value']:,.2f}")
    print(f"📈 Total Return:     {results['total_return_pct']:+.2f}%")
    print(f"📉 Max Drawdown:     {results['max_drawdown_pct']:.2f}%")
    print(f"📊 Sharpe Ratio:     {results['sharpe_ratio']:.2f}")
    print(f"🎯 Win Rate:         {results['win_rate']:.1f}%")
    print(f"🔢 Total Trades:     {results['total_trades']}")
    print(f"📂 Open Positions:   {results['open_positions']}")
    
    print(f"\n📈 Recent Trade History:")
    print("-" * 80)
    for trade in results['trade_history']:
        if trade['action'] == 'SELL':
            pnl_str = f"P&L: ${trade.get('pnl', 0):+.2f} ({trade.get('pnl_pct', 0)*100:+.1f}%)"
            print(f"   {trade['date'].strftime('%Y-%m-%d')} SELL {trade['symbol']:5s} @ ${trade['price']:.2f} - {pnl_str}")
        else:
            print(f"   {trade['date'].strftime('%Y-%m-%d')} BUY  {trade['symbol']:5s} @ ${trade['price']:.2f}")
    
    print("\n" + "=" * 80)


if __name__ == "__main__":
    main()
