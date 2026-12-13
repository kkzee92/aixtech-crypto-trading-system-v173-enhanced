# Trading Strategies - v173 Enhanced

## Overview
Multi-factor adaptive strategies tailored per asset class. Combines trend, momentum, volatility, volume, and regime information into a scored signal (buy/sell/hold).

## Key Indicators
- RSI, MACD histogram, Bollinger %B, Keltner Channel position
- Stochastic, Williams %R
- ATR, ADX proxy, Ichimoku cloud proxy (with strength)
- Aroon oscillator, Chaikin Money Flow
- Supertrend proxy, Donchian breakout
- Parabolic SAR proxy, VWAP deviation
- CCI (Commodity Channel Index) proxy, Rate of Change (ROC)
- MFI (Money Flow Index) proxy, Elder Force Index proxy
- Stochastic RSI, Awesome Oscillator proxy, Pivot Points proxies
- Multi-horizon EMAs (9/21/50/200), OBV-style volume slope, **enhanced volume delta**, liquidity proxy
- Funding rate proxy (for perps)

## Regime Classification
- trending / volatile_trending / high_vol / ranging
- Adapts thresholds and weights accordingly

## Asset-Class Specific Weighting
Weights for RSI, BB, MACD, Stochastic, ATR-related factors are tuned per class (e.g., higher volatility weight for high_vol/meme, stronger mean-reversion for stables). Further refined with new indicators and Ichimoku strength.

## Scoring & Signals
- Composite score with tanh-normalized contributions and trend filter
- Adaptive threshold based on volatility
- Anomaly veto: extreme vol, volume spikes, residual deviation, CCI/MFI/StochRSI extremes dampen score
- Outputs structured signal dict with all component values for transparency

## Risk Notes
All signals are informational only. Always validate with backtesting, paper trading, and risk management. No execution logic included.
