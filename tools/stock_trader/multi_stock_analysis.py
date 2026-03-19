#!/usr/bin/env python3
"""Multi-stock portfolio analysis"""
import sys
sys.path.insert(0, '/home/node/.openclaw/workspace/tools/stock_trader')

from data_collector import StockDataCollector
from analyzer import TechnicalAnalyzer, Signal
import yfinance as yf

print('='*80)
print('다중 종목 모의투자 + 평균 수익률 분석')
print('='*80)
print()

# 테스트용 종목들
test_symbols = [
    'AAPL', 'MSFT', 'GOOGL', 'AMZN', 'NVDA', 'META', 'TSLA', 'AMD',
    'JPM', 'BAC', 'WFC', 'GS',
    'JNJ', 'PFE', 'UNH',
    'XOM', 'CVX',
    'BA', 'CAT', 'GE'
]

print(f'총 {len(test_symbols)}개 종목 분석 중...')
print()

collector = StockDataCollector()
analyzer = TechnicalAnalyzer()

signals_summary = {'BUY': 0, 'SELL': 0, 'HOLD': 0, 'STRONG_BUY': 0, 'STRONG_SELL': 0}
analysis_results = []

for symbol in test_symbols:
    try:
        df = collector.get_historical_data(symbol, period='3mo')
        if not df.empty:
            result = analyzer.analyze(symbol, df)
            signals_summary[result.signal.value] += 1
            
            analysis_results.append({
                'symbol': symbol,
                'signal': result.signal.value,
                'price': result.current_price,
                'rsi': result.indicators.get('rsi', 50),
                'confidence': result.confidence
            })
    except Exception as e:
        print(f'   {symbol} 분석 실패')

print('AI 분석 결과:')
sum_buy = signals_summary["BUY"] + signals_summary["STRONG_BUY"]
sum_sell = signals_summary["SELL"] + signals_summary["STRONG_SELL"]
print(f'   매수 신호: {sum_buy}개')
print(f'   매도 신호: {sum_sell}개')  
print(f'   관망 신호: {signals_summary["HOLD"]}개')
print()

# 매수 신호 종목에 투자 시뮬레이션
buy_signals = [r for r in analysis_results if r['signal'] in ['BUY', 'STRONG_BUY']]
print(f'매수 시뮬레이션: 상위 {min(len(buy_signals), 10)}개 종목')
print('-'*80)
print(f'{"순위":<5} {"종목":<8} {"주가":<10} {"RSI":<8} {"신호":<12} {"신뢰도":<10}')
print('-'*80)

portfolio = []
initial_capital = 100000
cash = initial_capital
position_value = 2000  # 종목당 $2,000

for i, data in enumerate(buy_signals[:10], 1):
    symbol = data['symbol']
    price = data['price']
    shares = int(position_value / price) if price > 0 else 0
    
    if shares > 0 and cash >= shares * price:
        cash -= shares * price
        entry_price = price
        
        conf_pct = data['confidence'] * 100
        print(f'{i:<5} {symbol:<8} ${price:<9.2f} {data["rsi"]:<7.1f} {data["signal"]:<12} {conf_pct:<9.1f}%')
        
        portfolio.append({
            'symbol': symbol,
            'shares': shares,
            'entry_price': entry_price,
            'rsi_at_entry': data['rsi']
        })

print()
print('='*80)
print('포트폴리오 성과 분석')
print('='*80)

# 실제 수익률 계산 (실시간 가격 조회)
if portfolio:
    total_invested = 0
    total_current = 0
    results = []
    
    for pos in portfolio:
        symbol = pos['symbol']
        shares = pos['shares']
        entry = pos['entry_price']
        
        try:
            ticker = yf.Ticker(symbol)
            current_data = ticker.history(period='1d', interval='1m')
            current_price = current_data['Close'].iloc[-1] if not current_data.empty else entry
            
            invested = shares * entry
            current_value = shares * current_price
            pnl = current_value - invested
            pnl_pct = (pnl / invested) * 100 if invested > 0 else 0
            
            total_invested += invested
            total_current += current_value
            
            results.append({
                'symbol': symbol,
                'shares': shares,
                'entry': entry,
                'current': current_price,
                'invested': invested,
                'value': current_value,
                'pnl': pnl,
                'pnl_pct': pnl_pct
            })
        except:
            pass
    
    total_pnl = total_current - total_invested
    avg_return = sum(r['pnl_pct'] for r in results) / len(results) if results else 0
    
    print(f'''
투자 현황:
   초기 자금: ${initial_capital:>15,.2f}
   투자 금액: ${total_invested:>15,.2f}
   현재 가치: ${total_current:>15,.2f}
   현금 잔액: ${cash:>15,.2f}
   총 자산:   ${cash + total_current:>15,.2f}
   총손익:   ${total_pnl:>+15,.2f}
   
수익률 분석:
   평균 수익률: {avg_return:+.2f}%
''')
    
    # 최고/최저
    if results:
        sorted_results = sorted(results, key=lambda x: x['pnl_pct'], reverse=True)
        best = sorted_results[0]
        worst = sorted_results[-1]
        profitable = [r for r in results if r['pnl'] >= 0]
        
        print(f'''   최고 수익: {best["symbol"]} ({best["pnl_pct"]:+.2f}%)
   최저 수익: {worst["symbol"]} ({worst["pnl_pct"]:+.2f}%)
   
승률: {len(profitable)}/{len(results)} ({len(profitable)/len(results)*100:.1f}%)
''')
        
        print('개별 종목 실적 (수익률 순):')
        print(f'{"순위":<5} {"종목":<8} {"진입가":<10} {"현재가":<10} {"손익(%)":<10} {"손익($)":<12} {"평가":<5}')
        print('-'*70)
        
        for i, r in enumerate(sorted_results, 1):
            emoji = 'GAIN' if r['pnl'] >= 0 else 'LOSS'
            print(f'{i:<5} {r["symbol"]:<8} ${r["entry"]:<9.2f} ${r["current"]:<9.2f} {r["pnl_pct"]:>+8.2f}% ${r["pnl"]:>+10.2f} {emoji}')

print()
print('='*80)
print('분석 완료!')
print('='*80)
