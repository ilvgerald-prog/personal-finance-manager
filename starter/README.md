# Personal Finance Manager
# Design Patterns Reflection

This Personal Finance Manager project demonstrates how design patterns improve software flexibility, maintainability, and reusability.

### Singleton Pattern
I implemented Singleton in the Balance class to maintain one shared balance instance.

### Adapter Pattern
I used Adapter to convert external freelance income into standard Transaction objects without changing the existing Transaction class.

### Observer Pattern
I implemented Observer to notify registered observers whenever the balance changes and trigger alerts when the balance falls below a configured threshold.

### Strategy Pattern
I implemented NoFeeStrategy, FlatFeeStrategy, and PercentageFeeStrategy.

FeeCalculator allows these strategies to be switched at runtime without changing its calculation logic.

Fee calculations are demonstrated separately and do not affect the account balance.

### Testing
I used Python unittest to verify the application. All 17 unit tests passed.

### Conclusion
This project helped me understand loose coupling, separation of concerns, reusable code, and automated testing.

