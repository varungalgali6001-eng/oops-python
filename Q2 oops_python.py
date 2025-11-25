class BankAccount:
    def __init__(self):
        self.balance = 0

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
        else:
            print("Not enough balance")

    def show_balance(self):
        print("Balance:", self.balance)

# Example
b = BankAccount()
b.deposit(1000)
b.withdraw(300)
b.show_balance()
