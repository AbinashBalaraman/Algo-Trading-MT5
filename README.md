# AlgoTrader MT5 — Algorithmic Trading Suite

## Overview
AlgoTrader MT5 is a comprehensive quantitative trading suite specifically engineered for MetaTrader 5 environments. It houses robust MQL5 Expert Advisors and mathematically verified Pine Script strategies. A cornerstone of this suite is the native, deep neural network EA compiled strictly for Gold (XAUUSD) trading using L2-regularized online backpropagation.

## Architecture & Technology Stack
*   **Quantitative Engine**: MQL5 (MetaTrader 5)
*   **Modeling Framework**: Native Neural Networks (C++ compiled equivalent)
*   **Signal Processing**: Pine Script v6 (TradingView)
*   **Risk Protocols**: ATR-based dynamic stops, Equity/Margin circuit breakers

## Core Features
*   **Deep Neural Network EA**: 9-32-16-3 fully connected architecture engineered natively in MQL5 for zero-latency execution.
*   **Trend & Breakout Modules**: Volatility-filtered pullback strategies integrating dual-EMA and SuperTrend baseline confirmations.
*   **Risk Management**: Institutional-style risk management calculating dynamic True Range for stop placement and implementing session-based exposure caps.

## Setup and Installation

### Prerequisites
*   MetaTrader 5 Client Terminal
*   MetaEditor 5 (for compilation)
*   TradingView (for Pine Script application)

### MQL5 Deployment
1. Clone the repository:
   ```bash
   git clone https://github.com/AbinashBalaraman/Algo-Trading-MT5.git
   ```
2. Copy the `.mq5` module files directly into the `MQL5/Experts/` data directory of your MetaTrader 5 installation.
3. Open MetaEditor, locate the files, and click **Compile**.
4. Attach the generated `.ex5` files to chart execution environments and calibrate system parameters.

## License
Provided for portfolio demonstration and educational purposes.