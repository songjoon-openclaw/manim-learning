#!/usr/bin/env python3
"""Quick backtest summary report"""
import sys
sys.path.insert(0, '/home/node/.openclaw/workspace/tools/stock_trader')

from backtester import FastBacktester

print('='*70)
print('1년 백테스팅 결과 보고')
print('='*70)

backtest = FastBacktester(initial_capital=100000.0)

symbols = ['AAPL', 'MSFT', 'GOOGL', 'AMZN', 'NVDA', 'META', 'TSLA', 'AMD']

print(f'테스트 종목: {len(symbols)}개')
print(f'초기 자금: $100,000')
print()

results = backtest.run_backtest(symbols, period='1y')

print()
print('='*70)
print()
print('투자 성과:')
print(f'초기 자금: ${results["initial_capital"]:,.2f}')
print(f'최종 가치: ${results["final_value"]:,.2f}')
print(f'총 수익률: +{results["total_return_pct"]:.2f}%')
print()
print('리스크 지표:')
print(f'최대 낙폭: -{results["max_drawdown_pct"]:.2f}%')
print(f'샤프 비율: {results["sharpe_ratio"]:.2f}')
print()
print('거래 통계:')
print(f'총 거래: {results["total_trades"]}회')
print(f'승률: {results["win_rate"]:.1f}%')
print(f'열린 포지션: {results["open_positions"]}개')
print()
print('='*70)
