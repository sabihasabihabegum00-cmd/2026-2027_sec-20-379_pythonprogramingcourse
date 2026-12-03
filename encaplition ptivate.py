"""A simple example of encapsulation in Python."""


class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner                 # Public attribute
        self._account_type = "Savings"     # Protected by convention (single underscore)
        self.__balance = balance           # Private by name mangling (double underscore)

    def deposit(self, amount):
        """Add a positive amount to the account."""
        if amount <= 0:
            print("Deposit amount must be positive.")
            return
        self.__balance += amount

    def get_balance(self):
        """Return the balance without exposing the attribute directly."""
        return self.__balance

    def show_account(self):
        print(f"Owner: {self.owner}")
        print(f"Account type: {self._account_type}")
        print(f"Balance: ${self.get_balance():.2f}")


account = BankAccount("Jordan", 100.00)
account.deposit(25.00)
account.show_account()

# Python uses naming conventions rather than strict access modifiers:
# _account_type is intended for internal use; __balance is name-mangled.

