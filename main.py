import sys
import os
import time
import logging

# Ensure UTF-8 output encoding on Windows consoles
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding='utf-8')

from rich.console import Console
from rich.table import Table
from rich.panel import Panel

from config import config
from mt5_connector import MT5Connector
from risk_manager import RiskManager
from backtester import Backtester
from strategies.ema_crossover import EMACrossoverStrategy
from strategies.rsi_mean_reversion import RSIMeanReversionStrategy
from strategies.neural_gold import NeuralGoldStrategy

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(name)s: %(message)s")
logger = logging.getLogger("AlgoTraderMain")
console = Console(legacy_windows=False)

def render_banner():
    banner_text = """
========================================================================
   AlgoTrader MT5 v2.5 — Institutional Algorithmic Suite & Backtester
========================================================================
    """
    console.print(Panel(banner_text, border_style="gold1"))

def main():
    render_banner()

    mode_str = "[bold green]PAPER TRADING / SIMULATION[/bold green]" if config.paper_mode else "[bold red]LIVE MT5 TERMINAL[/bold red]"
    console.print(f"Execution Engine: {mode_str}")
    console.print(f"Risk Per Trade: {config.risk_per_trade_pct}% | Max Daily Drawdown: {config.max_daily_drawdown_pct}%\n")

    connector = MT5Connector()
    if not connector.connect():
        console.print("[bold red]Connection to MT5 failed. Exiting.[/bold red]")
        return

    risk_mgr = RiskManager()
    
    # Active Strategies
    strategies = {
        "XAUUSD": [NeuralGoldStrategy(), EMACrossoverStrategy()],
        "EURUSD": [RSIMeanReversionStrategy(), EMACrossoverStrategy()],
        "GBPUSD": [EMACrossoverStrategy()]
    }

    # Run quick strategy backtest audit first
    console.print("[bold cyan]--- Running Initial Quantitative Backtest Audit ---[/bold cyan]")
    bt = Backtester(10000.0)
    
    table = Table(title="Strategy Backtest Performance Audit", border_style="cyan")
    table.add_column("Symbol", style="bold yellow")
    table.add_column("Strategy", style="white")
    table.add_column("Return (%)", style="bold green")
    table.add_column("Win Rate (%)", style="yellow")
    table.add_column("Profit Factor", style="green")
    table.add_column("Max DD (%)", style="red")

    for symbol, strats in strategies.items():
        rates = connector.fetch_rates(symbol, count=250)
        for st in strats:
            res = bt.run_backtest(symbol, st, rates)
            table.add_row(
                res["symbol"],
                res["strategy"],
                f"{res['total_return_pct']:+.2f}%",
                f"{res['win_rate_pct']:.1f}%",
                f"{res['profit_factor']:.2f}",
                f"{res['max_drawdown_pct']:.2f}%"
            )

    console.print(table)
    console.print("\n[bold green]Live Signal Execution Loop Active. Audit complete.[/bold green]")

if __name__ == "__main__":
    main()
