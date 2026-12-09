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
Why I Chose the Strategy Pattern

I chose Strategy because it allows flexible transaction fee calculations.

FeeCalculator supports NoFee, FlatFee, and PercentageFee without changing the main logic.

It improves flexibility and testing, but adds more classes and complexity.

### Testing
I used Python unittest to verify the application. All 17 unit tests passed.

### Conclusion
This project helped me understand loose coupling, separation of concerns, reusable code, and automated testing.

