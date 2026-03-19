# Stock Trading AI System

**⚠️ EDUCATIONAL PURPOSES ONLY - PAPER TRADING BY DEFAULT**

## 🎉 시스템 완성!

주인님, 주식 거래 AI 시스템이 준비되었습니다!

## 📁 생성된 파일들

| 파일 | 설명 |
|------|------|
| `trader.py` | 메인 컨트롤러 |
| `data_collector.py` | Yahoo Finance 데이터 수집 |
| `analyzer.py` | 기술적 분석 (RSI, MACD, 볼린저밴드) |
| `strategy.py` | 매매 전략 |
| `risk_manager.py` | 손절/익절, 포지션 사이징 |
| `paper_trader.py` | 모의투자 시뮬레이션 |
| `trader_wrapper.sh` | 실행 래퍼 |
| `SKILL.md` | 사용 가이드 |

## 🚀 사용 방법

### 1. 매매 기회 스캔
```bash
cd tools/stock_trader
./trader_wrapper.sh scan --symbols AAPL,MSFT,NVDA
```

### 2. 모의거래 실행
```bash
./trader_wrapper.sh simulate AAPL --shares 10
```

### 3. 포트폴리오 확인
```bash
./trader_wrapper.sh portfolio
```

### 4. 백테스트
```bash
./trader_wrapper.sh backtest TSLA --days 30
```

### 5. 실시간 모니터링
```bash
./trader_wrapper.sh monitor --interval 5
```

## 📊 시스템 기능

### ✨ 기술적 분석 지표
- RSI (과매수/과매도)
- MACD (추세 전환)
- 이동평균선 (SMA 20, 50 / EMA 12, 26)
- 볼린저 밴드 (변동성)
- ATR (변동성 측정)

### 🛡️ 안전 기능
- **기본 모드: 모의투자** (실제 돈 없음)
- 손절/익절 자동 계산
- 포지션 사이징
- 리스크 관리

### 💰 모의투자 설정
- 초기 자금: $100,000
- 최대 포지션: 5개
- 포지션 당 최대 20%
- 거래당 리스크: 2%

## ⚠️ 면책 조항

**이 시스템은 교육 목적으로만 사용됩니다.**

- 기본 모드는 **모의투자(paper trading)**입니다
- 실제 돈을 투자하기 전에 반드시 금융 전문가와 상담하세요
- 모든 투자 결정은 본인의 책임입니다

## 🎯 다음 단계

1. 시스템 테스트: `./trader_wrapper.sh --help`
2. 기회 스캔: `./trader_wrapper.sh scan`
3. 모의거래 시뮬레이션 시작

주인님, 주식 거래 AI를 테스트해보고 싶은 기능이 있으신가요? 📈🤖🐱
