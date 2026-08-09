class BankAccount:
    """A class representing a generic bank account."""
    
    def __init__(self, account_holder: str, balance: float = 0.0):
        self.account_holder = account_holder
        self.__balance = balance  

    def deposit(self, amount: float) -> str:
        """Adds money to the account balance."""
        if amount > 0:
            self.__balance += amount
            return f"Deposited ${amount:.2f}. New balance: ${self.__balance:.2f}"
        return "Invalid deposit amount."

    def withdraw(self, amount: float) -> str:
        """Deducts money if funds are sufficient."""
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            return f"Withdrew ${amount:.2f}. Remaining balance: ${self.__balance:.2f}"
        return "Insufficient funds or invalid amount."

    def get_balance(self) -> float:
        """Getter method to securely view the private balance attribute."""
        return self.__balance

class SavingsAccount(BankAccount):
    """A specialized bank account that earns interest."""
    
    def __init__(self, account_holder: str, balance: float = 0.0, interest_rate: float = 0.02):
        # Call the parent class constructor
        super().__init__(account_holder, balance)
        self.interest_rate = interest_rate

    def apply_interest(self) -> str:
        """Calculates interest and adds it to the balance."""
        interest = self.get_balance() * self.interest_rate
        self.deposit(interest)
        return f"Interest of ${interest:.2f} applied at {self.interest_rate * 100}% rate."

if __name__ == "__main__":

    alice_account = BankAccount(account_holder="Alice", balance=500.0)
    print(alice_account.deposit(150.0))
    print(alice_account.withdraw(100.0))
    
    print("-" * 30)

    bob_savings = SavingsAccount(account_holder="Bob", balance=1000.0, interest_rate=0.05)
    print(bob_savings.apply_interest())
    print(f"Bob's final balance: ${bob_savings.get_balance():.2f}")
