import pandas as pd
from typing import List, Dict, Optional

class RSIMeanReversionStrategy:
    def __init__(self, rsi_period: int = 14, oversold: float = 30.0, overbought: float = 70.0):
        self.rsi_period = rsi_period
        self.oversold = oversold
        self.overbought = overbought
        self.name = "RSI_Mean_Reversion"

    def evaluate(self, rates: List[Dict]) -> Optional[str]:
        if len(rates) < self.rsi_period + 10:
            return None

        df = pd.DataFrame(rates)
        delta = df["close"].diff()
        gain = (delta.where(delta > 0, 0)).rolling(window=self.rsi_period).mean()
        loss = (-delta.where(delta < 0, 0)).rolling(window=self.rsi_period).mean()

        rs = gain / loss
        df["rsi"] = 100 - (100 / (1 + rs))

        curr_rsi = df["rsi"].iloc[-1]
        prev_rsi = df["rsi"].iloc[-2]

        # Oversold recovery -> BUY signal
        if prev_rsi <= self.oversold and curr_rsi > self.oversold:
            return "BUY"

        # Overbought breakdown -> SELL signal
        if prev_rsi >= self.overbought and curr_rsi < self.overbought:
            return "SELL"

        return None
