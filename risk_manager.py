import logging
from config import config

logger = logging.getLogger("RiskManager")

class RiskManager:
    def __init__(self, account_balance: float = 10000.0):
        self.account_balance = account_balance
        self.daily_starting_balance = account_balance
        self.daily_pnl = 0.0

    def calculate_lot_size(self, symbol: str, entry_price: float, stop_loss_price: float) -> float:
        """
        Calculates dynamic lot size based on risk % per trade.
        Lot Size = (Balance * Risk_Pct) / (SL_Distance * Tick_Value)
        """
        sl_distance = abs(entry_price - stop_loss_price)
        if sl_distance <= 0:
            return 0.01

        risk_amount_usd = self.account_balance * (config.risk_per_trade_pct / 100.0)
        
        # Standard contract size: 100,000 for Forex, 100 oz for Gold (XAUUSD)
        contract_size = 100.0 if symbol == "XAUUSD" else 100000.0
        
        raw_lots = risk_amount_usd / (sl_distance * contract_size)
        
        # Clamp between 0.01 and 10.0 lots
        lot_size = round(max(0.01, min(raw_lots, 10.0)), 2)
        return lot_size

    def calculate_atr_sl_tp(self, symbol: str, current_price: float, atr_value: float, is_buy: bool):
        """
        Calculate dynamic ATR Stop Loss and Take Profit prices.
        SL = Price +/- (ATR * Multiplier)
        TP = Price +/- (ATR * Multiplier * RRR)
        """
        sl_dist = atr_value * config.atr_sl_multiplier
        tp_dist = atr_value * config.atr_tp_multiplier

        if is_buy:
            sl = round(current_price - sl_dist, 4 if "USD" in symbol and symbol != "XAUUSD" else 2)
            tp = round(current_price + tp_dist, 4 if "USD" in symbol and symbol != "XAUUSD" else 2)
        else:
            sl = round(current_price + sl_dist, 4 if "USD" in symbol and symbol != "XAUUSD" else 2)
            tp = round(current_price - tp_dist, 4 if "USD" in symbol and symbol != "XAUUSD" else 2)

        return sl, tp

    def check_daily_drawdown_limit(self) -> bool:
        max_loss = self.daily_starting_balance * (config.max_daily_drawdown_pct / 100.0)
        if self.daily_pnl <= -max_loss:
            logger.error(f"Daily drawdown limit breached! Daily PnL: ${self.daily_pnl:.2f} <= Max Allowed Loss: -${max_loss:.2f}")
            return False
        return True
