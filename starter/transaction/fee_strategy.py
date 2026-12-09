from abc import ABC, abstractmethod


class FeeStrategy(ABC):

    @abstractmethod
    def calculate_fee(self, amount):
        pass
class NoFeeStrategy(FeeStrategy):

    def calculate_fee(self, amount):
        return 0.0


class FlatFeeStrategy(FeeStrategy):

    def __init__(self, fee):
        self.fee = fee

    def calculate_fee(self, amount):
        return self.fee


class PercentageFeeStrategy(FeeStrategy):

    def __init__(self, percentage):
        self.percentage = percentage

    def calculate_fee(self, amount):
        return amount * (self.percentage / 100)
class FeeCalculator:

    def __init__(self, strategy):
        self.strategy = strategy

    def set_strategy(self, strategy):
        self.strategy = strategy

    def calculate(self, amount):
        return self.strategy.calculate_fee(amount)