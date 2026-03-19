#!/usr/bin/env python3
"""
Enhanced Paper Trading System
Complete virtual trading simulation with portfolio management
"""

import json
import yfinance as yf
import pandas as pd
from datetime import datetime
from typing import Dict, List, Optional
from dataclasses import dataclass, asdict
from pathlib import Path


@dataclass
class Position:
    """Represents a stock position"""
    symbol: str
    shares: int
    entry_price: float
    entry_date: str
    current_price: float = 0.0
    stop_loss: float = 0.0
    take_profit: float = 0.0
    
    @property
    def market_value(self) -> float:
        return self.shares * self.current_price
    
    @property
    def cost_basis(self) -> float:
        return self.shares * self.entry_price
    
    @property
    def unrealized_pnl(self) -> float:
        return self.market_value - self.cost_basis
    
    @property
    def unrealized_pnl_pct(self) -> float:
        if self.cost_basis == 0:
            return 0
        return (self.unrealized_pnl / self.cost_basis) * 100


@dataclass  
class Trade:
    """Records a completed trade"""
    trade_id: int
    symbol: str
    action: str  # 'BUY' or 'SELL'
    shares: int
    price: float
    total_value: float
    timestamp: str
    pnl: float = 0.0
    pnl_pct: float = 0.0
    notes: str = ""


class PaperTradingSystem:
    """Complete paper trading simulation system"""
    
    def __init__(self, initial_balance: float = 100000.0, save_path: str = None):
        self.initial_balance = initial_balance
        self.balance = initial_balance
        self.positions: Dict[str, Position] = {}
        self.trade_history: List[Trade] = []
        self.trade_count = 0
        self.save_path = save_path or "/home/node/.openclaw/workspace/memory/paper_trading_data.json"
        
        # Performance tracking
        self.peak_balance = initial_balance
        self.max_drawdown = 0.0
        self.total_profit = 0.0
        self.total_loss = 0.0
        
        self._load_data()
        
        print(f"💰 Paper Trading Account Initialized")
        print(f"   Starting Balance: ${self.initial_balance:,.2f}")
        print(f"   Current Balance: ${self.balance:,.2f}")
        print(f"   Active Positions: {len(self.positions)}")
    
    def get_current_price(self, symbol: str) -> Optional[float]:
        """Get realtime stock price"""
        try:
            ticker = yf.Ticker(symbol)
            data = ticker.history(period="1d", interval="1m")
            if not data.empty:
                return float(data['Close'].iloc[-1])
            return None
        except Exception as e:
            print(f"❌ Error getting price for {symbol}: {e}")
            return None
    
    def get_stock_info(self, symbol: str) -> Dict:
        """Get stock information"""
        try:
            ticker = yf.Ticker(symbol)
            info = ticker.info
            return {
                'name': info.get('longName', symbol),
                'price': self.get_current_price(symbol),
                'sector': info.get('sector', 'N/A'),
                'market_cap': info.get('marketCap', 0),
                'pe_ratio': info.get('trailingPE', 0),
                'day_high': info.get('dayHigh', 0),
                'day_low': info.get('dayLow', 0)
            }
        except:
            return {'name': symbol, 'price': None}
    
    def buy(self, symbol: str, shares: int) -> Dict:
        """Execute buy order"""
        price = self.get_current_price(symbol)
        if price is None:
            return {'success': False, 'error': f'Cannot get price for {symbol}'}
        
        total_cost = price * shares
        
        if total_cost > self.balance:
            return {
                'success': False, 
                'error': f'Insufficient funds. Need ${total_cost:.2f}, have ${self.balance:.2f}'
            }
        
        # Execute buy
        self.balance -= total_cost
        self.trade_count += 1
        
        position = Position(
            symbol=symbol,
            shares=shares,
            entry_price=price,
            entry_date=datetime.now().isoformat(),
            current_price=price,
            stop_loss=price * 0.95,  # 5% stop loss
            take_profit=price * 1.10  # 10% take profit
        )
        
        self.positions[symbol] = position
        
        trade = Trade(
            trade_id=self.trade_count,
            symbol=symbol,
            action='BUY',
            shares=shares,
            price=price,
            total_value=total_cost,
            timestamp=datetime.now().isoformat(),
            notes=f'Entry: ${price:.2f}'
        )
        self.trade_history.append(trade)
        
        self._save_data()
        
        return {
            'success': True,
            'trade': trade,
            'remaining_balance': self.balance
        }
    
    def sell(self, symbol: str, shares: Optional[int] = None) -> Dict:
        """Execute sell order"""
        if symbol not in self.positions:
            return {'success': False, 'error': f'No position in {symbol}'}
        
        position = self.positions[symbol]
        current_price = self.get_current_price(symbol)
        
        if current_price is None:
            return {'success': False, 'error': f'Cannot get current price for {symbol}'}
        
        # If shares not specified, sell all
        if shares is None or shares >= position.shares:
            shares = position.shares
        
        sale_value = current_price * shares
        
        # Calculate P&L
        cost_basis_per_share = position.entry_price
        pnl = (current_price - cost_basis_per_share) * shares
        pnl_pct = ((current_price / cost_basis_per_share) - 1) * 100 if cost_basis_per_share > 0 else 0
        
        # Update position
        if shares == position.shares:
            del self.positions[symbol]
        else:
            position.shares -= shares
        
        self.balance += sale_value
        self.trade_count += 1
        
        # Track performance
        if pnl > 0:
            self.total_profit += pnl
        else:
            self.total_loss += abs(pnl)
        
        # Update max balance
        total_value = self.balance + sum(p.market_value for p in self.positions.values())
        if total_value > self.peak_balance:
            self.peak_balance = total_value
        
        # Update drawdown
        current_drawdown = (self.peak_balance - total_value) / self.peak_balance if self.peak_balance > 0 else 0
        if current_drawdown > self.max_drawdown:
            self.max_drawdown = current_drawdown
        
        trade = Trade(
            trade_id=self.trade_count,
            symbol=symbol,
            action='SELL',
            shares=shares,
            price=current_price,
            total_value=sale_value,
            timestamp=datetime.now().isoformat(),
            pnl=pnl,
            pnl_pct=pnl_pct,
            notes=f'P&L: ${pnl:+.2f} ({pnl_pct:+.2f}%)'
        )
        self.trade_history.append(trade)
        
        self._save_data()
        
        return {
            'success': True,
            'trade': trade,
            'pnl': pnl,
            'pnl_pct': pnl_pct,
            'new_balance': self.balance
        }
    
    def update_positions(self):
        """Update current prices for all positions"""
        total_value = self.balance
        total_cost = 0
        
        for symbol, position in list(self.positions.items()):
            current_price = self.get_current_price(symbol)
            if current_price:
                position.current_price = current_price
                total_value += position.market_value
                total_cost += position.cost_basis
        
        return total_value, total_cost
    
    def get_portfolio(self) -> Dict:
        """Get complete portfolio overview"""
        total_value, total_cost = self.update_positions()
        unrealized_pnl = total_value - total_cost - self.balance + self.initial_balance
        realized_pnl = self.total_profit - self.total_loss
        
        return {
            'cash': self.balance,
            'positions': len(self.positions),
            'total_value': total_value,
            'total_return': ((total_value / self.initial_balance) - 1) * 100,
            'unrealized_pnl': unrealized_pnl,
            'realized_pnl': realized_pnl,
            'total_pnl': unrealized_pnl + realized_pnl,
            'max_drawdown': self.max_drawdown * 100,
            'win_rate': self._calculate_win_rate()
        }
    
    def show_portfolio(self):
        """Display portfolio"""
        print("\n" + "="*70)
        print("💼 PAPER TRADING PORTFOLIO")
        print("="*70)
        
        total_value, _ = self.update_positions()
        
        print(f"\n💵 Cash: ${self.balance:,.2f}")
        print(f"📊 Positions: {len(self.positions)}")
        print(f"💎 Total Value: ${total_value:,.2f}")
        print(f"📈 Total Return: {((total_value/self.initial_balance)-1)*100:+.2f}%")
        
        if self.positions:
            print("\n📈 Active Positions:")
            print("-"*70)
            print(f"{'Symbol':<10} {'Shares':<8} {'Entry':<10} {'Current':<10} {'Value':<12} {'P&L':<12}")
            print("-"*70)
            
            for symbol, pos in self.positions.items():
                emoji = "🟢" if pos.unrealized_pnl >= 0 else "🔴"
                print(f"{symbol:<10} {pos.shares:<8} ${pos.entry_price:<9.2f} "
                      f"${pos.current_price:<9.2f} ${pos.market_value:<11,.2f} "
                      f"{emoji} ${pos.unrealized_pnl:+.2f} ({pos.unrealized_pnl_pct:+.1f}%)")
    
    def show_history(self, limit: int = 10):
        """Show trade history"""
        print("\n" + "="*70)
        print("📜 TRADE HISTORY")
        print("="*70)
        
        if not self.trade_history:
            print("\nNo trades yet")
            return
        
        print(f"\nTotal Trades: {len(self.trade_history)}")
        print(f"Win Rate: {self._calculate_win_rate():.1f}%")
        print(f"Total Profit: ${self.total_profit:.2f}")
        print(f"Total Loss: -${self.total_loss:.2f}")
        print(f"Net P&L: ${self.total_profit - self.total_loss:+.2f}")
        
        print("\n" + "-"*70)
        print(f"{'ID':<5} {'Date':<20} {'Action':<6} {'Symbol':<8} {'Shares':<8} {'Price':<10} {'Total':<12}")
        print("-"*70)
        
        for trade in list(self.trade_history)[-limit:]:
            date = trade.timestamp[:19] if len(trade.timestamp) > 19 else trade.timestamp
            print(f"{trade.trade_id:<5} {date:<20} {trade.action:<6} {trade.symbol:<8} "
                  f"{trade.shares:<8} ${trade.price:<9.2f} ${trade.total_value:<11,.2f}")
            if trade.pnl != 0:
                emoji = "🟢" if trade.pnl >= 0 else "🔴"
                print(f"      → P&L: {emoji} ${trade.pnl:+.2f} ({trade.pnl_pct:+.2f}%)")
    
    def _calculate_win_rate(self) -> float:
        """Calculate win rate from closed trades"""
        closed_trades = [t for t in self.trade_history if t.action == 'SELL']
        if not closed_trades:
            return 0.0
        wins = len([t for t in closed_trades if t.pnl > 0])
        return (wins / len(closed_trades)) * 100
    
    def _save_data(self):
        """Save trading data to file"""
        try:
            data = {
                'balance': self.balance,
                'positions': {k: asdict(v) for k, v in self.positions.items()},
                'trade_history': [asdict(t) for t in self.trade_history],
                'trade_count': self.trade_count,
                'total_profit': self.total_profit,
                'total_loss': self.total_loss,
                'peak_balance': self.peak_balance,
                'max_drawdown': self.max_drawdown,
                'saved_at': datetime.now().isoformat()
            }
            with open(self.save_path, 'w') as f:
                json.dump(data, f, indent=2, default=str)
        except Exception as e:
            print(f"Warning: Could not save data: {e}")
    
    def _load_data(self):
        """Load saved trading data"""
        try:
            if Path(self.save_path).exists():
                with open(self.save_path, 'r') as f:
                    data = json.load(f)
                    self.balance = data.get('balance', self.initial_balance)
                    self.trade_count = data.get('trade_count', 0)
                    self.total_profit = data.get('total_profit', 0)
                    self.total_loss = data.get('total_loss', 0)
                    self.peak_balance = data.get('peak_balance', self.initial_balance)
                    self.max_drawdown = data.get('max_drawdown', 0)
                    
                    # Restore positions
                    positions_data = data.get('positions', {})
                    for symbol, pos_data in positions_data.items():
                        self.positions[symbol] = Position(**pos_data)
                    
                    # Restore trade history
                    trades_data = data.get('trade_history', [])
                    for trade_data in trades_data:
                        self.trade_history.append(Trade(**trade_data))
                        
        except Exception as e:
            print(f"Could not load previous data: {e}")
    
    def get_performance_summary(self) -> str:
        """Get performance summary string"""
        total_value, _ = self.update_positions()
        
        total_return_pct = ((total_value / self.initial_balance) - 1) * 100
        realized_pnl = self.total_profit - self.total_loss
        
        summary = f"""
{'='*70}
📊 PAPER TRADING PERFORMANCE SUMMARY
{'='*70}

💰 Account Balance:     ${self.balance:,.2f}
💎 Portfolio Value:       ${sum(p.market_value for p in self.positions.values()):,.2f}
📈 Total Value:          ${total_value:,.2f}

📊 Returns:
   Starting Balance:     ${self.initial_balance:,.2f}
   Total Return:         {total_return_pct:+.2f}%
   Realized P&L:         ${realized_pnl:+.2f}
   
📈 Trading Stats:
   Total Trades:         {len(self.trade_history)}
   Win Rate:             {self._calculate_win_rate():.1f}%
   Total Profit:         ${self.total_profit:.2f}
   Total Loss:           ${self.total_loss:.2f}
   Max Drawdown:         {self.max_drawdown*100:.1f}%

{'='*70}
"""
        return summary


def run_interactive_trading():
    """Run interactive paper trading session"""
    trader = PaperTradingSystem()
    
    print("\n" + "="*70)
    print("🤖 Welcome to Paper Trading AI!")
    print("="*70)
    print("\nCommands:")
    print("  balance      - Show account balance")
    print("  buy SYM N   - Buy N shares of SYM (e.g., 'buy AAPL 10')")
    print("  sell SYM    - Sell position in SYM")
    print("  portfolio   - Show all positions")
    print("  history     - Show trade history")
    print("  price SYM   - Get current price")
    print("  summary     - Performance summary")
    print("  help        - Show commands")
    print("  quit/exit   - Exit")
    print("="*70 + "\n")
    
    while True:
        try:
            command = input("\n> ").strip().lower().split()
            
            if not command:
                continue
            
            cmd = command[0]
            
            if cmd == 'balance' or cmd == 'bal':
                portfolio = trader.get_portfolio()
                print(f"💰 Cash: ${trader.balance:,.2f}")
                print(f"💎 Total Value: ${portfolio['total_value']:,.2f}")
                print(f"📈 Return: {portfolio['total_return']:+.2f}%")
            
            elif cmd == 'buy':
                if len(command) < 3:
                    print("❌ Usage: buy SYMBOL SHARES (e.g., 'buy AAPL 10')")
                    continue
                symbol = command[1].upper()
                try:
                    shares = int(command[2])
                except ValueError:
                    print("❌ Invalid number of shares")
                    continue
                
                print(f"📈 Buying {shares} shares of {symbol}...")
                result = trader.buy(symbol, shares)
                
                if result['success']:
                    trade = result['trade']
                    print(f"✅ Bought {trade.shares} {trade.symbol} @ ${trade.price:.2f}")
                    print(f"   Total: ${trade.total_value:.2f}")
                    print(f"   Cash Remaining: ${result['remaining_balance']:.2f}")
                else:
                    print(f"❌ {result['error']}")
            
            elif cmd == 'sell':
                if len(command) < 2:
                    print("❌ Usage: sell SYMBOL")
                    continue
                symbol = command[1].upper()
                
                print(f"📉 Selling {symbol}...")
                result = trader.sell(symbol)
                
                if result['success']:
                    trade = result['trade']
                    print(f"✅ Sold {trade.shares} {trade.symbol} @ ${trade.price:.2f}")
                    print(f"   P&L: ${result['pnl']:+.2f} ({result['pnl_pct']:+.2f}%)")
                    print(f"   New Balance: ${result['new_balance']:.2f}")
                else:
                    print(f"❌ {result['error']}")
            
            elif cmd == 'portfolio' or cmd == 'pos':
                trader.show_portfolio()
            
            elif cmd == 'history' or cmd == 'hist':
                trader.show_history(limit=10)
            
            elif cmd == 'price':
                if len(command) < 2:
                    print("❌ Usage: price SYMBOL")
                    continue
                symbol = command[1].upper()
                price = trader.get_current_price(symbol)
                if price:
                    info = trader.get_stock_info(symbol)
                    print(f"📊 {symbol}: ${price:.2f}")
                    print(f"   {info.get('name', '')}")
                else:
                    print(f"❌ Cannot get price for {symbol}")
            
            elif cmd == 'summary' or cmd == 'perf':
                print(trader.get_performance_summary())
            
            elif cmd in ['help', '?']:
                print("\nCommands:")
                print("  balance      - Show account balance")
                print("  buy SYM N    - Buy N shares")
                print("  sell SYM     - Sell position")
                print("  portfolio    - Show positions")
                print("  history      - Show trade history")
                print("  price SYM    - Get current price")
                print("  summary      - Performance summary")
                print("  quit/exit    - Exit")
            
            elif cmd in ['quit', 'exit', 'q']:
                print("\n👋 Saving and exiting...")
                trader._save_data()
                print("📁 Trading data saved. Goodbye!")
                break
            
            else:
                print(f"❓ Unknown command: {cmd}. Type 'help' for commands.")
        
        except KeyboardInterrupt:
            print("\n\n👋 Saving and exiting...")
            trader._save_data()
            break
        except Exception as e:
            print(f"❌ Error: {e}")


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == '--interactive':
        run_interactive_trading()
    else:
        # Demo
        trader = PaperTradingSystem()
        
        # Demo trades
        print("=== Paper Trading System Demo ===\n")
        print("Starting Balance: ${:,.2f}\n".format(trader.initial_balance))
        
        # Demo: Buy AAPL
        print("Demo: Buying 10 shares of AAPL...")
        result = trader.buy("AAPL", 10)
        if result['success']:
            print(f"✅ Success! Trades: {len(trader.trade_history)}")
        
        # Show portfolio
        trader.show_portfolio()
        
        # Demo: Buy MSFT
        print("\nDemo: Buying 5 shares of MSFT...")
        result = trader.buy("MSFT", 5)
        
        # Show updated portfolio
        trader.show_portfolio()
        
        print(f"\n{'='*70}")
        print("\nTo start interactive trading, run:")
        print("  ./trader_wrapper.sh --interactive")
