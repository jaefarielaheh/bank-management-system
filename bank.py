from account import Account


class Bank:

    def __init__(self):
        self.accounts = {}

    def create_account(self, name, number):

        if number in self.accounts:
            return False

        self.accounts[number] = Account(
            name, number
        )

        return True

    def find_account(self, number):
        return self.accounts.get(number)