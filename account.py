class Account:

    def __init__(self, name, number):
        self.name = name
        self.number = number
        self.balance = 0
        self.transactions = []

    def deposit(self, amount):

        if amount <= 0:
            return False

        self.balance += amount
        self.transactions.append(
            f"Deposit: {amount}"
        )

        return True

    def withdraw(self, amount):

        if amount <= 0 or amount > self.balance:
            return False

        self.balance -= amount
        self.transactions.append(
            f"Withdraw: {amount}"
        )

        return True

    def show_balance(self):
        return self.balance