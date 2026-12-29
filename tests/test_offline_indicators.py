"""Verify existing pure indicator modules with invented non-market observations.

This intentionally never imports the connector, config, main, backtester or risk
manager, and cannot connect to MT5 or exercise even paper order placement.
"""
import sys
import unittest
from unittest.mock import patch
from importlib.abc import MetaPathFinder

# Import only explicit pure numerical modules. Fail closed if they acquire a
# dependency on the terminal, execution loop, account config or risk manager.
FORBIDDEN_MODULES = {
    "MetaTrader5", "mt5_connector", "main", "config", "risk_manager", "backtester"
}

class NoTradingImports(MetaPathFinder):
    def find_spec(self, fullname, path=None, target=None):
        if fullname.split(".")[0] in FORBIDDEN_MODULES:
            raise ImportError("The offline indicator checks prohibit " + fullname)
        return None

_guard = NoTradingImports()
sys.meta_path.insert(0, _guard)
try:
    import numpy as np
    import pandas as pd
    from strategies.ema_crossover import EMACrossoverStrategy
    from strategies.rsi_mean_reversion import RSIMeanReversionStrategy
    from strategies.neural_gold import NeuralGoldStrategy
except BaseException:
    sys.meta_path.remove(_guard)
    raise

def tearDownModule():
    sys.meta_path.remove(_guard)

def setUpModule():
    prohibited = FORBIDDEN_MODULES.intersection(sys.modules)
    if prohibited:
        raise AssertionError("Prohibited modules already imported: " + ", ".join(sorted(prohibited)))

def sample_rows(count=40, flat=False):
    # Arbitrary positive numbers for testing mathematical input shape only.
    return [
        {
            "close": 20.0 if flat else 20.0 + (i % 4) / 10,
            "high": 20.5,
            "low": 19.5,
            "tick_volume": 10 + i % 5,
        }
        for i in range(count)
    ]

class OfflineIndicators(unittest.TestCase):
    def setUp(self):
        # Prevent any socket use while evaluating the pure indicators.
        self.network_block = patch("socket.socket", side_effect=AssertionError("Network use prohibited"))
        self.network_block.start()
        self.addCleanup(self.network_block.stop)

    def test_warm_up_does_not_produce_a_signal(self):
        rows = sample_rows(3)
        for strategy in (EMACrossoverStrategy(), RSIMeanReversionStrategy(), NeuralGoldStrategy()):
            with self.subTest(strategy=type(strategy).__name__):
                self.assertIsNone(strategy.evaluate(rows))

    def test_flat_observations_do_not_produce_ema_or_rsi_crossover(self):
        rows = sample_rows(flat=True)
        original = [dict(row) for row in rows]
        self.assertIsNone(EMACrossoverStrategy().evaluate(rows))
        self.assertIsNone(RSIMeanReversionStrategy().evaluate(rows))
        self.assertEqual(rows, original)

    def test_neural_feature_input_has_the_documented_nine_values(self):
        # Feature shape only, not predictive accuracy, training, or order logic.
        strategy = NeuralGoldStrategy()
        for flat in (True, False):
            rows = sample_rows(flat=flat)
            frame = pd.DataFrame(rows)
            features = strategy.extract_features(frame)
            self.assertEqual(features.shape, (1, 9))
            self.assertTrue(np.isfinite(features).all())
            pd.testing.assert_frame_equal(frame, pd.DataFrame(rows))

    def test_softmax_is_normalized_for_arbitrary_numbers(self):
        strategy = NeuralGoldStrategy()
        values = strategy._softmax(np.array([[1.0, 0.0, -1.0], [10.0, 10.0, 10.0]]))
        self.assertEqual(values.shape, (2, 3))
        self.assertTrue(np.isfinite(values).all())
        np.testing.assert_allclose(values.sum(axis=1), [1.0, 1.0])
        np.testing.assert_allclose(values[1], [1/3, 1/3, 1/3])

    def test_execution_modules_stay_unloaded(self):
        self.assertFalse(FORBIDDEN_MODULES.intersection(sys.modules))

if __name__ == "__main__":
    unittest.main()
