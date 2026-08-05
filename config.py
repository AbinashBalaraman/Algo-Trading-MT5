import os
from dataclasses import dataclass, field
from typing import List
from dotenv import load_dotenv

load_dotenv()

@dataclass
class Config:
    paper_mode: bool = os.getenv("PAPER_MODE", "true").lower() == "true"
    mt5_account: int = int(os.getenv("MT5_ACCOUNT", "12345678"))
    mt5_password: str = os.getenv("MT5_PASSWORD", "demo_pass")
    mt5_server: str = os.getenv("MT5_SERVER", "MetaQuotes-Demo")
    
    symbols: List[str] = field(default_factory=lambda: ["XAUUSD", "EURUSD", "GBPUSD"])
    timeframe: str = os.getenv("TIMEFRAME", "M15") # M5, M15, H1, H4, D1
    
    risk_per_trade_pct: float = float(os.getenv("RISK_PER_TRADE_PCT", "1.5")) # 1.5% risk per trade
    max_daily_drawdown_pct: float = float(os.getenv("MAX_DAILY_DRAWDOWN_PCT", "5.0"))
    max_open_positions: int = int(os.getenv("MAX_OPEN_POSITIONS", "3"))
    
    atr_period: int = 14
    atr_sl_multiplier: float = 1.5
    atr_tp_multiplier: float = 3.0
    
    magic_number: int = 998877

config = Config()
