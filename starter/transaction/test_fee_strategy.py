import unittest

from transaction.fee_strategy import (
    FeeCalculator,
    NoFeeStrategy,
    FlatFeeStrategy,
    PercentageFeeStrategy
)


class TestFeeStrategy(unittest.TestCase):

    def test_no_fee_strategy(self):
        calculator = FeeCalculator(NoFeeStrategy())
        result = calculator.calculate(100)
        self.assertEqual(result, 0.0)

    def test_flat_fee_strategy(self):
        calculator = FeeCalculator(FlatFeeStrategy(5))
        result = calculator.calculate(100)
        self.assertEqual(result, 5)

    def test_percentage_fee_strategy(self):
        calculator = FeeCalculator(PercentageFeeStrategy(2))
        result = calculator.calculate(100)
        self.assertEqual(result, 2.0)

    def test_strategy_switching(self):
        calculator = FeeCalculator(NoFeeStrategy())

        # Start with no fee
        self.assertEqual(calculator.calculate(100), 0.0)

        # Switch to flat fee
        calculator.set_strategy(FlatFeeStrategy(5))
        self.assertEqual(calculator.calculate(100), 5)

        # Switch to percentage fee
        calculator.set_strategy(PercentageFeeStrategy(2))
        self.assertEqual(calculator.calculate(100), 2.0)


if __name__ == "__main__":
    unittest.main()