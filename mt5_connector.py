import logging
import random
from typing import List, Dict, Optional
from config import config

logger = logging.getLogger("MT5Connector")

try:
    import MetaTrader5 as mt5
    MT5_AVAILABLE = True
except ImportError:
    MT5_AVAILABLE = False
    logger.info("MetaTrader5 package not installed or non-Windows system; running in Simulation mode.")

class MT5Connector:
    def __init__(self, paper_mode: bool = None):
        self.paper_mode = paper_mode if paper_mode is not None else config.paper_mode
        self.connected = False

    def initialize(self) -> bool:
        return self.connect()

    def connect(self) -> bool:
        if MT5_AVAILABLE and not self.paper_mode:
            if not mt5.initialize(login=config.mt5_account, password=config.mt5_password, server=config.mt5_server):
                logger.error(f"MT5 initialization failed: {mt5.last_error()}")
                return False
            logger.info("Connected to MetaTrader 5 Terminal successfully!")
            self.connected = True
            return True
        else:
            logger.info("[PAPER TRADING / SIMULATION] Connected to MT5 Virtual Engine.")
            self.connected = True
            return True

    def fetch_rates(self, symbol: str, count: int = 100) -> List[Dict]:
        """Fetch latest OHLCV bar rates for a symbol."""
        if self.connected and MT5_AVAILABLE and not self.paper_mode:
            rates = mt5.copy_rates_from_pos(symbol, mt5.TIMEFRAME_M15, 0, count)
            if rates is None:
                logger.warning(f"Failed to fetch rates for {symbol}")
                return []
            return [
                {
                    "time": r[0],
                    "open": float(r[1]),
                    "high": float(r[2]),
                    "low": float(r[3]),
                    "close": float(r[4]),
                    "tick_volume": int(r[5])
                }
                for r in rates
            ]
        else:
            # Simulated OHLCV rates for backtesting / paper trading
            base_price = 2400.0 if symbol == "XAUUSD" else (1.0850 if symbol == "EURUSD" else 1.2750)
            rates = []
            curr_price = base_price
            for i in range(count):
                change = random.uniform(-0.002, 0.002) * curr_price
                open_p = curr_price
                close_p = curr_price + change
                high_p = max(open_p, close_p) + abs(random.uniform(0, 0.001) * curr_price)
                low_p = min(open_p, close_p) - abs(random.uniform(0, 0.001) * curr_price)
                rates.append({
                    "time": 1700000000 + i * 900,
                    "open": round(open_p, 4 if "USD" in symbol and symbol != "XAUUSD" else 2),
                    "high": round(high_p, 4 if "USD" in symbol and symbol != "XAUUSD" else 2),
                    "low": round(low_p, 4 if "USD" in symbol and symbol != "XAUUSD" else 2),
                    "close": round(close_p, 4 if "USD" in symbol and symbol != "XAUUSD" else 2),
                    "tick_volume": random.randint(100, 2000)
                })
                curr_price = close_p
            return rates

    def place_order(self, symbol: str, order_type: str, volume: float, sl: float, tp: float) -> bool:
        """Place Market Order (BUY / SELL)."""
        logger.info(f"[{'PAPER' if self.paper_mode else 'LIVE'}] {order_type} {symbol} | Vol: {volume:.2f} | SL: {sl:.2f} | TP: {tp:.2f}")
        if self.connected and MT5_AVAILABLE and not self.paper_mode:
            action_type = mt5.ORDER_TYPE_BUY if order_type == "BUY" else mt5.ORDER_TYPE_SELL
            price = mt5.symbol_info_tick(symbol).ask if order_type == "BUY" else mt5.symbol_info_tick(symbol).bid
            request = {
                "action": mt5.TRADE_ACTION_DEAL,
                "symbol": symbol,
                "volume": volume,
                "type": action_type,
                "price": price,
                "sl": sl,
                "tp": tp,
                "deviation": 20,
                "magic": config.magic_number,
                "comment": "AlgoTrader MT5 Py",
                "type_time": mt5.ORDER_TIME_GTC,
                "type_filling": mt5.ORDER_FILLING_IOC,
            }
            result = mt5.order_send(request)
            if result.retcode != mt5.TRADE_RETCODE_DONE:
                logger.error(f"Order send failed: {result.comment}")
                return False
            logger.info(f"Order filled successfully! Deal Ticket: {result.deal}")
            return True
        return True
