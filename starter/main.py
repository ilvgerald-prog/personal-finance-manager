from transaction.fee_strategy import (
    FeeCalculator,
    NoFeeStrategy,
    FlatFeeStrategy,
    PercentageFeeStrategy
)
"""This module serves as the entry point for the program."""
from balance.balance import Balance
from balance.balance_observer import LowBalanceAlertObserver
from balance.balance_observer import PrintObserver
from transaction.transaction import Transaction
from transaction.transaction_category import TransactionCategory
from transaction.transaction_adapter import TransactionAdapter
from transaction.external_income_transaction import ExternalFreelanceIncome


def main():
    print("Adding transactions...")
   
    # TODO:     # Get Singleton Balance instance
    balance = Balance.get_instance()

    # Reset balance
    balance.reset()

    # Create observers
    print_observer = PrintObserver()
    low_balance_observer = LowBalanceAlertObserver(threshold=50)

    # Register observers
    balance.register_observer(print_observer)
    balance.register_observer(low_balance_observer)
    #Create balance and add observers

    # Create standard transactions
    transactions = [
        Transaction(100, TransactionCategory.INCOME),
        Transaction(50, TransactionCategory.EXPENSE),
        Transaction(200, TransactionCategory.INCOME),
        Transaction(75, TransactionCategory.EXPENSE),
    ]

    # Create an external income transaction (via Adapter pattern)
    freelance_income = ExternalFreelanceIncome(1200, "INV-98765", "Mobile App Project")
    adapter = TransactionAdapter(freelance_income)
    adapted_transaction = adapter.to_transaction()

    all_transactions = transactions + [adapted_transaction]

    # TODO:     # Apply all transactions to balance
    for transaction in all_transactions:
        balance.apply_transaction(transaction)

    # Display final balance
    print(balance.summary())
        # Demonstrate Strategy Pattern
    print("\nTransaction Fee Calculations:")

    calculator = FeeCalculator(NoFeeStrategy())

    print(f"No Fee: ${calculator.calculate(100):.2f}")

    calculator.set_strategy(FlatFeeStrategy(5))

    print(f"Flat Fee: ${calculator.calculate(100):.2f}")

    calculator.set_strategy(PercentageFeeStrategy(2))

    print(f"Percentage Fee: ${calculator.calculate(100):.2f}")

    #Apply all transactions to balance

if __name__ == "__main__":
    main()
