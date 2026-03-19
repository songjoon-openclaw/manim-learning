#!/usr/bin/env python3
"""Risk Management Module"""

import pandas as pd
from typing import Dict


class RiskManager:
    """Manages trading risk"""
    
    def __init__(self, config: Dict):
        self.config = config
        self.max_position_size = config.get('max_position_size', 0.2)
        self.stop_loss_pct = config.get('stop_loss_pct', 5)
        self.take_profit_pct = config.get('take_profit_pct', 10)
        self.risk_per_trade = config.get('risk_per_trade', 0.02)
    
    def calculate_position_size(self, price: float, indicators: Dict) -> int:
        """Calculate position size based on risk"""
        initial_balance = self.config.get('initial_balance', 100000)
        max_position_value = initial_balance * self.max_position_size
        
        # Adjust for volatility
        atr_pct = indicators.get('atr_pct', 2)
        volatility_factor = max(0.5, 1 - (atr_pct / 10))
        
        position_value = max_position_value * volatility_factor
        shares = int(position_value / price)
        
        return max(1, shares)
    
    def calculate_stop_loss(self, entry_price: float, direction: str = "long") -> float:
        """Calculate stop loss price"""
        if direction == "long":
            return entry_price * (1 - self.stop_loss_pct / 100)
        return entry_price * (1 + self.stop_loss_pct / 100)
    
    def calculate_take_profit(self, entry_price: float, direction: str = "long") -> float:
        """Calculate take profit price"""
        if direction == "long":
            return entry_price * (1 + self.take_profit_pct / 100)
        return entry_price * (1 - self.take_profit_pct / 100)


class PaperTrader:
    """Paper trading simulator"""
    
    def __init__(self, config: Dict):
        self.config = config
        self.balance = config.get('initial_balance', 100000)
        self.positions = {}
        self.history = []
        self.trade_count = 0
    
    def execute_trade(self, symbol: str, shares: int, price: float, analysis):
        """Execute paper trade"""
        from risk_manager import RiskManager
        
        risk_manager = RiskManager(self.config)
        
        total_value = shares * price
        
        if total_value > self.balance:
            print(f"❌ Insufficient funds: need ${total_value:.2f}, have ${self.balance:.2f}")
            return None
        
        stop_loss = risk_manager.calculate_stop_loss(price, "long")
        take_profit = risk_manager.calculate_take_profit(price, "long")
        
        trade = {
            'id': self.trade_count + 1,
            'symbol': symbol,
            'shares': shares,
            'entry_price': price,
            'total_value': total_value,
            'stop_loss': stop_loss,
            'take_profit': take_profit,
            'timestamp': pd.Timestamp.now(),
            'signal': analysis.signal.value,
            'confidence': analysis.confidence
        }
        
        self.balance -= total_value
        self.positions[symbol] = trade
        self.history.append(trade)
        self.trade_count += 1
        
        return trade
    
    def show_portfolio(self):
        """Display current portfolio"""
        print("\n💼 Portfolio")
        print("=" * 60)
        print(f"Cash: ${self.balance:.2f}")
        print(f"Positions: {len(self.positions)}")
        print(f"Total Trades: {self.trade_count}")
        
        if self.positions:
            print("\n📈 Open Positions:")
            for symbol, trade in self.positions.items():
                print(f"  {symbol}: {trade['shares']} shares @ ${trade['entry_price']:.2f}")
        else:
            print("\nNo open positions")
    
    def show_history(self):
        """Display trade history"""
        print("\n📊 Trade History")
        print("=" * 60)
        
        if not self.history:
            print("No trades yet")
            return
        
        for trade in self.history[-10:]:  # Last 10 trades
            print(f"\n  #{trade['id']} {trade['symbol']}")
            print(f"     Shares: {trade['shares']} @ ${trade['entry_price']:.2f}")
            print(f"     Stop: ${trade['stop_loss']:.2f} | Target: ${trade['take_profit']:.2f}")


class TradingStrategy:
    """Trading strategy implementations"""
    
    def backtest(self, df: pd.DataFrame, config: Dict) -> Dict:
        """Simple backtest"""
        trades = []
        current_position = None
        
        for i in range(20, len(df)):
            window = df.iloc[i-20:i]
            price = df['Close'].iloc[i]
            
            # Simple strategy: Buy when price > SMA20
            sma20 = window['Close'].mean()
            
            if current_position is None and price > sma20 * 1.01:
                current_position = {'entry': price, 'day': i}
            elif current_position and price < sma20 * 0.99:
                ret = (price - current_position['entry']) / current_position['entry']
                trades.append({'return': ret})
                current_position = None
        
        if not trades:
            return {
                'total_return': 0,
                'win_rate': 0,
                'total_trades': 0,
                'profitable_trades': 0,
                'avg_return': 0,
                'max_drawdown': 0
            }
        
        returns = [t['return'] for t in trades]
        wins = [r for r in returns if r > 0]
        
        total_return = sum(returns)
        
        return {
            'total_return': total_return,
            'win_rate': len(wins) / len(returns) if returns else 0,
            'total_trades': len(trades),
            'profitable_trades': len(wins),
            'avg_return': sum(returns) / len(returns) if returns else 0,
            'max_drawdown': min(returns) if returns else 0
        }
