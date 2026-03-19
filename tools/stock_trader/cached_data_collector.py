#!/usr/bin/env python3
"""
Enhanced Data Collector with Local Caching
Fast multi-symbol download with local cache
"""

import yfinance as yf
import pandas as pd
import json
import hashlib
from datetime import datetime, timedelta
from pathlib import Path
from typing import Dict, List, Optional, Union
import pickle


class CachedDataCollector:
    """Data collector with local caching for fast retrieval"""
    
    CACHE_DIR = Path("/home/node/.openclaw/workspace/cache/stock_data")
    CACHE_DURATION = timedelta(hours=6)  # Cache for 6 hours
    
    def __init__(self):
        self.CACHE_DIR.mkdir(parents=True, exist_ok=True)
        self._memory_cache = {}
        print(f"📁 Cache directory: {self.CACHE_DIR}")
    
    def _get_cache_key(self, symbols: List[str], period: str) -> str:
        """Generate cache key from symbols and period"""
        key_data = f"{sorted(symbols)}_{period}_{datetime.now().strftime('%Y%m%d')}"
        return hashlib.md5(key_data.encode()).hexdigest()
    
    def _get_cache_path(self, cache_key: str) -> Path:
        """Get cache file path"""
        return self.CACHE_DIR / f"{cache_key}.pkl"
    
    def _is_cache_valid(self, cache_path: Path) -> bool:
        """Check if cache is still valid"""
        if not cache_path.exists():
            return False
        
        # Check age
        file_time = datetime.fromtimestamp(cache_path.stat().st_mtime)
        if datetime.now() - file_time > self.CACHE_DURATION:
            return False
        
        return True
    
    def _save_to_cache(self, cache_key: str, data: Dict):
        """Save data to cache"""
        cache_path = self._get_cache_path(cache_key)
        try:
            with open(cache_path, 'wb') as f:
                pickle.dump({
                    'data': data,
                    'timestamp': datetime.now().isoformat(),
                    'symbols': list(data.keys())
                }, f)
            print(f"💾 Cached to: {cache_path}")
        except Exception as e:
            print(f"⚠️ Cache save failed: {e}")
    
    def _load_from_cache(self, cache_key: str) -> Optional[Dict]:
        """Load data from cache"""
        cache_path = self._get_cache_path(cache_key)
        
        if not self._is_cache_valid(cache_path):
            return None
        
        try:
            with open(cache_path, 'rb') as f:
                cached = pickle.load(f)
            print(f"✅ Loaded from cache: {cache_path}")
            return cached['data']
        except Exception as e:
            print(f"⚠️ Cache load failed: {e}")
            return None
    
    def download_multiple(self, symbols: List[str], period: str = "1y", 
                         use_cache: bool = True) -> Dict[str, pd.DataFrame]:
        """
        Download data for multiple symbols efficiently
        
        Args:
            symbols: List of stock symbols
            period: Time period (1d, 5d, 1mo, 3mo, 6mo, 1y, 2y, 5y, 10y, ytd, max)
            use_cache: Whether to use local cache
        
        Returns:
            Dictionary of {symbol: DataFrame}
        """
        print(f"📊 Downloading {len(symbols)} symbols with period='{period}'...")
        
        # Check cache first
        if use_cache:
            cache_key = self._get_cache_key(symbols, period)
            cached_data = self._load_from_cache(cache_key)
            if cached_data is not None:
                return cached_data
        
        # Download all at once (much faster!)
        try:
            print("🚀 Downloading from Yahoo Finance (batch mode)...")
            data = yf.download(
                tickers=symbols,
                period=period,
                interval="1d",
                group_by='ticker',
                auto_adjust=True,
                prepost=False,
                threads=True,  # Use multiple threads
                progress=True
            )
            
            # Organize by symbol
            result = {}
            if len(symbols) == 1:
                result[symbols[0]] = data.dropna()
            else:
                for symbol in symbols:
                    if symbol in data.columns.get_level_values(0):
                        df = data[symbol].dropna()
                        if not df.empty:
                            result[symbol] = df
            
            print(f"✅ Downloaded {len(result)} symbols successfully")
            
            # Save to cache
            if use_cache and result:
                self._save_to_cache(cache_key, result)
            
            return result
            
        except Exception as e:
            print(f"❌ Download failed: {e}")
            return {}
    
    def get_single_stock(self, symbol: str, period: str = "1y",
                        use_cache: bool = True) -> Optional[pd.DataFrame]:
        """Get data for single stock (with caching)"""
        result = self.download_multiple([symbol], period, use_cache)
        return result.get(symbol)
    
    def get_stock_info_batch(self, symbols: List[str]) -> Dict[str, Dict]:
        """Get info for multiple stocks efficiently"""
        print(f"📋 Fetching info for {len(symbols)} stocks...")
        
        info_dict = {}
        for symbol in symbols:
            try:
                ticker = yf.Ticker(symbol)
                info = ticker.info
                info_dict[symbol] = {
                    'name': info.get('longName', symbol),
                    'sector': info.get('sector', 'N/A'),
                    'market_cap': info.get('marketCap', 0),
                    'pe_ratio': info.get('trailingPE', 0),
                    'current_price': info.get('currentPrice', 
                                              info.get('regularMarketPrice', 0))
                }
            except Exception as e:
                print(f"⚠️ Failed to get info for {symbol}: {e}")
                info_dict[symbol] = {'name': symbol, 'error': str(e)}
        
        return info_dict
    
    def clear_cache(self):
        """Clear all cached data"""
        print("🗑️ Clearing cache...")
        for cache_file in self.CACHE_DIR.glob("*.pkl"):
            cache_file.unlink()
        print("✅ Cache cleared")
    
    def get_cache_stats(self) -> Dict:
        """Get cache statistics"""
        cache_files = list(self.CACHE_DIR.glob("*.pkl"))
        total_size = sum(f.stat().st_size for f in cache_files)
        
        return {
            'cache_files': len(cache_files),
            'total_size_mb': total_size / (1024 * 1024),
            'cache_dir': str(self.CACHE_DIR)
        }


# Convenience function for quick use
def quick_download(symbols: List[str], period: str = "1y") -> Dict[str, pd.DataFrame]:
    """Quick download with caching"""
    collector = CachedDataCollector()
    return collector.download_multiple(symbols, period)


if __name__ == "__main__":
    # Test
    print("=" * 70)
    print("🚀 Cached Data Collector Test")
    print("=" * 70)
    
    collector = CachedDataCollector()
    
    # Test symbols
    symbols = ['AAPL', 'MSFT', 'GOOGL', 'AMZN', 'NVDA']
    
    print("\n1️⃣ First download (from API)...")
    data1 = collector.download_multiple(symbols, period="1y")
    print(f"   Retrieved {len(data1)} symbols")
    
    print("\n2️⃣ Second download (from cache)...")
    data2 = collector.download_multiple(symbols, period="1y")
    print(f"   Retrieved {len(data2)} symbols")
    
    print("\n3️⃣ Cache stats:")
    stats = collector.get_cache_stats()
    print(f"   Cache files: {stats['cache_files']}")
    print(f"   Total size: {stats['total_size_mb']:.2f} MB")
    
    print("\n✅ Test complete!")
