from transaction.transaction_category import TransactionCategory


class Balance:
    """Singleton to track the balance."""

    _instance = None

    @classmethod
    def get_instance(cls):
        if cls._instance is None:
            cls._instance = object.__new__(cls)
            cls._instance.__init__()
        return cls._instance

    def __init__(self):
        """Initialize the balance."""
        if self.__class__._instance is not self:
            raise RuntimeError("Use Balance.get_instance()")

        self._balance = 0.0
        self._observers = []
    def register_observer(self, observer):
        """Register an observer for balance updates."""
        if observer not in self._observers:
            self._observers.append(observer)
    def reset(self):
        """Reset the net balance to zero."""
        self._balance = 0.0
    def add_income(self, amount):
        """Add income to the balance."""
        self._balance += amount

    def add_expense(self, amount):
        """Subtract expense from the balance."""
        self._balance -= amount
    def get_balance(self):
        """Get the current net balance."""
        return self._balance
    def apply_transaction(self, transaction):
        """Apply a transaction and notify observers."""

        if transaction.category == TransactionCategory.INCOME:
            self.add_income(transaction.amount)

        elif transaction.category == TransactionCategory.EXPENSE:
            self.add_expense(transaction.amount)

        else:
            raise ValueError("Invalid transaction category")

        self.notify_observers(transaction)
    def summary(self):
        """Return a summary string of the net balance."""
        return f"Current Balance: {self._balance:.2f}"
    def notify_observers(self, transaction):
        """Notify all registered observers of a balance update."""
        for observer in self._observers:
            observer.update(self, transaction)