class BankAccount:
    def __init__(self, name, balance=0.0):
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"Success! Deposited ${amount}. New balance: ${self.balance}")

# Test it out
my_account = BankAccount("Garrison", 800.0)
my_account.deposit(200.0)
