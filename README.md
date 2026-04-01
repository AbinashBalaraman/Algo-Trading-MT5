# AlgoTrader MT5 — Algorithmic Trading Suite

Suite of MQL5 Expert Advisors and Pine Script strategies for MetaTrader 5, including a native deep neural network EA for Gold (XAUUSD) trading.

## Expert Advisors (MQL5)

### TrendPullbackEA v5
Bulletproof moving average pullback strategy with V-shape bounce detection.
- **Signals**: 2-EMA (21/50) crossover with V-shape pullback pattern
- **Filters**: ADX ≥ 25 (trending markets only), EMA direction
- **Risk**: ATR-based stop loss, take profit at 1.5:3.0 R:R
- **Management**: ATR-trailing stop, lot sizing by equity %

### Gold DNN EA
Native deep neural network Expert Advisor for XAUUSD.
- **Architecture**: 9-32-16-3 fully connected network
- **Training**: Online backpropagation with L2 regularization
- **Features**: Multi-timeframe feature extraction, weight clipping for stability
- **Risk**: ATR-based stops, daily circuit breaker

### SimpleBreakoutEA / UniversalBreakoutEA
Pivot-level breakout strategies with SuperTrend trend filtering and volatility-filtered entries.

## Pine Script Strategies

### UT Bot + SuperTrend Confluence v1.0
TradingView strategy combining proven components:
- UT Bot ATR trailing stop (HPotter algorithm)
- SuperTrend confirmation
- EMA 200 macro trend filter
- ADX strength filter + Volume filter
- Native `strategy.exit()` trailing stop
- On-chart performance dashboard

## Tech Stack

- **MQL5** — MetaTrader 5 Expert Advisors
- **Pine Script v6** — TradingView strategies
- **Neural Networks** — Native implementation (no Python dependency)
- **Risk Management** — ATR-based stops, circuit breakers, position sizing

## Getting Started

### MQL5 EAs
1. Copy `.mq5` files to `MQL5/Experts/` in your MetaTrader 5 data folder
2. Compile in MetaEditor
3. Attach to chart and configure parameters

### Pine Script
1. Open TradingView → Pine Editor
2. Paste the `.pine` file content
3. Add to chart and configure inputs

## License

MIT
