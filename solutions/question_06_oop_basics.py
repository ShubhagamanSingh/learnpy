"""Question 6: Class, object, attributes, and methods.

A class is a blueprint that defines data and behavior. An object is a concrete
instance of that class. Attributes hold an object's state, while methods are
functions defined by the class that operate on that state. In the example,
BankAccount is the class; each account is an object; owner and balance are
attributes; and deposit and withdraw are methods.
"""


class BankAccount:
    """A small class used to demonstrate core OOP terminology."""

    bank_name = "Python Bank"  # class attribute shared by all objects

    def __init__(self, owner: str, balance: float = 0.0) -> None:
        self.owner = owner      # instance attribute
        self.balance = balance  # instance attribute

    def deposit(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Deposit must be positive")
        self.balance += amount

    def withdraw(self, amount: float) -> None:
        if amount > self.balance:
            raise ValueError("Insufficient balance")
        self.balance -= amount

    def display(self) -> None:
        print(f"{self.owner}: Rs. {self.balance:.2f} at {self.bank_name}")


if __name__ == "__main__":
    alice_account = BankAccount("Alice", 1000)
    bob_account = BankAccount("Bob", 500)
    alice_account.deposit(250)
    bob_account.withdraw(100)
    alice_account.display()
    bob_account.display()
