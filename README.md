# 📈 AlgoTrader MT5 — Quantitative MetaTrader 5 Algorithmic Trading Suite

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![MQL5](https://img.shields.io/badge/MetaTrader-MQL5-gold.svg)](https://www.mql5.com/)
[![TradingView](https://img.shields.io/badge/Pine%20Script-v6-blueviolet.svg)](https://www.tradingview.com/)

**AlgoTrader MT5** is an experimental quantitative software repository for MetaTrader 5 and TradingView. The source includes MQL5/Pine scripts, Python indicator prototypes, position-sizing and backtest code. The reproducible supported path below verifies the existing pure indicators from synthetic observations; it does not start a terminal, load account settings or execute trades.

---

## 🌟 Key Features

- 🏆 **Neural network prototype (XAUUSD)**: 9-32-16-3 classifier architecture. The Python weights are seeded random placeholders, not evidence of a trained or validated predictor. MQL5 compilation and execution are not verified here.
- ⚡ **Dual EMA Trend & RSI Mean Reversion**: Multi-timeframe trend crossover and volatility-filtered oversold/overbought strategies.
- 📐 **PineScript v6 SuperTrend Breakout**: TradingView strategy script for visual backtesting and webhook signals.
- 🧮 **Dynamic ATR Position Sizing**: Calculates exact lot sizes per trade based on account balance and risk percentage limits.
- 🚨 **Drawdown checks**: source includes risk-limit logic; real account protection and broker behavior are not certified by the offline tests.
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

## 🚀 Offline Quick Start

The reproducible entry point uses Python 3.10+ (the clean installation and tests here were verified on Python 3.12), a fresh virtual environment, and the numerical/display dependencies listed in `requirements.txt`. These checks use no terminal, account, API key, market connection, trained model, or broker. The MetaTrader5 package is deliberately excluded.

```bash
git clone https://github.com/AbinashBalaraman/Algo-Trading-MT5.git
cd Algo-Trading-MT5
python -m venv .venv
```

Activate the environment (`source .venv/bin/activate` on macOS/Linux, `.venv\Scripts\Activate.ps1` in Windows PowerShell), then run:

```bash
python -m pip install -r requirements.txt
python -m pip check
python -m unittest discover -s tests -p "test_offline_indicators.py" -v
```

The test suite imports only the existing EMA, RSI and neural feature/classifier modules. It checks warm-up, flat synthetic observations, the documented feature shape, finite arithmetic and normalized softmax values. The import guard rejects the account configuration, terminal connector, execution loop, risk manager and backtester; sockets are blocked while evaluating the mathematical fixtures. No company, instrument price, or actual transaction is involved.

### Existing execution source is separate

`main.py` is an account-aware execution/backtest entry point, not an offline dependency smoke test. It initializes a connector and can fetch rates according to configuration. It is intentionally not run by the setup above. The retained `mt5_connector.py`, account settings, risk rules, MQL5 Expert Advisor and TradingView script are unchanged. Live terminal connection, order handling (including paper placement), MQL5 compilation and market/backtest performance remain unverified. Installing the requirements does not authorize or enable any of these actions.

---

## 🧮 Dynamic Position Sizing Formula

$$\text{Lot Size} = \frac{\text{Account Balance} \times \text{Risk\%}}{\text{SL Distance} \times \text{Contract Size}}$$

Where Contract Size for Gold (XAUUSD) is 100 oz, and SL Distance is calculated using $1.5 \times \text{ATR}(14)$.

---

## 📄 License
The earlier README stated MIT, but the reviewed tree has no LICENSE file. Confirm the intended license before redistributing. The source is described as quantitative research and algorithmic demonstration material.
