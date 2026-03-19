#!/usr/bin/env python3
"""Trading Strategy Module"""

import pandas as pd
from typing import Dict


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
