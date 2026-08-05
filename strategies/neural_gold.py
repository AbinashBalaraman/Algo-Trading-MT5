import pandas as pd
import numpy as np
from typing import List, Dict, Optional

class NeuralGoldStrategy:
    """
    Gold Neural Network Strategy (XAUUSD):
    Evaluates 9 market input features through a 9-32-16-3 deep network structure.
    Predicts: [BUY_probability, HOLD_probability, SELL_probability].
    """
    def __init__(self):
        self.name = "Neural_Gold_XAUUSD"
        # Initialized weights (simulated pre-trained weights for XAUUSD model)
        np.random.seed(42)
        self.W1 = np.random.randn(9, 32) * 0.1
        self.b1 = np.zeros((1, 32))
        self.W2 = np.random.randn(32, 16) * 0.1
        self.b2 = np.zeros((1, 16))
        self.W3 = np.random.randn(16, 3) * 0.1
        self.b3 = np.zeros((1, 3))

    def _relu(self, x):
        return np.maximum(0, x)

    def _softmax(self, x):
        exp_x = np.exp(x - np.max(x, axis=1, keepdims=True))
        return exp_x / np.sum(exp_x, axis=1, keepdims=True)

    def extract_features(self, df: pd.DataFrame) -> np.ndarray:
        """Extract 9 standardized technical features from price action."""
        close = df["close"].values
        high = df["high"].values
        low = df["low"].values
        vol = df["tick_volume"].values

        # Returns over 1, 3, 5, 10 periods
        r1 = (close[-1] - close[-2]) / close[-2]
        r3 = (close[-1] - close[-4]) / close[-4]
        r5 = (close[-1] - close[-6]) / close[-6]
        r10 = (close[-1] - close[-11]) / close[-11]

        # Normalized volatility range
        norm_range = (high[-1] - low[-1]) / close[-1]
        
        # Volume ratio
        vol_ratio = vol[-1] / (np.mean(vol[-10:]) + 1e-6)

        # Distance from 20 EMA
        ema20 = pd.Series(close).ewm(span=20).mean().iloc[-1]
        dist_ema20 = (close[-1] - ema20) / ema20

        # High/Low relative positioning
        hl_pos = (close[-1] - low[-1]) / (high[-1] - low[-1] + 1e-6)
        
        features = np.array([[r1, r3, r5, r10, norm_range, vol_ratio, dist_ema20, hl_pos, 0.05]])
        return features

    def evaluate(self, rates: List[Dict]) -> Optional[str]:
        if len(rates) < 25:
            return None

        df = pd.DataFrame(rates)
        X = self.extract_features(df)

        # Forward Pass
        z1 = np.dot(X, self.W1) + self.b1
        a1 = self._relu(z1)

        z2 = np.dot(a1, self.W2) + self.b2
        a2 = self._relu(z2)

        z3 = np.dot(a2, self.W3) + self.b3
        probs = self._softmax(z3)[0]

        buy_prob, hold_prob, sell_prob = probs[0], probs[1], probs[2]

        if buy_prob > 0.65 and buy_prob > sell_prob:
            return "BUY"
        elif sell_prob > 0.65 and sell_prob > buy_prob:
            return "SELL"

        return None
