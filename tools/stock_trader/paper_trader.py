#!/usr/bin/env python3
"""Paper Trading Module"""

import pandas as pd
from typing import Dict
from datetime import datetime


class PaperTrader:
    """Paper trading simulator - No real money at risk"""
    
    def __init__(self, config: Dict):
        self.config = config
        self.initial_balance = config.get('initial_balance', 100000)
        self.balance = self.initial_balance
        self.positions = {}
        self.history = []
        self.trade_count = 0
    
    def execute_trade(self, symbol: str, shares: int, price: float, analysis):
        """Execute paper trade"""
        total_value = shares * price
        
        if total_value > self.balance:
            print(f"❌ Insufficient funds: need ${total_value:.2f}, have ${self.balance:.2f}")
            return None
        
        # Calculate stop loss and take profit
        stop_loss = price * 0.95  # 5% stop loss
        take_profit = price * 1.10  # 10% take profit
        
        trade = {
            'id': self.trade_count + 1,
            'symbol': symbol,
            'shares': shares,
            'entry_price': price,
            'total_value': total_value,
            'stop_loss': stop_loss,
            'take_profit': take_profit,
            'timestamp': datetime.now(),
            'signal': analysis.signal.value if hasattr(analysis, 'signal') else 'UNKNOWN',
            'confidence': analysis.confidence if hasattr(analysis, 'confidence') else 0
        }
        
        self.balance -= total_value
        self.positions[symbol] = trade
        self.history.append(trade)
        self.trade_count += 1
        
        return trade
    
    def show_portfolio(self):
        """Display current portfolio"""
        print("\n💼 Paper Trading Portfolio")
        print("=" * 60)
        print(f"Initial Balance: ${self.initial_balance:,.2f}")
        print(f"Cash: ${self.balance:,.2f}")
        
        invested = sum(p['total_value'] for p in self.positions.values())
        print(f"Invested: ${invested:,.2f}")
        print(f"Total Value: ${self.balance + invested:,.2f}")
        
        if invested > 0:
            total_return = ((self.balance + invested) / self.initial_balance - 1) * 100
            print(f"Total Return: {total_return:+.2f}%")
        
        print(f"\nOpen Positions: {len(self.positions)}")
        print(f"Total Trades: {self.trade_count}")
        
        if self.positions:
            print("\n📈 Open Positions:")
            for symbol, trade in self.positions.items():
                print(f"  {symbol}: {trade['shares']} shares @ ${trade['entry_price']:.2f}")
                print(f"     Entry: ${trade['entry_price']:.2f} | SL: ${trade['stop_loss']:.2f} | TP: ${trade['take_profit']:.2f}")
        else:
            print("\nNo open positions")
    
    def show_history(self):
        """Display trade history"""
        print("\n📊 Paper Trade History")
        print("=" * 60)
        
        if not self.history:
            print("No trades executed yet")
            return
        
        total_invested = sum(t['total_value'] for t in self.history)
        print(f"Total Trades: {len(self.history)}")
        print(f"Total Invested: ${total_invested:,.2f}")
        print()
        
        for trade in self.history[-10:]:  # Last 10 trades
            print(f"  #{trade['id']} {trade['symbol']}")
            print(f"     {trade['signal']} | Conf: {trade['confidence']:.1%}")
            print(f"     {trade['shares']} shares @ ${trade['entry_price']:.2f} = ${trade['total_value']:.2f}")
            print(f"     Stop: ${trade['stop_loss']:.2f} | Target: ${trade['take_profit']:.2f}")
            print()
    
    def close_position(self, symbol: str, exit_price: float) -> Dict:
        """Close a paper position"""
        if symbol not in self.positions:
            return None
        
        position = self.positions[symbol]
        exit_value = position['shares'] * exit_price
        
        profit = exit_value - position['total_value']
        profit_pct = (profit / position['total_value']) * 100
        
        self.balance += exit_value
        del self.positions[symbol]
        
        return {
            'symbol': symbol,
            'entry': position['entry_price'],
            'exit': exit_price,
            'shares': position['shares'],
            'profit': profit,
            'profit_pct': profit_pct
        }
