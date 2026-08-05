# 📈 AlgoTrader MT5 — Quantitative MetaTrader 5 Algorithmic Trading Suite

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![MQL5](https://img.shields.io/badge/MetaTrader-MQL5-gold.svg)](https://www.mql5.com/)
[![TradingView](https://img.shields.io/badge/Pine%20Script-v6-blueviolet.svg)](https://www.tradingview.com/)
[![License](https://img.shields.io/badge/License-MIT-purple.svg)](LICENSE)

**AlgoTrader MT5** is an institutional-grade quantitative algorithmic trading framework engineered for MetaTrader 5 and TradingView. It features native MQL5 Expert Advisors, machine learning signal classifiers, ATR risk position sizing, and Python-driven backtesting harnesses for XAUUSD (Gold), EURUSD, and GBPUSD.

---

## 🌟 Key Features

- 🏆 **Deep Neural Network EA (XAUUSD Gold)**: 9-32-16-3 feature classifier compiled natively in MQL5 for sub-millisecond execution latency.
- ⚡ **Dual EMA Trend & RSI Mean Reversion**: Multi-timeframe trend crossover and volatility-filtered oversold/overbought strategies.
- 📐 **PineScript v6 SuperTrend Breakout**: TradingView strategy script for visual backtesting and webhook signals.
- 🧮 **Dynamic ATR Position Sizing**: Calculates exact lot sizes per trade based on account balance and risk percentage limits.
- 🚨 **Daily Drawdown Circuit Breaker**: Protects trading accounts by enforcing hard equity drawdown caps.
- 📊 **Quantitative Backtester Engine**: Evaluates Sharpe ratio, profit factor, max drawdown, and win rates on historical tick data.

---

## 📐 System Architecture

```
                             +-------------------------------+
                             |    MetaTrader 5 Client / API  |
                             +---------------+---------------+
                                             |
                                             v
                             +---------------+---------------+
                             |     MT5 Python Connector      |
                             +---------------+---------------+
                                             |
                                             v
                +----------------------------+----------------------------+
                |                            |                            |
                v                            v                            v
     +----------+----------+      +----------+----------+      +----------+----------+
     |   Neural Gold EA    |      |    EMA Crossover    |      |  RSI Mean Reversion |
     |  (9-32-16-3 Network)|      |   (Dual Fast/Slow)  |      |   (Oversold/Bought) |
     +----------+----------+      +----------+----------+      +----------+----------+
                |                            |                            |
                +----------------------------+----------------------------+
                                             |
                                             v
                             +---------------+---------------+
                             |      Risk Manager & Lot Size  |
                             |   (ATR Stop Loss & Drawdown)  |
                             +---------------+---------------+
                                             |
                                             v
                             +---------------+---------------+
                             |   Order Execution / Simulation|
                             +-------------------------------+
```

---

## 🚀 Quick Start

### 1. Prerequisites
- MetaTrader 5 Terminal (or Python simulation mode)
- Python 3.10 or higher

### 2. Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/AbinashBalaraman/Algo-Trading-MT5.git
   cd Algo-Trading-MT5
   ```

2. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run Backtest Audit & Execution Loop:**
   ```bash
   python main.py
   ```

### 3. Deploying MQL5 Expert Advisor to MetaTrader 5
1. Open MetaTrader 5 -> Select **File -> Open Data Folder**.
2. Navigate to `MQL5/Experts/`.
3. Copy `experts/Gold_Neural_EA.mq5` into `MQL5/Experts/`.
4. Open **MetaEditor 5** (F4), open `Gold_Neural_EA.mq5`, and click **Compile** (F7).
5. Drag and drop `Gold_Neural_EA` onto your `XAUUSD` chart in MT5 and enable **Algo Trading**.

---

## 🧮 Dynamic Position Sizing Formula

$$\text{Lot Size} = \frac{\text{Account Balance} \times \text{Risk\%}}{\text{SL Distance} \times \text{Contract Size}}$$

Where Contract Size for Gold (XAUUSD) is 100 oz, and SL Distance is calculated using $1.5 \times \text{ATR}(14)$.

---

## 📄 License
MIT License. Provided for quantitative research, backtesting, and algorithmic demonstration purposes.