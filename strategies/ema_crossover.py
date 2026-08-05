import pandas as pd
from typing import List, Dict, Optional

class EMACrossoverStrategy:
    def __init__(self, fast_period: int = 9, slow_period: int = 21):
        self.fast_period = fast_period
        self.slow_period = slow_period
        self.name = "EMA_Crossover"

    def evaluate(self, rates: List[Dict]) -> Optional[str]:
        """
        Evaluates OHLCV rates.
        Returns "BUY", "SELL", or None.
        """
        if len(rates) < self.slow_period + 5:
            return None

        df = pd.DataFrame(rates)
        df["ema_fast"] = df["close"].ewm(span=self.fast_period, adjust=False).mean()
        df["ema_slow"] = df["close"].ewm(span=self.slow_period, adjust=False).mean()

        curr_fast = df["ema_fast"].iloc[-1]
        curr_slow = df["ema_slow"].iloc[-1]
        prev_fast = df["ema_fast"].iloc[-2]
        prev_slow = df["ema_slow"].iloc[-2]

        # Bullish Crossover (Fast crosses above Slow)
        if prev_fast <= prev_slow and curr_fast > curr_slow:
            return "BUY"

        # Bearish Crossover (Fast crosses below Slow)
        if prev_fast >= prev_slow and curr_fast < curr_slow:
            return "SELL"

        return None
