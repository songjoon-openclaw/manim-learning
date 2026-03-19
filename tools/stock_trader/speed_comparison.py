#!/usr/bin/env python3
"""
Speed Comparison: Old vs New Cached Data Collector
"""
import time
import sys
sys.path.insert(0, '/home/node/.openclaw/workspace/tools/stock_trader')

from data_collector import StockDataCollector
from cached_data_collector import CachedDataCollector

print('='*70)
print('⚡ 속도 비교: 기존 vs 캐싱 데이터 수집기')
print('='*70)
print()

# 테스트 종목 (20개)
symbols = [
    'AAPL', 'MSFT', 'GOOGL', 'AMZN', 'NVDA', 'META', 'TSLA', 'AMD',
    'JPM', 'BAC', 'WFC', 'GS', 'JNJ', 'PFE', 'UNH', 'ABBV',
    'XOM', 'CVX', 'BA', 'CAT'
]

print(f'테스트 종목: {len(symbols)}개')
print()

# 방법 1: 기존 방식 (개별 다운로드)
print('방법 1: 기존 방식 (개별 다운로드)')
print('-'*70)
old_collector = StockDataCollector()

start_time = time.time()
old_results = {}
for symbol in symbols[:5]:  # 5개만 테스트 (느려서)
    try:
        df = old_collector.get_historical_data(symbol, period='1y')
        if not df.empty:
            old_results[symbol] = df
    except:
        pass
old_time = time.time() - start_time

print(f'   다운로드: {len(old_results)}개 종목')
print(f'   소요 시간: {old_time:.2f}초')
print(f'   종목당 평균: {old_time/len(old_results):.2f}초')
print()

# 방법 2: 새로운 캐싱 방식 (일괄 다운로드)
print('방법 2: 새로운 캐싱 방식 (일괄 다운로드)')
print('-'*70)
new_collector = CachedDataCollector()

# 첫 다운로드 (API)
start_time = time.time()
new_results = new_collector.download_multiple(symbols, period='1y')
new_time = time.time() - start_time

print(f'   다운로드: {len(new_results)}개 종목')
print(f'   소요 시간: {new_time:.2f}초')
print(f'   종목당 평균: {new_time/len(new_results):.2f}초')
print()

# 캐시에서 다시 로드
print('방법 2-2: 캐시에서 로드 (즉시)')
print('-'*70)
start_time = time.time()
cached_results = new_collector.download_multiple(symbols, period='1y')
cache_time = time.time() - start_time

print(f'   로드: {len(cached_results)}개 종목')
print(f'   소요 시간: {cache_time:.2f}초')
print(f'   ⚡ 거의 즉시!')
print()

# 속도 비교
print('='*70)
print('📊 속도 비교 결과')
print('='*70)

if old_results:
    speedup_api = old_time / new_time
    speedup_cache = old_time / cache_time if cache_time > 0 else 999
    
    print(f'''
기존 방식 (5개 종목):     {old_time:.2f}초
새로운 방식 (20개 종목):  {new_time:.2f}초
캐시 로드 (20개 종목):   {cache_time:.2f}초

🚀 성능 향상:
   API 다운로드: {speedup_api:.1f}x 빠름
   캐시 로드:    {speedup_cache:.0f}x 빠름 (거의 즉시)

💾 캐시 정보:
   위치: {new_collector.CACHE_DIR}
   유효기간: 6시간
   파일 수: {new_collector.get_cache_stats()["cache_files"]}개
''')

print()
print('✅ 캐싱 데이터 수집기 준비 완료!')
print()
print('사용 방법:')
print('  from cached_data_collector import CachedDataCollector')
print('  collector = CachedDataCollector()')
print('  data = collector.download_multiple(["AAPL", "MSFT", "GOOGL"], period="1y")')
