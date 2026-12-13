# AIxTech Crypto Trading System v173-Enhanced

> Enhanced paper-only automated cryptocurrency trading information system with advanced multi-factor adaptive strategies per asset class (RSI, MACD, Bollinger %B, Keltner Channel position, Stochastic, Williams %R, ATR, ADX proxy, Ichimoku cloud proxy with strength, Aroon, Chaikin Money Flow, Supertrend proxy, Donchian breakout proxy, Parabolic SAR proxy, VWAP, CCI proxy, ROC, MFI proxy, Elder Force Index proxy, Stochastic RSI, Awesome Oscillator proxy, Pivot Points proxies, multi-horizon EMA, OBV-style volume proxies, enhanced volume delta, adaptive volatility/regime thresholds, liquidity and funding proxies), advanced multi-type anomaly detection, regime classification (trending/ranging/high-vol/volatile-trending), and strengthened zero-trust cyber and data security architecture. Research and educational purposes only. Builds on v172, v171 and prior versions + agent harness patterns from zeekiankok92.

**Disclaimer:** No live order execution, no withdrawal permissions, no financial advice. Cryptocurrency trading involves substantial risk of loss. This is a paper-only information and signal system.

## Overview
Further enhancements over prior versions:

- Refined asset-class strategies with improved adaptive weighting based on regime (vol + trend + ADX + Aroon + Donchian + SAR + VWAP + CCI + ROC + MFI + Force Index + StochRSI + AO + Ichimoku strength), multi-horizon confirmation, volume profile and liquidity proxies, better regime detection and classification including volatile-trending
- Additional refinements: enhanced volume delta, Ichimoku cloud strength proxy
- Advanced risk gates with expanded anomaly vetoes (price, volume, residual, entropy proxy, spectral, liquidity shocks, regime shifts, CCI/MFI/StochRSI extremes)
- Strengthened zero-trust security: expanded secret redaction (more patterns including additional cloud, payment, crypto, Discord, Azure, Telegram, GCP keys), enhanced HMAC-signed Merkle audit logs with sequence integrity and verify_integrity method, adaptive rate limiting, improved circuit breakers with half-open tracking, stricter input validation with OHLC sanity, encryption stubs, basic secret scanner
- Support for more asset classes: major, mid_alt, small_alt, large_alt, defi, stable, high_vol, perp, yield, options_proxy, meme
- Synthetic data mode by default for CI and safe development

## Quick Start
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
PYTHONPATH=src python -m crypto_trading demo
PYTHONPATH=src python -m crypto_trading demo --asset-class defi
PYTHONPATH=src python -m crypto_trading demo --asset-class perp
PYTHONPATH=src python -m crypto_trading demo --asset-class high_vol
PYTHONPATH=src python -m crypto_trading demo --asset-class meme
```

## Architecture
See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

## Strategies
See [docs/trading-strategies.md](docs/trading-strategies.md).

## Security
See [SECURITY.md](SECURITY.md).

## Licence
MIT
