import math
import logging
from typing import List, Dict
from mt5_connector import MT5Connector
from strategies.ema_crossover import EMACrossoverStrategy
from strategies.rsi_mean_reversion import RSIMeanReversionStrategy
from strategies.neural_gold import NeuralGoldStrategy

logger = logging.getLogger("QuantitativeBacktester")

class Backtester:
    def __init__(self, initial_capital: float = 10000.0):
        self.initial_capital = initial_capital

    def run_backtest(self, symbol: str, strategy, rates: List[Dict]) -> Dict:
        capital = self.initial_capital
        equity_curve = [capital]
        trades = []
        in_position = False
        entry_price = 0.0
        position_type = None

        for i in range(30, len(rates)):
            window = rates[:i]
            current_bar = rates[i]
            signal = strategy.evaluate(window)

            if not in_position and signal in ["BUY", "SELL"]:
                in_position = True
                position_type = signal
                entry_price = current_bar["close"]
            elif in_position:
                exit_price = current_bar["close"]
                pnl = (exit_price - entry_price) if position_type == "BUY" else (entry_price - exit_price)
                
                # Normalize PnL relative to asset
                multiplier = 100.0 if symbol == "XAUUSD" else 10000.0
                trade_pnl = pnl * multiplier * 0.1 # $0.10 per point
                capital += trade_pnl
                equity_curve.append(capital)

                trades.append({
                    "type": position_type,
                    "entry": entry_price,
                    "exit": exit_price,
                    "pnl": trade_pnl
                })

                in_position = False
                position_type = None

        total_trades = len(trades)
        winning_trades = [t for t in trades if t["pnl"] > 0]
        losing_trades = [t for t in trades if t["pnl"] <= 0]
        
        win_rate = (len(winning_trades) / total_trades * 100.0) if total_trades > 0 else 0.0
        gross_profit = sum([t["pnl"] for t in winning_trades])
        gross_loss = abs(sum([t["pnl"] for t in losing_trades]))
        profit_factor = (gross_profit / gross_loss) if gross_loss > 0 else (gross_profit if gross_profit > 0 else 1.0)

        # Max Drawdown
        peak = self.initial_capital
        max_dd = 0.0
        for eq in equity_curve:
            if eq > peak:
                peak = eq
            dd = (peak - eq) / peak * 100.0
            if dd > max_dd:
                max_dd = dd

        return {
            "symbol": symbol,
            "strategy": strategy.name,
            "initial_capital": self.initial_capital,
            "final_capital": round(capital, 2),
            "total_return_pct": round(((capital - self.initial_capital) / self.initial_capital) * 100.0, 2),
            "total_trades": total_trades,
            "win_rate_pct": round(win_rate, 2),
            "profit_factor": round(profit_factor, 2),
            "max_drawdown_pct": round(max_dd, 2)
        }

if __name__ == "__main__":
    conn = MT5Connector(paper_mode=True)
    conn.connect()
    rates = conn.fetch_rates("XAUUSD", count=300)
    
    bt = Backtester(10000.0)
    results = bt.run_backtest("XAUUSD", NeuralGoldStrategy(), rates)
    print("Backtest Performance Summary:", results)
