#!/usr/bin/env python3
"""
Stock Data Collector Module
Fetches real-time and historical stock data from Yahoo Finance
"""

import json
import yfinance as yf
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Tuple
import warnings
warnings.filterwarnings('ignore')


class StockDataCollector:
    """Collects stock data including prices, technical indicators, and fundamentals"""
    
    def __init__(self):
        self.cache = {}
        self.cache_time = {}
        self.cache_duration = 300  # 5 minutes
    
    def get_ticker_info(self, symbol: str) -> Dict:
        """Get basic information about a stock"""
        try:
            ticker = yf.Ticker(symbol)
            info = ticker.info
            return {
                'symbol': symbol,
                'name': info.get('longName', 'N/A'),
                'sector': info.get('sector', 'N/A'),
                'industry': info.get('industry', 'N/A'),
                'market_cap': info.get('marketCap', 'N/A'),
                'pe_ratio': info.get('trailingPE', 'N/A'),
                'forward_pe': info.get('forwardPE', 'N/A'),
                'dividend_yield': info.get('dividendYield', 'N/A'),
                '52_week_high': info.get('fiftyTwoWeekHigh', 'N/A'),
                '52_week_low': info.get('fiftyTwoWeekLow', 'N/A'),
                'avg_volume': info.get('averageVolume', 'N/A'),
                'current_price': info.get('currentPrice', info.get('regularMarketPrice', 'N/A'))
            }
        except Exception as e:
            return {'error': str(e), 'symbol': symbol}
    
    def get_historical_data(self, symbol: str, period: str = "1y") -> pd.DataFrame:
        """Get historical price data"""
        cache_key = f"{symbol}_{period}"
        
        # Check cache
        if cache_key in self.cache:
            if datetime.now().timestamp() - self.cache_time.get(cache_key, 0) < self.cache_duration:
                return self.cache[cache_key]
        
        try:
            ticker = yf.Ticker(symbol)
            df = ticker.history(period=period)
            
            # Add technical indicators
            df = self._add_technical_indicators(df)
            
            # Cache result
            self.cache[cache_key] = df
            self.cache_time[cache_key] = datetime.now().timestamp()
            
            return df
        except Exception as e:
            print(f"Error fetching data for {symbol}: {e}")
            return pd.DataFrame()
    
    def _add_technical_indicators(self, df: pd.DataFrame) -> pd.DataFrame:
        """Add technical analysis indicators (manual implementation)"""
        if df.empty:
            return df
        
        # Moving Averages
        df['SMA_20'] = df['Close'].rolling(window=20).mean()
        df['SMA_50'] = df['Close'].rolling(window=50).mean()
        df['EMA_12'] = df['Close'].ewm(span=12, adjust=False).mean()
        df['EMA_26'] = df['Close'].ewm(span=26, adjust=False).mean()
        
        # RSI calculation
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
        df['MACD_Hist'] = df['MACD'] - df['MACD_Signal']
        
        # Bollinger Bands
        sma_20 = df['Close'].rolling(window=20).mean()
        std_20 = df['Close'].rolling(window=20).std()
        df['BB_Upper'] = sma_20 + (std_20 * 2)
        df['BB_Middle'] = sma_20
        df['BB_Lower'] = sma_20 - (std_20 * 2)
        
        # Average True Range (ATR)
        high_low = df['High'] - df['Low']
        high_close = abs(df['High'] - df['Close'].shift())
        low_close = abs(df['Low'] - df['Close'].shift())
        ranges = pd.concat([high_low, high_close, low_close], axis=1)
        true_range = ranges.max(axis=1)
        df['ATR'] = true_range.rolling(window=14).mean()
        
        # Volume indicators
        df['Volume_SMA'] = df['Volume'].rolling(window=20).mean()
        
        return df
    
    def get_current_price(self, symbol: str) -> Optional[float]:
        """Get current stock price"""
        try:
            ticker = yf.Ticker(symbol)
            data = ticker.history(period="1d", interval="1m")
            if not data.empty:
                return float(data['Close'].iloc[-1])
            return None
        except Exception as e:
            print(f"Error getting price for {symbol}: {e}")
            return None
    
    def get_multiple_prices(self, symbols: List[str]) -> Dict[str, float]:
        """Get current prices for multiple stocks"""
        prices = {}
        for symbol in symbols:
            price = self.get_current_price(symbol)
            if price:
                prices[symbol] = price
        return prices
    
    def get_market_summary(self) -> Dict:
        """Get market summary (major indices)"""
        indices = {
            'S&P 500': '^GSPC',
            'Dow Jones': '^DJI',
            'NASDAQ': '^IXIC',
            'Russell 2000': '^RUT'
        }
        
        summary = {}
        for name, symbol in indices.items():
            try:
                data = self.get_historical_data(symbol, period="5d")
                if not data.empty:
                    latest = data.iloc[-1]
                    prev = data.iloc[-2] if len(data) > 1 else latest
                    change = latest['Close'] - prev['Close']
                    change_pct = (change / prev['Close']) * 100 if prev['Close'] != 0 else 0
                    
                    summary[name] = {
                        'price': round(latest['Close'], 2),
                        'change': round(change, 2),
                        'change_pct': round(change_pct, 2)
                    }
            except Exception as e:
                print(f"Error getting {name}: {e}")
        
        return summary


if __name__ == "__main__":
    # Test
    collector = StockDataCollector()
    
    # Get Apple info
    print("=== Apple Inc. (AAPL) ===")
    info = collector.get_ticker_info("AAPL")
    print(json.dumps(info, indent=2))
    
    # Get historical data
    print("\n=== Historical Data (Last 5 days) ===")
    data = collector.get_historical_data("AAPL", period="5d")
    print(data[['Close', 'SMA_20', 'RSI']].tail())
    
    # Get current price
    print("\n=== Current Price ===")
    price = collector.get_current_price("AAPL")
    print(f"AAPL: ${price:.2f}" if price else "Failed to get price")
    
    # Get market summary
    print("\n=== Market Summary ===")
    summary = collector.get_market_summary()
    for name, data in summary.items():
        print(f"{name}: {data['price']} ({data['change_pct']:+.2f}%)")
