# Architecture Overview - v173 Enhanced

## High-Level Design
Modular, paper-only cryptocurrency trading information system emphasizing:

1. **Data Layer**: Synthetic OHLCV generation (default) or future real market data via CCXT (public endpoints). Asset-class aware volatility.
2. **Strategy Layer**: Multi-factor adaptive signal generation with per-asset-class weighting, regime detection, and extensive technical indicators (RSI, MACD, BB %B, Keltner, Stochastic, Williams %R, ATR, ADX proxy, Ichimoku with strength, Aroon, CMF, Supertrend, Donchian, Parabolic SAR, VWAP, CCI, ROC, MFI, Elder Force Index, Stochastic RSI, Awesome Oscillator, Pivot Points, multi-horizon EMAs, enhanced volume proxies).
3. **Security Layer**: Zero-trust utilities - secret redaction (expanded), HMAC-signed Merkle audit logs with integrity verification, rate limiting, circuit breakers, input validation (OHLC sanity), encryption stubs, basic secret scanner.
4. **CLI / Orchestration**: Simple command-line interface for demo runs, integrating all layers with audit trails.

## Asset Classes Supported
- major, mid_alt, small_alt, large_alt, defi, stable, high_vol, perp, yield, options_proxy, meme

## Security Principles
- No live order execution or withdrawal scopes
- Secrets only via environment (never hardcoded)
- Comprehensive redaction of API keys, tokens, private keys, addresses, JWTs, cloud credentials, Discord bots, Azure, Telegram, GCP, etc.
- Audit every significant action with chain of hashes and HMACs
- Circuit breakers and rate limits to prevent abuse in research settings
- Synthetic data for safe CI and agent development (inspired by AI coding-agent harness patterns from zeekiankok92)

## Extensibility
- Add new indicators in strategies.py
- Plug in real data collectors
- Expand anomaly detection (e.g., full entropy, ML residual models)
- Integrate notifications or backtesting frameworks

## References
Builds upon prior versions (v172 and earlier) and modular patterns from AI agent harness examples.
