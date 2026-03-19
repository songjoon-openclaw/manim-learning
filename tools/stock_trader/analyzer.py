#!/usr/bin/env python3
"""
Stock Technical Analysis Module
Analyzes stock data for trading signals
"""

import pandas as pd
import numpy as np
from typing import Dict, List, Tuple, Optional
from dataclasses import dataclass
from enum import Enum


class Signal(Enum):
    BUY = "BUY"
    SELL = "SELL"
    HOLD = "HOLD"
    STRONG_BUY = "STRONG_BUY"
    STRONG_SELL = "STRONG_SELL"


@dataclass
class AnalysisResult:
    symbol: str
    current_price: float
    signal: Signal
    confidence: float  # 0-1
    indicators: Dict
    recommendation: str
    risk_level: str  # LOW, MEDIUM, HIGH


class TechnicalAnalyzer:
    """Analyzes stock technical indicators for trading signals"""
    
    def __init__(self):
        self.signals = []
    
    def analyze(self, symbol: str, df: pd.DataFrame) -> AnalysisResult:
        """Perform complete technical analysis"""
        if df.empty:
            return AnalysisResult(
                symbol=symbol,
                current_price=0,
                signal=Signal.HOLD,
                confidence=0,
                indicators={},
                recommendation="No data available",
                risk_level="HIGH"
            )
        
        latest = df.iloc[-1]
        prev = df.iloc[-2] if len(df) > 1 else latest
        
        indicators = self._calculate_indicators(df, latest)
        signal, confidence = self._generate_signal(df, indicators)
        risk_level = self._assess_risk(df, indicators)
        recommendation = self._generate_recommendation(signal, indicators)
        
        return AnalysisResult(
            symbol=symbol,
            current_price=latest['Close'],
            signal=signal,
            confidence=confidence,
            indicators=indicators,
            recommendation=recommendation,
            risk_level=risk_level
        )
    
    def _calculate_indicators(self, df: pd.DataFrame, latest: pd.Series) -> Dict:
        """Calculate key indicators"""
        indicators = {}
        
        # Price vs Moving Averages
        indicators['price_above_sma20'] = latest['Close'] > latest.get('SMA_20', 0)
        indicators['price_above_sma50'] = latest['Close'] > latest.get('SMA_50', 0)
        
        # MA Crossover
        if 'SMA_20' in df.columns and 'SMA_50' in df.columns:
            indicators['golden_cross'] = (
                df['SMA_20'].iloc[-1] > df['SMA_50'].iloc[-1] and
                df['SMA_20'].iloc[-2] <= df['SMA_50'].iloc[-2]
            )
            indicators['death_cross'] = (
                df['SMA_20'].iloc[-1] < df['SMA_50'].iloc[-1] and
                df['SMA_20'].iloc[-2] >= df['SMA_50'].iloc[-2]
            )
        
        # RSI
        rsi = latest.get('RSI', 50)
        indicators['rsi'] = rsi
        indicators['rsi_oversold'] = rsi < 30
        indicators['rsi_overbought'] = rsi > 70
        
        # MACD
        if 'MACD' in df.columns and 'MACD_Signal' in df.columns:
            macd = latest['MACD']
            macd_signal = latest['MACD_Signal']
            indicators['macd'] = macd
            indicators['macd_signal'] = macd_signal
            indicators['macd_bullish'] = macd > macd_signal
            indicators['macd_cross_up'] = (
                df['MACD'].iloc[-1] > df['MACD_Signal'].iloc[-1] and
                df['MACD'].iloc[-2] <= df['MACD_Signal'].iloc[-2]
            )
            indicators['macd_cross_down'] = (
                df['MACD'].iloc[-1] < df['MACD_Signal'].iloc[-1] and
                df['MACD'].iloc[-2] >= df['MACD_Signal'].iloc[-2]
            )
        
        # Bollinger Bands
        if 'BB_Upper' in df.columns:
            indicators['bb_upper'] = latest['BB_Upper']
            indicators['bb_lower'] = latest['BB_Lower']
            indicators['price_above_bb_upper'] = latest['Close'] > latest['BB_Upper']
            indicators['price_below_bb_lower'] = latest['Close'] < latest['BB_Lower']
            indicators['bb_width'] = (latest['BB_Upper'] - latest['BB_Lower']) / latest.get('BB_Middle', latest['Close'])
        
        # Trend
        if len(df) >= 20:
            short_trend = df['Close'].iloc[-5:].mean()
            long_trend = df['Close'].iloc[-20:].mean()
            indicators['uptrend'] = short_trend > long_trend
            indicators['downtrend'] = short_trend < long_trend
        
        # Volatility (ATR)
        atr = latest.get('ATR', 0)
        if atr > 0:
            indicators['atr'] = atr
            indicators['atr_pct'] = (atr / latest['Close']) * 100
        
        return indicators
    
    def _generate_signal(self, df: pd.DataFrame, indicators: Dict) -> Tuple[Signal, float]:
        """Generate trading signal based on indicators"""
        score = 0
        max_score = 0
        
        # RSI signals
        if 'rsi' in indicators:
            rsi = indicators['rsi']
            if rsi < 30:  # Oversold
                score += 2
            elif rsi < 40:
                score += 1
            elif rsi > 70:  # Overbought
                score -= 2
            elif rsi > 60:
                score -= 1
            max_score += 2
        
        # MACD signals
        if indicators.get('macd_cross_up'):
            score += 2
        elif indicators.get('macd_bullish'):
            score += 1
        if indicators.get('macd_cross_down'):
            score -= 2
        max_score += 2
        
        # Moving Average signals
        if indicators.get('golden_cross'):
            score += 1.5
        if indicators.get('death_cross'):
            score -= 1.5
        if indicators.get('price_above_sma20'):
            score += 0.5
        else:
            score -= 0.5
        max_score += 2
        
        # Bollinger Bands
        if indicators.get('price_below_bb_lower'):
            score += 1.5  # Potential bounce
        if indicators.get('price_above_bb_upper'):
            score -= 1.5  # Potential reversal
        max_score += 2
        
        # Trend
        if indicators.get('uptrend'):
            score += 1
        if indicators.get('downtrend'):
            score -= 1
        max_score += 1
        
        # Normalize confidence
        confidence = min(abs(score) / (max_score * 0.7), 1.0)
        
        # Determine signal
        if score >= 3:
            return Signal.STRONG_BUY, confidence
        elif score >= 1.5:
            return Signal.BUY, confidence
        elif score <= -3:
            return Signal.STRONG_SELL, confidence
        elif score <= -1.5:
            return Signal.SELL, confidence
        else:
            return Signal.HOLD, confidence
    
    def _assess_risk(self, df: pd.DataFrame, indicators: Dict) -> str:
        """Assess risk level"""
        risk_score = 0
        
        # Volatility
        if 'atr_pct' in indicators:
            if indicators['atr_pct'] > 5:
                risk_score += 2
            elif indicators['atr_pct'] > 3:
                risk_score += 1
        
        # RSI extremity
        rsi = indicators.get('rsi', 50)
        if rsi < 20 or rsi > 80:
            risk_score += 2
        elif rsi < 30 or rsi > 70:
            risk_score += 1
        
        # Trend strength
        if indicators.get('downtrend') and indicators.get('price_below_sma50'):
            risk_score += 1
        
        if risk_score >= 3:
            return "HIGH"
        elif risk_score >= 1:
            return "MEDIUM"
        return "LOW"
    
    def _generate_recommendation(self, signal: Signal, indicators: Dict) -> str:
        """Generate human-readable recommendation"""
        reasons = []
        
        if 'rsi' in indicators:
            rsi = indicators['rsi']
            if rsi < 30:
                reasons.append(f"RSI oversold ({rsi:.1f})")
            elif rsi > 70:
                reasons.append(f"RSI overbought ({rsi:.1f})")
        
        if indicators.get('golden_cross'):
            reasons.append("Golden cross formation")
        elif indicators.get('death_cross'):
            reasons.append("Death cross formation")
        
        if indicators.get('macd_cross_up'):
            reasons.append("MACD bullish crossover")
        elif indicators.get('macd_cross_down'):
            reasons.append("MACD bearish crossover")
        
        if indicators.get('price_below_bb_lower'):
            reasons.append("Price below lower BB (oversold)")
        if indicators.get('price_above_bb_upper'):
            reasons.append("Price above upper BB (overbought)")
        
        reason_str = "; ".join(reasons) if reasons else "Mixed signals"
        
        signal_str = {
            Signal.STRONG_BUY: "🟢 STRONG BUY",
            Signal.BUY: "🟢 BUY",
            Signal.HOLD: "🟡 HOLD",
            Signal.SELL: "🔴 SELL",
            Signal.STRONG_SELL: "🔴 STRONG SELL"
        }.get(signal, "HOLD")
        
        return f"{signal_str}: {reason_str}"
    
    def scan_for_opportunities(self, symbols: List[str], collector) -> List[AnalysisResult]:
        """Scan multiple stocks for trading opportunities"""
        from data_collector import StockDataCollector
        
        if collector is None:
            collector = StockDataCollector()
        
        results = []
        for symbol in symbols:
            try:
                df = collector.get_historical_data(symbol, period="3mo")
                if not df.empty:
                    result = self.analyze(symbol, df)
                    if result.signal in [Signal.BUY, Signal.STRONG_BUY]:
                        results.append(result)
            except Exception as e:
                print(f"Error analyzing {symbol}: {e}")
        
        # Sort by confidence
        results.sort(key=lambda x: x.confidence, reverse=True)
        return results


if __name__ == "__main__":
    from data_collector import StockDataCollector
    
    # Test
    collector = StockDataCollector()
    analyzer = TechnicalAnalyzer()
    
    print("=== Technical Analysis Test ===\n")
    
    symbols = ["AAPL", "MSFT", "NVDA", "TSLA"]
    
    for symbol in symbols:
        print(f"\n--- {symbol} ---")
        df = collector.get_historical_data(symbol, period="3mo")
        if not df.empty:
            result = analyzer.analyze(symbol, df)
            print(f"Price: ${result.current_price:.2f}")
            print(f"Signal: {result.signal.value}")
            print(f"Confidence: {result.confidence:.1%}")
            print(f"Risk: {result.risk_level}")
            print(f"Recommendation: {result.recommendation}")
        else:
            print("No data available")
